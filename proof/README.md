# Proofs

[Schedule](schedule.json) records historical coverage and the prospective round lifecycle. Historical rounds document replay coverage. A forward commitment uses a SHA-256 hash of the private decision bytes prefixed by a 32-byte random salt and an independent RFC 3161 receipt. `scripts/verify.py` checks the signature, signed digest and chronology against the registered round. The account can publish one receipt per round. A two-round delivery's final schedule entry links its aggregate row proof and settlement digest to both registered rounds.

Private order payloads and salts remain in the engine. Public proofs establish chronology and integrity of evidence. Awards and P&L are hypothetical. Corrections use separate revision evidence referencing the original record.
