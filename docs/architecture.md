Architecture

Layers
- config.py: group parameters (RFC3526 group 14), generators
- crypto/: finite field, group ops, hashing, commitments
- zk/: transcripts and Schnorr protocols (single and multi-base)
- torch_circuits/: tensor helpers to commit and prove openings
- api/: FastAPI for RESTful proving/verification

Data flow
- Clients prepare inputs and call api.main endpoints
- Endpoints use zk.schnorr and crypto.commitments to produce/verify proofs
- Optional tensor commitments via torch_circuits

Security posture
- Educational; not constant-time; no side-channel hardening
- Hash-to-group for generators is heuristic here; do not assume DLOG independence
- Fiat–Shamir challenge in SHA-256; transcript binding is minimal and contextual
