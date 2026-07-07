from typing import Iterable, List

from obscura_forge.config import p


def mul_mod_p(a: int, b: int) -> int:
    return (a * b) % p


def inv_mod_p(x: int) -> int:
    # Fermat's little theorem since p is prime
    return pow(x, p - 2, p)


def pow_mod_p(base: int, exp: int) -> int:
    return pow(base, exp, p)


def multi_exp(bases: Iterable[int], exps: Iterable[int]) -> int:
    acc = 1
    for b, e in zip(bases, exps):
        acc = (acc * pow(b, e, p)) % p
    return acc


def normalize_elem(x: int) -> int:
    return x % p


def int_to_bytes_fixed(x: int, size_bytes: int) -> bytes:
    return int(x).to_bytes(size_bytes, "big")
