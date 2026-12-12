# CurrentIQ | SPP TCR Trading

**Systematic electricity-market trading research for capital and execution partners.**

CurrentIQ researches proposed portfolios for Southwest Power Pool monthly Transmission Congestion Rights (TCRs). We seek a partner with qualified market access, execution capacity, collateral and an agreed risk mandate.

**[Read the investor brief (PDF)](docs/currentiq-spp-tcr-investor-brief.pdf)** · **[Explore the detailed overview](docs/spp-tcr-investor-overview.md)**

## Latest published results

January 2018–November 2026 · 107 delivery months · 169 auction rounds · historical simulation

| Portfolio | Modeled P&L | Maximum modeled daily drawdown |
| --- | ---: | ---: |
| **7× monthly congestion matching** | **$14,601,335** | **$289,004** |

Annualized modeled P&L was **$1,637,533**. Peak modeled funding was **$5,636,189**. Maximum drawdown by delivery month was **$256,409**. [Summary](data/core/summary.csv) · [Funding and stress tests](data/risk/stress.md)

### Annual results

| Period | Modeled P&L |
| --- | ---: |
| 2018 | $195,217 |
| 2019 | $949,545 |
| 2020 | $659,407 |
| 2021 | $3,165,973 |
| 2022 | $2,160,354 |
| 2023 | $2,995,338 |
| 2024 | $1,684,664 |
| 2025 | $1,075,425 |
| 2026 through 2026-11 | $1,715,410 |
| **Total** | **$14,601,335** |

### Annualized monthly P&L Sharpe

**2.186** across all 107 months, including nine scheduled idle Junes. In 2018–2020 the strategy earned **$601,390/year at 1.640 Sharpe**. In 2021–November 2026 it earned **$2,162,901/year at 2.561 Sharpe**. [Calculation source](data/core/monthly.csv)

These hypothetical results use 35% exact-product and 52.5% shared non-hub endpoint caps, published clearing prices and assumed ordinary collateral eligibility. P&L includes funding shortfalls, paybacks, auction fees and financing. November 2026 includes estimated settlement adjustments. Actual awards and costs can differ. The strategy was selected retrospectively from 147 sizing cases. The December 11, 2026 restatement uses the original submitted bids. [Accounting and fill assumptions](data/core/README.md)

## Data and verification

[Monthly](data/core/monthly.csv) · [Summary](data/core/summary.csv) · [Risk and stress tests](data/risk/stress.md) · [Auction schedule](STATUS.md) · [Proofs](proof/)

The performance files also accommodate finalized forward paper months. Each prospective SPP round requires an independent pre-close timestamp. See [auction status](STATUS.md) for the first planned rounds.

Run `python3 scripts/verify.py` and `python3 scripts/verify_risk.py` to verify hashes, calculations, calendar coverage and evidence.

## Explore a partnership

Begin with a technical review of how the portfolio fits your execution, settlement, credit and risk limits.

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app)** · [currentiq.app](https://currentiq.app)
