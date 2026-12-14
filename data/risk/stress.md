# SPP TCR risk and funding

The Reversal $150K (Standard fills) simulation retains the original two stress windows to make comparisons possible. Both use the same cash flows as the [monthly record](../core/monthly.csv).

| Window | Result |
| --- | --- |
| May 2023 | The worst delivery month lost $100,704. |
| February 24–May 17, 2026 | Net gain of $106,704. Drawdown reached $97,340. The largest one-day loss was $23,211 on March 27. |

![Daily drawdown from the prior account peak](stress.png)

Across the full history, the daily account fell **$182,640** from its April 20, 2023 peak to July 10, 2023. It recovered on August 4, 2023. [Daily record](daily.csv)

Peak modeled funding was **$4,807,488 on April 19, 2021** against a $5 million account. The simulation reserves submitted bids in full before delivery, carries award credit to 21 days after month-end and delays reuse of daily gains by 134 days. This assumes ordinary collateral eligibility. [Funding record](funding.csv) · [Stress results](stress.csv) · [Method](README.md)
