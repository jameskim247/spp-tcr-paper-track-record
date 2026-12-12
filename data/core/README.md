# Auction record

[monthly.csv](monthly.csv) aggregates the SPP monthly auction rounds by delivery month. The historical replay covers January 2018–November 2026. All 107 calendar months count, including nine scheduled idle Junes. SPP offers June-delivery rights in its annual process. Both historical and finalized forward paper results use this file and [summary.csv](summary.csv). A month with incomplete forward evidence appears in [STATUS.md](../../STATUS.md) pending resolution.

The primary strategy uses the 7× bid-size configuration and matches nodes on monthly day-ahead congestion. Awards are simulated with a 35% exact-product cap, a 52.5% shared non-hub endpoint cap and published clearing prices. Ordinary collateral eligibility is assumed. November 2026 includes estimated settlement adjustments. The December 11, 2026 restatement re-crossed the original submitted bid curves at published clearing prices and recomputed all awards, costs, funding and drawdowns. See the [SPP calendar](https://portal.spp.org/pages/tcr-calendar).

Net trading P&L equals congestion settlement plus signed auction acquisition P&L, less settlement funding shortfall, auction fees and financing, plus subsequent settlement payback. Positive acquisition P&L represents a credit. The monthly drawdown uses cumulative delivery-month P&L starting from zero. Sharpe is the mean monthly dollar P&L divided by its sample standard deviation, times √12, against zero. [Daily risk and funding](../risk/README.md)

Every CSV row includes `proof_id`, the SHA-256 of the other fields encoded as compact, sorted-key JSON using their exact CSV strings. The row hash checks file integrity. A separate signed timestamp is the evidence of a prospective decision. [Proof guide](../../proof/README.md)
