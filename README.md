# CurrentIQ · SPP TCR Trading

The strategy evaluates congestion prices across successive auction rounds and carries awarded positions to delivery.

**Simulated results · January 1, 2023 – November 30, 2026 · 47 months**  
After modeled auction execution and settlement charges. We selected this strategy after reviewing the historical period.

[One-page brief](investor-brief.pdf) · [Records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-ftr-trading)

**Record change · December 27, 2026.** This simulation replaces the [previous report](https://github.com/jameskim247/spp-tcr-paper-track-record/tree/1c3141f2a5f8d2b2570001515f3defdde143601d). Its results stand alone. Earlier figures and paper decisions are excluded.

## Results

| Strategy | P&L / year | Sharpe | ROC | Max drawdown | Worst month | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Core](data/strategies/core/monthly.csv)** | $1,054,588 | 2.79 | 36.37% | -6.53% | -$189,319 | 37 / 47 |

P&L, Sharpe and return on capital (ROC) are annualized. The largest month-end drawdown was -$189,319 on $2,900,000 of modeled funding. Intramonth losses can be larger.

![Cumulative simulated P&L and month-end drawdown](assets/performance.png)

## Trading P&L by year

| Strategy | 2023 | 2024 | 2025 | 2026 to Nov | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Core | $1,286,216 | $1,201,779 | $602,616 | $1,039,858 | $4,130,470 |

Each year shows the actual period covered. The 2026 column is a partial year.

[Monthly](data/strategies/core/monthly.csv) · [Annual](data/strategies/core/annual.csv) · [Capital](data/strategies/core/capital.csv) · [Daily](data/strategies/core/daily.csv) · [Weekly](data/strategies/core/weekly.csv)

## Risks and coverage

The model estimates competitive demand without complete original bid curves. Funding assumes ordinary collateral eligibility. Neither participation nor this funding route is established.

Historical simulations cannot establish executable volume or future returns. Only independently verified observations from this same strategy may extend the record. No prospective results are included.

[Contact CurrentIQ](mailto:info@currentiq.app) · [CurrentIQ](https://currentiq.app/)
