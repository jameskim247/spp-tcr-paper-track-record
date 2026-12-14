# Proofs

The current strategy is `Reversal $150K (Standard fills)`. The December 14, 2026 replacement predates the first prospective seal. [Revision record](revisions/2026-12-14.md)

[Schedule](schedule.json) records historical coverage and the prospective round lifecycle. Historical rounds document replay coverage. A forward commitment uses a SHA-256 hash of the private decision bytes prefixed by a 32-byte random salt and an independent RFC 3161 receipt. `scripts/verify.py` checks the signature, signed digest and chronology against the registered round. The account can publish one receipt per round. A two-round delivery's final schedule entry links its aggregate row proof and settlement digest to both registered rounds.

Private order payloads and salts remain in the engine. Public proofs establish chronology and integrity of evidence. Awards and P&L are hypothetical. Corrections use separate revision evidence referencing the original record.

When a round has no timely seal, the publisher records `missed` with its post-close observation time. A delivery with a missed round remains `incomplete` in the schedule and stays outside the monthly performance CSV.

For a completed delivery, `settlements/<delivery-month>.json` links the monthly row to the signed commitment of each round and to digests of the auction, funding, and delivery inputs used by the simulation.
