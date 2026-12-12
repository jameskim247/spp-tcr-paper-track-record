# CurrentIQ | SPP TCR Trading

**Systematic electricity-market trading research for capital and execution partners.**

CurrentIQ researches proposed portfolios for Southwest Power Pool monthly Transmission Congestion Rights (TCRs). We seek a partner with qualified market access, execution capacity, collateral and an agreed risk mandate.

**[Read the investor brief (PDF)](docs/currentiq-spp-tcr-investor-brief.pdf)** · **[Explore the detailed overview](docs/spp-tcr-investor-overview.md)**

## Latest published results

January 2018–November 2026 · 107 delivery months · 169 auction rounds · historical simulation

| Portfolio | Modeled P&L | Maximum modeled daily drawdown |
| --- | ---: | ---: |
| **credit_frequency** | **$24,858,040** | **$246,701** |

Annualized modeled P&L was **$2,787,818**. Peak modeled funding was **$4,822,535**. Maximum drawdown by delivery month was **$154,724**. [Summary](data/core/summary.csv) · [Funding and stress tests](data/risk/stress.md)

### Annual results

| Period | Modeled P&L |
| --- | ---: |
| 2018 | $767,707 |
| 2019 | $1,405,434 |
| 2020 | $1,106,973 |
| 2021 | $5,744,362 |
| 2022 | $4,326,601 |
| 2023 | $5,015,347 |
| 2024 | $1,964,568 |
| 2025 | $2,160,165 |
| 2026 through 2026-11 | $2,366,883 |
| **Total** | **$24,858,040** |

### Annualized monthly P&L Sharpe

**2.679** across all 107 months, including nine scheduled idle Junes. In 2018–2020 the strategy earned **$1,093,371/year at 3.188 Sharpe**. In 2021–November 2026 it earned **$3,646,973/year at 3.087 Sharpe**. [Calculation source](data/core/monthly.csv)

These hypothetical results use 35% exact-product and 52.5% shared non-hub endpoint caps, published clearing prices and assumed ordinary collateral eligibility. P&L includes funding shortfalls, paybacks and modeled auction fees. Financing, price impact and fixed overhead are excluded. Fees before 2021 are set to zero. November 2026 uses estimated settlement adjustments. Selection used the full history. Actual awards and costs can differ. On December 11, 2026, CurrentIQ replaced the strategy for the full historical series and both planned January rounds. No forward results were replaced. [Accounting and fill assumptions](data/core/README.md)

## Data and verification

[Monthly](data/core/monthly.csv) · [Summary](data/core/summary.csv) · [Risk and stress tests](data/risk/stress.md) · [Auction schedule](STATUS.md) · [Proofs](proof/)

The performance files also accommodate finalized forward paper months. Each prospective SPP round requires an independent pre-close timestamp. See [auction status](STATUS.md) for the first planned rounds.

Run `python3 scripts/verify.py` and `python3 scripts/verify_risk.py` to verify hashes, calculations, calendar coverage and evidence.

## Explore a partnership

Begin with a technical review of how the portfolio fits your execution, settlement, credit and risk limits.

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app)** · [currentiq.app](https://currentiq.app)
