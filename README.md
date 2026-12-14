# CurrentIQ | SPP TCR Trading

**Systematic electricity-market trading research for capital and execution partners.**

CurrentIQ researches proposed portfolios for Southwest Power Pool monthly Transmission Congestion Rights (TCRs). We seek a partner with qualified market access, execution capacity, collateral and an agreed risk mandate.

**[Read the investor brief (PDF)](docs/currentiq-spp-tcr-investor-brief.pdf)** · **[Explore the detailed overview](docs/spp-tcr-investor-overview.md)**

## Latest published results

January 2018–November 2026 · 107 delivery months · 169 auction rounds · historical simulation

| Portfolio | Modeled P&L | Maximum modeled daily drawdown |
| --- | ---: | ---: |
| **Reversal $150K (Standard fills)** | **$19,984,034** | **$182,640** |

Annualized modeled P&L was **$2,241,200**. Peak modeled funding was **$4,807,488**. Maximum drawdown by delivery month was **$100,704**. [Summary](data/core/summary.csv) · [Funding and stress tests](data/risk/stress.md)

### Annual results

| Period | Modeled P&L |
| --- | ---: |
| 2018 | $523,018 |
| 2019 | $1,230,403 |
| 2020 | $987,302 |
| 2021 | $4,329,212 |
| 2022 | $3,122,949 |
| 2023 | $4,188,604 |
| 2024 | $1,865,629 |
| 2025 | $1,861,149 |
| 2026 through 2026-11 | $1,875,769 |
| **Total** | **$19,984,034** |

### Annualized monthly P&L Sharpe

**2.781** across all 107 months, including nine scheduled idle Junes. In 2018–2020 the strategy earned **$913,574/year at 3.137 Sharpe**. In 2021–November 2026 it earned **$2,914,363/year at 3.204 Sharpe**. [Calculation source](data/core/monthly.csv)

These hypothetical results use 35% exact-product and 52.5% shared non-hub endpoint caps, published clearing prices and assumed ordinary collateral eligibility. P&L includes funding shortfalls, paybacks and modeled auction fees. Financing, price impact and fixed overhead are excluded. Fees before 2021 are set to zero. Historical location eligibility is inferred. Some November 2026 adjustments are estimated. The full history informed selection. Actual awards and costs can differ. On December 14, 2026, CurrentIQ replaced the strategy for the full historical series and both planned January rounds. The change followed the opening of round 1 and preceded its cutoff. No forward results were replaced. [Revision](proof/revisions/2026-12-14.md). [Accounting and fill assumptions](data/core/README.md)

## Data and verification

[Monthly](data/core/monthly.csv) · [Summary](data/core/summary.csv) · [Risk and stress tests](data/risk/stress.md) · [Auction schedule](STATUS.md) · [Proofs](proof/)

The performance files also accommodate finalized forward paper months. Each prospective SPP round requires an independent pre-close timestamp. See [auction status](STATUS.md) for the first planned rounds.

Run `python3 scripts/verify.py` and `python3 scripts/verify_risk.py` to verify hashes, calculations, calendar coverage and evidence.

## Explore a partnership

Begin with a technical review of how the portfolio fits your execution, settlement, credit and risk limits.

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app)** · [currentiq.app](https://currentiq.app)

### January 2027 paper test

Round one was missed. Round two starts flat and uses the historical eligibility approximation based on three prior price reports. January remains incomplete and excluded from monthly performance. Inferred eligibility can accept invalid paths or reject valid ones. Live trading requires official EESL and SOURCE_SINK exports. [Test registration and limitations](STATUS.md)
