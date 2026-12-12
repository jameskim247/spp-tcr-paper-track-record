# SPP TCR risk and funding

The credit_frequency simulation retains the original two stress windows to make comparisons possible. Both use the same cash flows as the [monthly record](../core/monthly.csv).

| Window | Result |
| --- | --- |
| May 2023 | The worst delivery month lost $154,724. |
| February 24–May 17, 2026 | Net gain of $209,272. Drawdown reached $81,109. The largest one-day loss was $24,012 on March 17. |

![Daily drawdown from the prior account peak](stress.png)

Across the full history, the daily account fell **$246,701** from its March 14, 2019 peak to May 15, 2019. It recovered on May 28. [Daily record](daily.csv)

Peak modeled funding was **$4,822,535 on April 19, 2021** against a $5 million account. The simulation reserves submitted bids in full before delivery, carries award credit to 21 days after month-end and delays reuse of daily gains by 134 days. This assumes ordinary collateral eligibility. [Funding record](funding.csv) · [Stress results](stress.csv) · [Method](README.md)
