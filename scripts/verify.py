"""Verify the published SPP record without market credentials."""
import csv
from datetime import datetime, timezone
from hashlib import sha256
import json
from math import fsum, isclose, isfinite, sqrt
from pathlib import Path
import re
from statistics import stdev

ROOT = Path(__file__).resolve().parents[1]
PNL = "modeled_net_trading_pnl_usd"
DD = "drawdown_from_prior_peak_usd"
FUNDING = "peak_modeled_funding_usd"
DAILY_DD = "max_daily_pnl_drawdown_usd"
MONTHLY_DD = "max_monthly_pnl_drawdown_usd"
BRIDGE = (
    "modeled_filled_mwh", "congestion_settlement_usd", "auction_acquisition_pnl_usd",
    "settlement_funding_shortfall_usd",
    "settlement_payback_usd", "auction_fees_usd", "financing_cost_usd",
)
CORE = ("delivery_month", PNL, DD, *BRIDGE)
SUMMARY = (
    "first_delivery_month", "last_delivery_month", "calendar_month_count",
    "modeled_total_net_trading_pnl_usd", "modeled_annualized_net_trading_pnl_usd",
    "annualized_pnl_sharpe", MONTHLY_DD, DAILY_DD, FUNDING,
)
HISTORY = [f"{year}-{month:02}" for year in range(2018, 2027)
           for month in range(1, 12 if year == 2026 else 13)]
SHA = re.compile(r"[0-9a-f]{64}")
CALENDAR = "https://portal.spp.org/pages/tcr-calendar"


