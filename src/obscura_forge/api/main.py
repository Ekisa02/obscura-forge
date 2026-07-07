from fastapi import FastAPI

from obscura_forge.api.schemas import (
    SchnorrProveRequest,
    SchnorrProveResponse,
    SchnorrProof,
    SchnorrVerifyRequest,
    VerifyResponse,
    CommitRequest,
    CommitResponse,
    CommitOpenProveRequest,
    CommitOpenProveResponse,
    CommitOpenVerifyRequest,
)
from obscura_forge.utils.encoding import dec_to_int, int_to_dec
from obscura_forge.zk.schnorr import prove_fs, verify_fs
from obscura_forge.crypto.commitments import pedersen_commit
from obscura_forge.z k.schnorr import multi_prove_fs, multi_verify_fs
from obscura_forge.config import g, h, q, p
from obscura_forge.crypto.group import pow_mod_p

app = FastAPI(title="Obscura Forge", version="0.1.0")


@app.get("/")
def root():
    return {"name": "obscura-forge", "version": "0.1.0", "status": "ok"}


@app.post("/schnorr/prove", response_model=SchnorrProveResponse)
def api_schnorr_prove(req: SchnorrProveRequest):
    sk = dec_to_int(req.private_key)
    pk = pow_mod_p(g, sk)
    t, s = prove_fs(req.message.encode("utf-8"), sk, pk)
    return SchnorrProveResponse(
        public_key=int_to_dec(pk), proof=SchnorrProof(t=int_to_dec(t), s=int_to_dec(s))
    )


@app.post("/schnorr/verify", response_model=VerifyResponse)
def api_schnorr_verify(req: SchnorrVerifyRequest):
    pk = dec_to_int(req.public_key)
    t = dec_to_int(req.proof.t)
    s = dec_to_int(req.proof.s)
    ok = verify_fs(req.message.encode("utf-8"), pk, (t, s))
    return VerifyResponse(valid=ok)


@app.post("/commit", response_model=CommitResponse)
def api_commit(req: CommitRequest):
    m = dec_to_int(req.message_int)
    r = dec_to_int(req.randomness_int)
    C = pedersen_commit(m, r)
    return CommitResponse(commitment=int_to_dec(C))


@app.post("/commit/open/prove", response_model=CommitOpenProveResponse)
def api_commit_open_prove(req: CommitOpenProveRequest):
    from obscura_forge.zk.schnorr import multi_prove_fs

    m = dec_to_int(req.message_int) % q
    r = dec_to_int(req.randomness_int) % q
    C = pedersen_commit(m, r)
    bases = [g, h]
    exps = [m, r]
    t_elem, s_vec = multi_prove_fs(b"commit-open", bases, exps, C)
    return CommitOpenProveResponse(
        commitment=int_to_dec(C),
        proof_t=int_to_dec(t_elem),
        proof_s=[int_to_dec(x) for x in s_vec],
    )


@app.post("/commit/open/verify", response_model=VerifyResponse)
def api_commit_open_verify(req: CommitOpenVerifyRequest):
    from obscura_forge.zk.schnorr import multi_verify_fs

    C = dec_to_int(req.commitment)
    t_elem = dec_to_int(req.proof_t)
    s_vec = [dec_to_int(x) for x in req.proof_s]
    bases = [g, h]
    ok = multi_verify_fs(b"commit-open", bases, C, (t_elem, s_vec))
    return VerifyResponse(valid=ok)
