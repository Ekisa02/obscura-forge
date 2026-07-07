from typing import Iterable

from obscura_forge.config import q
from obscura_forge.crypto.hash import hash_cat


class Transcript:
    def __init__(self, label: bytes = b"obscura-forge"):
        self.state = label

    def append(self, *parts: Iterable[bytes]):
        self.state = hash_cat(self.state, *parts)
        return self

    def challenge(self) -> int:
        from obscura_forge.crypto.hash import hash_to_int

        return hash_to_int(self.state, q)
