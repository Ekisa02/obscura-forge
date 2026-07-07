import secrets
from typing import Iterable, List

from obscura_forge.config import q


def mod_q(x: int) -> int:
    return x % q


def rand_scalar() -> int:
    # Return a random scalar in [1, q-1]
    r = 0
    while r == 0:
        r = secrets.randbelow(q)
    return r


def vec_add_mod_q(a: Iterable[int], b: Iterable[int]) -> List[int]:
    return [((x + y) % q) for x, y in zip(a, b)]


def vec_scalar_add_mod_q(a: Iterable[int], c: int) -> List[int]:
    return [((x + c) % q) for x in a]
