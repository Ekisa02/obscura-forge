HTTP API

Base URL: http://127.0.0.1:8000

- GET /
  - Returns basic status

- POST /schnorr/prove
  - Body: { private_key: string-decimal, message: string }
  - Returns: { public_key: string-decimal, proof: { t: string-decimal, s: string-decimal } }
  - Note: For demo only. Never send secrets to remote services in real settings.

- POST /schnorr/verify
  - Body: { public_key, message, proof }
  - Returns: { valid: boolean }

- POST /commit
  - Body: { message_int, randomness_int }
  - Returns: { commitment }

- POST /commit/open/prove
  - Body: { message_int, randomness_int }
  - Returns: { commitment, proof_t, proof_s[] }

- POST /commit/open/verify
  - Body: { commitment, proof_t, proof_s[] }
  - Returns: { valid: boolean }

Notes
- All big integers are encoded as decimal strings in JSON
- Endpoints are stateless; group parameters and generators are fixed server-side