def proof_id(row):
    body = {key: value for key, value in row.items() if key != "proof_id"}
    return sha256(json.dumps(body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def read(path, columns):
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != [*columns, "proof_id"]:
            raise ValueError(f"Unexpected columns in {path.name}")
        rows = list(reader)
    for line, row in enumerate(rows, 2):
        if None in row or None in row.values() or row["proof_id"] != proof_id(row):
            raise ValueError(f"Invalid row proof in {path.name} line {line}")
    return rows


def check(value, expected, tolerance=0.001):
    if not isclose(float(value), expected, rel_tol=0, abs_tol=tolerance):
        raise ValueError(f"Expected {expected}, found {value}")


JANUARY_TEST = {'scope': 'standalone_paper', 'eligibility': 'three_prior_price_reports', 'prior_round': 'missed', 'prior_recorded_at': '2026-12-14T22:10:01.160370+00:00', 'live_eligible': False}


def verify_schedule(root):
    from receipts import verify_timestamp

    schedule = json.loads((root / "proof/schedule.json").read_bytes())
    january = schedule["2027-01"]
    first, second = (january["rounds"][k] for k in ("1","2"))
    if (january["status"] != "incomplete" or first["status"] != "missed"
            or first.get("recorded_at") != JANUARY_TEST["prior_recorded_at"]
            or second.get("paper_test") != JANUARY_TEST or second["paper_test"]["live_eligible"] is not False):
        raise ValueError("January is an incomplete delivery with a standalone round-two paper test")
    historical = [month for month in schedule if month in HISTORY]
    if historical != HISTORY:
        raise ValueError("Missing or misordered historical calendar months")
    settled = {}
    referenced = set()
    settlement_references = set()
    count = 0
    for month, record in schedule.items():
        if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", month):
            raise ValueError(f"Invalid delivery month {month}")
        status, rounds = record["status"], record["rounds"]
        if month.endswith("-06"):
            if status != "scheduled_idle" or rounds:
                raise ValueError(f"Invalid idle status for {month}")
            if month not in HISTORY:
                settled[month] = record["settlement_row_proof_id"]
            continue
        if sorted(rounds) not in (["1"], ["1", "2"]):
            raise ValueError(f"Missing registered round for {month}")
        if month in HISTORY:
            if status != "historical" or any(event["status"] != "historical" for event in rounds.values()):
                raise ValueError(f"Invalid historical round status for {month}")
            count += len(rounds)
            continue
        if record.get("strategy") != "reversal_150k":
            raise ValueError("Unexpected forward strategy")
        if status not in ("preparation", "incomplete", "settled"):
            raise ValueError(f"Invalid forward month status for {month}")
        for round_no, event in rounds.items():
            opens, cutoff, closes = (datetime.fromisoformat(event[name]) for name in ("opens", "cutoff", "closes"))
            if (not all(t.utcoffset() is not None for t in (opens, cutoff, closes))
                    or not opens <= cutoff < closes or event["calendar_url"] != CALENDAR
                    or not SHA.fullmatch(event["calendar_sha256"])):
                raise ValueError(f"Bad calendar registration for {month} round {round_no}")
            if "paper_test" in event and (month, round_no) != ("2027-01","2"):
                raise ValueError("Unexpected standalone test")
            state = event["status"]
            if state == "missed":
                recorded = datetime.fromisoformat(event["recorded_at"])
                if (recorded.utcoffset() is None or not closes <= recorded <= datetime.now(timezone.utc)
                        or "commitment" in event):
                    raise ValueError(f"Invalid missed disposition for {month} round {round_no}")
            elif state in ("sealed", "reconciled", "settled", "stand_down"):
                stem = f"{month.replace('-', '')}-r{round_no}"
                commitment = root / "proof/commitments" / f"{stem}.json"
                receipt = commitment.with_suffix(".tsr")
                referenced.update((commitment.name, receipt.name))
                manifest = json.loads(commitment.read_bytes())
                if manifest.get("paper_test") != event.get("paper_test"):
                    raise ValueError("Paper eligibility disclosure differs from commitment")
                digest = manifest["commitment"]
                if (manifest["delivery_month"] != month or str(manifest["round"]) != round_no
                        or not SHA.fullmatch(digest) or digest != event["commitment"]
                        or sha256(receipt.read_bytes()).hexdigest() != manifest["receipt_sha256"]
                        or manifest["decision"] not in ("submit", "stand_down")
                        or (event["status"] == "stand_down") != (manifest["decision"] == "stand_down")
                        or not cutoff <= verify_timestamp(digest, receipt) < closes):
                    raise ValueError(f"Invalid commitment for {stem}")
            elif state != "preparation" or "commitment" in event or "recorded_at" in event:
                raise ValueError(f"Invalid forward status for {month} round {round_no}")
        if (status == "incomplete") != any(event["status"] == "missed" for event in rounds.values()):
            raise ValueError(f"Forward month status differs from its round dispositions for {month}")
        if status == "settled":
            if any(event["status"] not in ("settled", "stand_down") for event in rounds.values()):
                raise ValueError(f"Incomplete settled record for {month}")
            if not SHA.fullmatch(record["settlement_sha256"]) or not SHA.fullmatch(record["settlement_row_proof_id"]):
                raise ValueError(f"Missing settlement evidence for {month}")
            settlement_references.add(f"{month}.json")
            payload = (root / "proof/settlements" / f"{month}.json").read_bytes()
            evidence = json.loads(payload)
            if (sha256(payload).hexdigest() != record["settlement_sha256"] or evidence["delivery_month"] != month
                    or evidence["settlement_row_proof_id"] != record["settlement_row_proof_id"]
                    or set(evidence["rounds"]) != set(rounds) or not SHA.fullmatch(evidence["flow_sha256"])
                    or not evidence["delivery_sources_sha256"]
                    or not all(SHA.fullmatch(x) for x in evidence["delivery_sources_sha256"])):
                raise ValueError(f"Settlement evidence differs for {month}")
            for number, round_proof in evidence["rounds"].items():
                if (set(round_proof) != {"commitment", "result_sha256", "fills_sha256"}
                        or round_proof["commitment"] != rounds[number]["commitment"]
                        or len(round_proof["result_sha256"]) != 2
                        or not all(SHA.fullmatch(h) for h in (*round_proof["result_sha256"], round_proof["fills_sha256"]))):
                    raise ValueError(f"Settlement evidence differs for {month} round {number}")
            settled[month] = record["settlement_row_proof_id"]
    if count != 169:
        raise ValueError(f"Expected 169 historical auction rounds, found {count}")
    actual = {p.name for p in (root / "proof/commitments").iterdir() if p.name != ".gitkeep"}
    if actual != referenced:
        raise ValueError("Commitment directory and registered evidence differ")
    if {p.name for p in (root / "proof/settlements").glob("*.json")} != settlement_references:
        raise ValueError("Settlement directory and registered evidence differ")
    return settled, count


def verify(root=ROOT):
    settled, count = verify_schedule(root)
    series = read(root / "data/core/monthly.csv", CORE)
    if [r["delivery_month"] for r in series] != [*HISTORY, *sorted(settled)]:
        raise ValueError("Monthly record coverage differs from the registered schedule")
    equity = peak = 0.0
    pnl, drawdowns = [], []
    for row in series:
        values = [float(row[key]) for key in (PNL, DD, *BRIDGE)]
        net, dd, filled, payout, price, shortfall, payback, fee, financing = values
        month = row["delivery_month"]
        if not all(map(isfinite, values)) or min(filled, shortfall, payback, fee, financing) < 0:
            raise ValueError(f"Invalid numeric value for {month}")
        if month.endswith("-06") and any(values[i] for i in (0, *range(2, len(values)))):
            raise ValueError(f"Idle delivery has activity for {month}")
        if month in settled and settled[month] != row["proof_id"]:
            raise ValueError(f"Settlement proof differs for {month}")
        if financing != 0:
            raise ValueError("Financing must be zero for reversal_150k")
        check(net, payout + price - shortfall + payback - fee - financing)
        equity += net
        peak = max(0.0, peak, equity)
        check(dd, equity - peak)
        pnl.append(net)
        drawdowns.append(dd)
    summary, = read(root / "data/core/summary.csv", SUMMARY)
    first, last = series[0]["delivery_month"], series[-1]["delivery_month"]
    if (summary["first_delivery_month"], summary["last_delivery_month"],
            int(summary["calendar_month_count"])) != (first, last, len(series)):
        raise ValueError("Unexpected summary coverage")
    total = fsum(pnl)
    check(summary["modeled_total_net_trading_pnl_usd"], total)
    check(summary["modeled_annualized_net_trading_pnl_usd"], 12 * total / len(pnl))
    check(summary["annualized_pnl_sharpe"], sqrt(12) * total / len(pnl) / stdev(pnl), 5.01e-7)
    check(summary[MONTHLY_DD], min(drawdowns))
    print(f"Record verified. Historical months: {len(HISTORY)}. Historical rounds: {count}. Finalized forward months: {len(settled)}.")


if __name__ == "__main__":
    verify()
