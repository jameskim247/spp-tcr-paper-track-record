# Auction status

**January 2027 is incomplete.** Reversal $150K (Standard fills) missed round one on December 14. The official location exports were unavailable. No first-round decision was sealed or reconstructed for the prospective record. The second round is a standalone paper test registered after the first close. It starts with no positions or credit carried from round one. Its result will be excluded from monthly performance and Sharpe.

| Round | Opens, Central | Input cutoff, Central | Closes, Central | Registration |
|---|---|---|---|---|
| 1 | Dec 11, 2026 at 9 a.m. | Dec 14 at 2 p.m. | Dec 14 at 4 p.m. | Missed |
| 2 | Dec 18, 2026 at 9 a.m. | Dec 21 at 2 p.m. | Dec 21 at 4 p.m. | Standalone paper test with inferred eligibility |

## How round two estimates eligibility

As in the historical simulation, the model treats locations as East and requires a price for the relevant time class in all three preceding auction reports. These cover both December delivery rounds and January round one. Within each class the model groups locations with identical prices to the cent across all three reports. It checks direct paths and conflicts across the proposed portfolio. Equal prices can group distinct locations, and past prices can miss new restrictions. The method can exclude valid paths or admit invalid ones.

The test requires dated inputs, an independent rebuild and a timestamp before close. It assumes ordinary collateral eligibility and Standard modeled fills. It cannot demonstrate valid live bids or actual awards. Live trading requires the official market-specific Electrically Equivalent Settlement Locations (EESL) and Sources and Sinks (SOURCE_SINK) exports and separate participant and credit approval.

The historical simulation covers January 2018 through November 2026. December 2026 had no registered forward decision. [Current schedule and evidence](proof/schedule.json) · [SPP calendar](https://portal.spp.org/pages/tcr-calendar)
