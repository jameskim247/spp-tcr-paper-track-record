# CurrentIQ | SPP TCR Trading

**Systematic electricity-market trading research for capital and execution partners.**

[Investor brief (PDF)](../../data/docs/currentiq-spp-tcr-investor-brief.pdf) · [Record](../../README.md)

> **Under revision (December 19, 2026).** A review of the execution assumptions behind these simulated results found that the modeled fill volumes may not be achievable under competitive auction clearing. The figures below should not be relied on as representative of expected performance. They will be replaced when the review is complete.

## Performance

January 2023 – November 2026 · 47 delivery months · Simulated results in USD

| Net P&L | Annualized Sharpe | Maximum daily drawdown |
|---:|---:|---:|
| **$9,825,502** | **2.889** | **-$182,640** |

## Cumulative P&L and drawdown

![Daily cumulative P&L and drawdown](../../data/docs/assets/performance.svg)

## Annual results

| Period | Net P&L | Sharpe | Maximum daily drawdown |
|---|---:|---:|---:|
| 2023 | $4,188,604 | 3.392 | -$182,640 |
| 2024 | $1,865,629 | 3.124 | -$131,007 |
| 2025 | $1,861,149 | 3.266 | -$117,191 |
| 2026 to Nov | $1,910,121 | 2.563 | -$124,824 |
| Total | $9,825,502 | 2.889 | -$182,640 |

## Risk

The worst day was February 20, 2025 (-$73,441). The weakest month was May 2023 (-$100,704). [Annual risk breakdown](../../data/risk/stress.csv)

P&L includes modeled fees and settlement adjustments. Financing, price impact and overhead are excluded.

## How to read the figures

Sharpe uses mean monthly net P&L divided by its sample standard deviation, annualized with √12. Drawdown measures the decline from the previous cumulative P&L peak. Annual rows reset each January. The daily ledger groups Transmission Congestion Rights by delivery date. Weekly and monthly results sum those same daily amounts. Reported periods include scheduled idle days.

## Data

[Daily](../../data/core/daily.csv) · [Weekly](../../data/core/weekly.csv) · [Monthly](../../data/core/monthly.csv) · [Summary](../../data/core/summary.csv)
