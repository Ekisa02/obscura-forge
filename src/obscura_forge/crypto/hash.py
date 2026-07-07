import hashlib
from typing import Iterable

from obscura_forge.config import q, g
from obscura_forge.crypto.group import pow_mod_p


def sha256(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def hash_to_int(data: bytes, mod: int = q) -> int:
    v = int.from_bytes(sha256(data), "big")
    return v % mod


def hash_to_group(tag: bytes) -> int:
    e = hash_to_int(tag, q)
    if e == 0:
        e = 1
    return pow_mod_p(g, e)


def hash_cat(*parts: Iterable[bytes]) -> bytes:
    h = hashlib.sha256()
    for part in parts:
        h.update(part)
    return h.digest()
