from typing import Iterable, List

from obscura_forge.config import g, h, p, q
from obscura_forge.crypto.group import mul_mod_p, pow_mod_p, multi_exp
from obscura_forge.crypto.hash import hash_to_group


def pedersen_commit(m: int, r: int) -> int:
    # C = g^m * h^r mod p
    A = pow_mod_p(g, m % q)
    B = pow_mod_p(h, r % q)
    return (A * B) % p


def derive_generators(n: int, domain: bytes = b"obscura-forge:G") -> List[int]:
    return [hash_to_group(domain + i.to_bytes(8, "big")) for i in range(n)]


def vector_commit(values: Iterable[int], r: int, generators: List[int]) -> int:
    C = multi_exp(generators, [v % q for v in values])
    C = (C * pow_mod_p(h, r % q)) % p
    return C
