"""Render the public overview, chart, PDF and snapshot from the verified record."""
from collections import defaultdict
from statistics import mean, stdev
from pathlib import Path
import textwrap
from zipfile import ZIP_DEFLATED, ZipFile

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["text.parse_math"] = False
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from verify import CORE, DAILY_DD, DD, FUNDING, MONTHLY_DD, PNL, ROOT, SUMMARY, read
from verify_risk import DAILY_FIELDS


def dollars(value):
    return f"${float(value):,.0f}"


def render(root=ROOT):
    core = root / "data/core"
    docs = root / "docs"
    assets = docs / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    monthly = read(core / "monthly.csv", CORE)
    summary, = read(core / "summary.csv", SUMMARY)
    annual = defaultdict(float)
    equity = []
    for row in monthly:
        net = float(row[PNL])
        annual[row["delivery_month"][:4]] += net
        equity.append((equity[-1] if equity else 0) + net)
    total = dollars(summary["modeled_total_net_trading_pnl_usd"])
    annualized = dollars(summary["modeled_annualized_net_trading_pnl_usd"])
    sharpe = float(summary["annualized_pnl_sharpe"])
    funding = dollars(summary[FUNDING])
    monthly_dd = dollars(abs(float(summary[MONTHLY_DD])))
    daily_dd = dollars(abs(float(summary[DAILY_DD])))
    end = monthly[-1]["delivery_month"]
    years = [(year if (i < len(annual)-1 or end.endswith("-12")) else f"{year} through {end}",
              dollars(value)) for i, (year, value) in enumerate(annual.items())]
    table = "\n".join(f"| {year} | {pnl} |" for year, pnl in years)
    def period(values):
        return f"{dollars(12*mean(values))}/year at {12**.5*mean(values)/stdev(values):.3f} Sharpe"
    pnls = [float(r[PNL]) for r in monthly]
    early, recent = period(pnls[:36]), period(pnls[36:107])
    excluding = dollars((sum(pnls[:36])-max(pnls[:36]))/3)
    basis = ("These hypothetical results use 35% exact-product and 52.5% shared non-hub endpoint caps, "
             "published clearing prices and assumed ordinary collateral eligibility. P&L includes funding shortfalls, "
             "paybacks and modeled auction fees. Financing, price impact and fixed overhead are excluded. "
             "Fees before 2021 are set to zero. Historical location eligibility is inferred. Some November 2026 adjustments are estimated. The full history informed selection. Actual awards and costs can differ.")
    readme = f"""# CurrentIQ | SPP TCR Trading

**Systematic electricity-market trading research for capital and execution partners.**

CurrentIQ researches proposed portfolios for Southwest Power Pool monthly Transmission Congestion Rights (TCRs). We seek a partner with qualified market access, execution capacity, collateral and an agreed risk mandate.

**[Read the investor brief (PDF)](docs/currentiq-spp-tcr-investor-brief.pdf)** · **[Explore the detailed overview](docs/spp-tcr-investor-overview.md)**

## Latest published results

January 2018–November 2026 · 107 delivery months · 169 auction rounds · historical simulation

| Portfolio | Modeled P&L | Maximum modeled daily drawdown |
| --- | ---: | ---: |
| **Reversal $150K (Standard fills)** | **{total}** | **{daily_dd}** |

Annualized modeled P&L was **{annualized}**. Peak modeled funding was **{funding}**. Maximum drawdown by delivery month was **{monthly_dd}**. [Summary](data/core/summary.csv) · [Funding and stress tests](data/risk/stress.md)

### Annual results

| Period | Modeled P&L |
| --- | ---: |
{table}
| **Total** | **{total}** |

### Annualized monthly P&L Sharpe

**{sharpe:.3f}** across all 107 months, including nine scheduled idle Junes. In 2018–2020 the strategy earned **{early}**. In 2021–November 2026 it earned **{recent}**. [Calculation source](data/core/monthly.csv)

{basis} On December 14, 2026, CurrentIQ replaced the strategy for the full historical series and both planned January rounds. The change followed the opening of round 1 and preceded its cutoff. No forward results were replaced. [Revision](proof/revisions/2026-12-14.md). [Accounting and fill assumptions](data/core/README.md)

## Data and verification

[Monthly](data/core/monthly.csv) · [Summary](data/core/summary.csv) · [Risk and stress tests](data/risk/stress.md) · [Auction schedule](STATUS.md) · [Proofs](proof/)

The performance files also accommodate finalized forward paper months. Each prospective SPP round requires an independent pre-close timestamp. See [auction status](STATUS.md) for the first planned rounds.

Run `python3 scripts/verify.py` and `python3 scripts/verify_risk.py` to verify hashes, calculations, calendar coverage and evidence.

## Explore a partnership

Begin with a technical review of how the portfolio fits your execution, settlement, credit and risk limits.

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app)** · [currentiq.app](https://currentiq.app)
"""
    (root / "README.md").write_text(readme, encoding="utf-8")
    (docs / "spp-tcr-investor-overview.md").write_text(f"""# CurrentIQ | SPP TCR investor overview

January 2018–November 2026 historical simulation. Reversal $150K (Standard fills) sizes a $5 million simulated account using estimated award depth, correlated congestion risk and a $150,000 modeled reversal budget per source and per sink. That budget does not cap portfolio losses.

| Metric | Value |
| --- | ---: |
| Total modeled net P&L | {total} |
| Annualized modeled net P&L | {annualized} |
| Annualized monthly Sharpe | {sharpe:.3f} |
| Maximum delivery-month drawdown | {monthly_dd} |
| Maximum daily drawdown | {daily_dd} |
| Peak modeled funding | {funding} |

In 2018–2020 the record averaged {early}. Zeroing its best early month leaves {excluding}/year. In 2021–November 2026 the record averaged {recent}.

![Cumulative modeled P&L](assets/spp-tcr-performance.png)

{basis}

[Annual results](../README.md#annual-results) · [Risk cases](../data/risk/stress.md) · [Publication evidence](../proof/README.md)
""", encoding="utf-8")

    fig, ax = plt.subplots(figsize=(9, 3.8), layout="constrained")
    t = list(range(len(monthly)))
    ax.plot(t, [value/1e6 for value in equity], color="#175f81", linewidth=2.3)
    ax.set_xticks(t[::12], [row["delivery_month"][:4] for row in monthly[::12]])
    ax.set_ylabel("Cumulative modeled net P&L ($M)")
    ax.grid(axis="y", alpha=.22)
    fig.savefig(assets / "spp-tcr-performance.png", dpi=160)
    risk = root / "data/risk"
    days = read(risk / "stress_daily.csv", DAILY_FIELDS)
    f, a = plt.subplots(figsize=(9, 3.3), layout="constrained")
    a.plot([row["date"] for row in days], [float(row[DD])/1e3 for row in days], color="#9f4c39")
    a.set_xticks([days[i]["date"] for i in (0, 20, 41, 62, len(days)-1)])
    a.set_ylabel("Daily drawdown from prior peak ($K)")
    a.set_title("February–May 2026 modeled account")
    a.grid(axis="y", alpha=.22)
    f.savefig(risk / "stress.png", dpi=160)
    plt.close(f)

    with PdfPages(docs / "currentiq-spp-tcr-investor-brief.pdf") as pdf:
        page = plt.figure(figsize=(8.3, 11.7), facecolor="white")
        page.text(.09, .91, "CurrentIQ  |  SPP TCR Trading", fontsize=24, weight="bold", color="#173b52")
        page.text(.09, .865, "Reversal $150K (Standard fills)   /   Historical simulation   /   Jan 2018–Nov 2026", fontsize=10.5, color="#175f81")
        page.text(.09, .833, "Separate source and sink stress limits manage congestion reversal risk.", fontsize=10)
        for left, label, val in ((.09, "Annualized modeled P&L", annualized), (.43, "Sharpe", f"{sharpe:.3f}"), (.64, "Peak funding", funding)):
            page.text(left, .777, label, fontsize=10, color="#526878")
            page.text(left, .746, val, fontsize=17, color="#173b52", weight="bold")
        chart = page.add_axes([.08, .46, .84, .27])
        chart.imshow(plt.imread(assets / "spp-tcr-performance.png"))
        chart.axis("off")
        page.text(.09, .41, f"2018–2020   {early}", fontsize=12)
        page.text(.09, .38, f"2021–November 2026   {recent}", fontsize=12)
        page.text(.09, .32, f"Maximum modeled drawdown was {monthly_dd} monthly and {daily_dd} daily.", fontsize=11)
        page.text(.09, .285, textwrap.fill(basis, 91), va="top", fontsize=9.6, linespacing=1.38)
        page.text(.09, .08, "James Kim, PhD  ·  CurrentIQ LLC  ·  james@currentiq.app", fontsize=10)
        pdf.savefig(page)
        plt.close(page)
    plt.close(fig)
    files = [
        "data/core/README.md", "data/core/monthly.csv", "data/core/summary.csv", "data/risk/README.md",
        "data/risk/daily.csv", "data/risk/funding.csv", "data/risk/stress.csv", "data/risk/stress_daily.csv",
        "data/risk/stress_details.csv", "data/risk/stress_monthly.csv", "data/risk/stress.md", "data/risk/stress.png",
    ]
    with ZipFile(docs / "source-snapshot.zip", "w", ZIP_DEFLATED) as snapshot:
        for name in files:
            payload = (root / name).read_bytes()
            snapshot.writestr(name, payload if name.endswith(".png") else payload.replace(b"\r\n", b"\n"))


if __name__ == "__main__":
    render()
