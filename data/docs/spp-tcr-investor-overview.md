# CurrentIQ | SPP TCR Trading

**Systematic electricity-market trading research for capital and execution partners.**

[Investor brief (PDF)](../../data/docs/currentiq-spp-tcr-investor-brief.pdf) · [Record](../../README.md)

> **Restated December 20, 2026.** Results through November 2026 are retrospective. The model fills strictly competitive bids at historical prices. Actual awards, prices and returns may differ. This replaces the prior participation replay. Sizing now accounts for valuation, funding pressure and source concentration. Competing demand could materially reduce profit or cause losses. The January partial cycle is excluded.

## Performance

January 2023 – November 2026 · 47 delivery months · Simulated results in USD

| Net P&L | Annualized Sharpe | Maximum daily drawdown |
|---:|---:|---:|
| **$9,907,157** | **3.395** | **-$213,983** |

## Cumulative P&L and drawdown

![Daily cumulative P&L and drawdown](../../data/docs/assets/performance.svg)

## Annual results

| Period | Net P&L | Sharpe | Maximum daily drawdown |
|---|---:|---:|---:|
| 2023 | $3,303,906 | 3.795 | -$213,426 |
| 2024 | $2,182,911 | 4.454 | -$149,017 |
| 2025 | $1,758,898 | 2.570 | -$213,983 |
| 2026 to Nov | $2,661,442 | 3.254 | -$140,540 |
| Total | $9,907,157 | 3.395 | -$213,983 |

## Risk

The worst day was December 05, 2024 (-$139,431). The weakest month was May 2023 (-$107,283). [Annual risk breakdown](../../data/risk/stress.csv)

P&L includes modeled fees and settlement adjustments. Financing, price impact and overhead are excluded.

## How to read the figures

Sharpe uses mean monthly net P&L divided by its sample standard deviation, annualized with √12. Drawdown measures the decline from the previous cumulative P&L peak. Annual rows reset each January. The daily ledger groups Transmission Congestion Rights by delivery date. Weekly and monthly results sum those same daily amounts. Reported periods include scheduled idle days.

## Data

[Daily](../../data/core/daily.csv) · [Weekly](../../data/core/weekly.csv) · [Monthly](../../data/core/monthly.csv) · [Summary](../../data/core/summary.csv)
