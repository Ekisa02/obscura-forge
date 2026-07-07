# Obscura Forge

An educational FastAPI and PyTorch-powered zero-knowledge proofs toolkit featuring Schnorr-based protocols, Pedersen-style commitments, and vector commitments with a clean modular Python architecture.

Important: This repository is for learning and prototyping only. It is not audited, not constant-time, and not suitable for production or real security.


Overview
- Core primitives in a safe-prime subgroup for simple, readable cryptography
- Schnorr proofs (Fiat–Shamir) for discrete-log knowledge, including multi-base vectors
- Pedersen-style commitments and vector commitments
- PyTorch helpers to commit and prove knowledge of tensor openings
- FastAPI service exposing proving and verification endpoints
- Tests, examples, and docs


Architecture
- FastAPI app for proving/verification
- Crypto and ZK layers kept modular
- Optional PyTorch acceleration and tensor utilities

Directory layout
- src/obscura_forge/
  - api/: FastAPI app and schemas
  - crypto/: field, group, hashing, commitments
  - zk/: Schnorr proofs + transcript
  - torch_circuits/: tensor-based commitments
  - utils/: encoding helpers
  - config.py: group parameters and generator derivation
  - cli.py: simple command line interface
- tests/: pytest-based tests
- examples/: quick usage scripts
- docs/: focused explanations and API reference


Install
1) Python 3.10+
2) Create a virtual environment
   - python -m venv .venv && source .venv/bin/activate
3) Install dependencies
   - pip install -r requirements.txt

Run the API
- uvicorn obscura_forge.api.main:app --reload

Example curl
- Prove a Schnorr statement (demo; sends secret to server):
  curl -X POST http://127.0.0.1:8000/schnorr/prove -H "Content-Type: application/json" -d '{"private_key":"42","message":"hello"}'

- Verify a proof:
  curl -X POST http://127.0.0.1:8000/schnorr/verify -H "Content-Type: application/json" -d '{"public_key":"<y>","message":"hello","proof":{"t":"<t>","s":"<s>"}}'


Python examples
- Run examples/schnorr_demo.py to locally prove/verify a Schnorr proof.
- Run examples/api_client.py to interact with the FastAPI server.


Testing
- pytest -q


Security notes
- Educational only; not constant-time; no side-channel protections
- Uses known safe-prime group (RFC 3526 group 14) but hard-coded generators derived with hashes; do not assume independence guarantees
- Do not use in production; not audited


License
- MIT (add your own LICENSE file if desired)
