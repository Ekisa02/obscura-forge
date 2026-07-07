from dataclasses import dataclass
from typing import Iterable, List, Tuple

from obscura_forge.config import g, q, p, h
from obscura_forge.crypto.field import rand_scalar, mod_q
from obscura_forge.crypto.group import pow_mod_p, multi_exp
from obscura_forge.zk.transcript import Transcript


@dataclass
class SchnorrKeyPair:
    sk: int
    pk: int


def keygen() -> SchnorrKeyPair:
    x = rand_scalar()
    y = pow_mod_p(g, x)
    return SchnorrKeyPair(sk=x, pk=y)


# --- Single-base Schnorr (Fiat-Shamir) ---

def prove_fs(message: bytes, sk: int, pk: int) -> Tuple[int, int]:
    r = rand_scalar()
    t = pow_mod_p(g, r)

    tr = Transcript(b"schnorr:single").append(
        t.to_bytes((p.bit_length() + 7) // 8, "big"),
        pk.to_bytes((p.bit_length() + 7) // 8, "big"),
        message,
    )
    c = tr.challenge()
    s = (r + c * (sk % q)) % q
    return t, s


def verify_fs(message: bytes, pk: int, proof: Tuple[int, int]) -> bool:
    t, s = proof

    tr = Transcript(b"schnorr:single").append(
        t.to_bytes((p.bit_length() + 7) // 8, "big"),
        pk.to_bytes((p.bit_length() + 7) // 8, "big"),
        message,
    )
    c = tr.challenge()

    lhs = pow_mod_p(g, s)
    rhs = (t * pow_mod_p(pk, c)) % p
    return lhs == rhs


# --- Multi-base Schnorr (vector exponents) ---

def multi_prove_fs(message: bytes, bases: List[int], exps: List[int], target: int) -> Tuple[int, List[int]]:
    assert len(bases) == len(exps) and len(bases) > 0
    rs = [rand_scalar() for _ in exps]
    t = multi_exp(bases, rs)

    tr = Transcript(b"schnorr:multi").append(
        t.to_bytes((p.bit_length() + 7) // 8, "big"),
        target.to_bytes((p.bit_length() + 7) // 8, "big"),
        message,
    )
    c = tr.challenge()

    ss = [mod_q(r + c * (x % q)) for r, x in zip(rs, exps)]
    return t, ss


def multi_verify_fs(message: bytes, bases: List[int], target: int, proof: Tuple[int, List[int]]) -> bool:
    t, ss = proof
    assert len(bases) == len(ss)

    tr = Transcript(b"schnorr:multi").append(
        t.to_bytes((p.bit_length() + 7) // 8, "big"),
        target.to_bytes((p.bit_length() + 7) // 8, "big"),
        message,
    )
    c = tr.challenge()

    lhs = multi_exp(bases, ss)
    rhs = (t * pow(target, c, p)) % p
    return lhs == rhs


# Pedersen opening proof as a 2-base multi-Schnorr

def prove_pedersen_opening(message: bytes, m: int, r: int) -> Tuple[int, List[int], int, List[int]]:
    bases = [g, h]
    exps = [m % q, r % q]
    target = pow_mod_p(g, exps[0])
    target = (target * pow_mod_p(h, exps[1])) % p
    t, ss = multi_prove_fs(message, bases, exps, target)
    return t, ss, target, bases


def verify_pedersen_opening(message: bytes, commitment: int, proof: Tuple[int, List[int]]) -> bool:
    t, ss = proof
    bases = [g, h]
    return multi_verify_fs(message, bases, commitment, (t, ss))
