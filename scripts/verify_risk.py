"""Recompute the SPP funding and stress ledgers and link them to the core."""
from datetime import date, timedelta
from math import fsum
from verify import CORE, DD, DAILY_DD, FUNDING, PNL, ROOT, SUMMARY, check, read

FUNDING_FIELDS = ("date", "reserved_credit_usd", "cash_equity_shortfall_usd", "modeled_funding_requirement_usd")
DAILY_FIELDS = ("date", PNL, DD, "modeled_cumulative_pnl_usd")
CASE_FIELDS = ("case_id", "time_axis", "window_start", "window_end", "observations", PNL,
               "max_drawdown_from_prior_peak_usd", "worst_period", "worst_period_pnl_usd")
DETAIL_FIELDS = ("case_id", "period", PNL, DD, "modeled_cumulative_pnl_usd")


def verify(root=ROOT):
    risk, core = root / "data/risk", root / "data/core"
    monthly = read(core / "monthly.csv", CORE)
    summary, = read(core / "summary.csv", SUMMARY)
    funding = read(risk / "funding.csv", FUNDING_FIELDS)
    days = read(risk / "daily.csv", DAILY_FIELDS)
    if [r["date"] for r in funding] != [r["date"] for r in days]:
        raise ValueError("The daily risk and funding calendars differ")
    dates = [date.fromisoformat(r["date"]) for r in days]
    if dates != [dates[0] + timedelta(days=i) for i in range(len(days))]:
        raise ValueError("Daily ledger has a calendar gap")
    equity = peak = 0.0
    for day, margin in zip(days, funding, strict=True):
        equity += float(day[PNL])
        peak = max(0., peak, equity)
        check(day["modeled_cumulative_pnl_usd"], equity)
        check(day[DD], equity - peak)
        credit = float(margin["reserved_credit_usd"])
        shortfall = float(margin["cash_equity_shortfall_usd"])
        if min(credit, shortfall) < 0:
            raise ValueError("Negative funding component")
        check(margin["modeled_funding_requirement_usd"], credit + shortfall)
    check(summary["modeled_total_net_trading_pnl_usd"], equity)
    check(summary[DAILY_DD], min(float(r[DD]) for r in days))
    check(summary[FUNDING], max(float(r["modeled_funding_requirement_usd"]) for r in funding))
    monthly_case = [r for r in monthly if r["delivery_month"] == "2023-05"]
    daily_case = [r for r in days if "2026-02-24" <= r["date"] <= "2026-05-17"]
    if read(risk / "stress_monthly.csv", CORE) != monthly_case:
        raise ValueError("Monthly stress case differs from core")
    if read(risk / "stress_daily.csv", DAILY_FIELDS) != daily_case:
        raise ValueError("Daily stress case differs from full daily series")
    cases = read(risk / "stress.csv", CASE_FIELDS)
    details = read(risk / "stress_details.csv", DETAIL_FIELDS)
    expected_details = []
    panels = (("may_2023", "delivery_month", monthly_case), ("feb_may_2026", "date", daily_case))
    if len(cases) != len(panels):
        raise ValueError("Wrong number of stress cases")
    for case, (name, axis, panel) in zip(cases, panels, strict=True):
        worst = min(panel, key=lambda row: float(row[PNL]))
        if (case["case_id"], case["time_axis"], case["window_start"], case["window_end"],
                case["observations"], case["worst_period"]) != (
                    name, axis, panel[0][axis], panel[-1][axis], str(len(panel)), worst[axis]):
            raise ValueError(f"Wrong stress case metadata for {name}")
        check(case[PNL], fsum(float(row[PNL]) for row in panel))
        check(case["max_drawdown_from_prior_peak_usd"], min(float(row[DD]) for row in panel))
        check(case["worst_period_pnl_usd"], float(worst[PNL]))
        expected_details.extend((name, row[axis], row[PNL], row[DD], row.get(
            "modeled_cumulative_pnl_usd", f"{fsum(float(m[PNL]) for m in monthly if m['delivery_month'] <= row[axis]):.6f}"))
                                for row in panel)
    if len(details) != len(expected_details):
        raise ValueError("Stress detail rows differ from the source panels")
    for row, expected in zip(details, expected_details, strict=True):
        actual = tuple(row[key] for key in DETAIL_FIELDS)
        if actual[:4] != expected[:4]:
            raise ValueError("Stress detail rows differ from the source panels")
        check(actual[4], float(expected[4]))
    print(f"Verified {len(cases)} stress cases and {len(days)} daily risk and funding observations.")


if __name__ == "__main__":
    verify()
