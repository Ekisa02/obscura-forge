import hashlib

# RFC 3526 MODP Group 14 (2048-bit safe prime)
# See: https://www.rfc-editor.org/rfc/rfc3526
P_HEX = (
    "FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD1"
    "29024E088A67CC74020BBEA63B139B22514A08798E3404DD"
    "EF9519B3CD3A431B302B0A6DF25F14374FE1356D6D51C245"
    "E485B576625E7EC6F44C42E9A637ED6B0BFF5CB6F406B7ED"
    "EE386BFB5A899FA5AE9F24117C4B1FE649286651ECE65381"
    "FFFFFFFFFFFFFFFF"
)

p = int(P_HEX, 16)
q = (p - 1) // 2  # order of quadratic residues subgroup
_g_full = 2  # generator of Z_p^*
# Generator of the order-q subgroup (square of _g_full)
g = pow(_g_full, 2, p)


def _hash_to_int(data: bytes, mod: int) -> int:
    h = hashlib.sha256(data).digest()
    v = int.from_bytes(h, "big")
    return v % mod


def derive_generator(tag: bytes) -> int:
    """Derive a subgroup generator h = g^e using SHA-256(tag) -> e in [1, q-1].
    Note: For education only; the discrete log between g and h is not guaranteed unknown.
    """
    e = _hash_to_int(tag, q)
    if e == 0:
        e = 1
    return pow(g, e, p)

# Secondary generator for Pedersen-style commitments
h = derive_generator(b"obscura-forge:h")
