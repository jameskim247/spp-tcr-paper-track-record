# Risk

The same Reversal $150K (Standard fills) strategy and simulated fills feed the performance and risk records.

- [Risk cases and funding](stress.md) explains both cases and the funding measure.
- [Case summary](stress.csv), [May 2023 delivery month](stress_monthly.csv), [February–May 2026 daily account](stress_daily.csv) and [case details](stress_details.csv) show the underlying rows.
- [Daily P&L](daily.csv) and [modeled funding](funding.csv) cover the continuous record, including bid dates and the modeled settlement tail. A complete forward month enters these tables with its shared [monthly performance row](../core/monthly.csv).

Daily P&L is dated by the historical cash-flow model. Monthly P&L is attributed to delivery. Reserved credit and the modeled cash equity shortfall sum to the daily funding requirement. The shortfall charges outgoing cash on its modeled date and delays positive cash flows by 134 days for this replay. The dated funding maximum is a modeled account requirement. [Core methodology](../core/README.md)

Each row uses the core record's SHA-256 format. Run `python3 scripts/verify_risk.py` from the repository root.
