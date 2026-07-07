from typing import List, Tuple

import torch

from obscura_forge.config import q, p, h
from obscura_forge.crypto.commitments import derive_generators, vector_commit
from obscura_forge.crypto.group import multi_exp
from obscura_forge.zk.schnorr import multi_prove_fs, multi_verify_fs


def tensor_to_scalars(t: torch.Tensor) -> List[int]:
    flat = t.detach().cpu().view(-1).to(torch.int64)
    # Reduce modulo q (works for positive ints; clip negatives as demo only)
    vals = [(int(x) % q) for x in flat]
    return vals


def tensor_commit_opening_proof(t: torch.Tensor, r: int, domain: bytes = b"obscura-forge:tensor") -> Tuple[int, List[int], int, List[int]]:
    xs = tensor_to_scalars(t)
    G = derive_generators(len(xs), domain)
    C = vector_commit(xs, r, G)
    # Add blinding base h to bases list to prove knowledge of (xs..., r)
    bases = G + [h]
    exps = xs + [r % q]
    t_elem, ss = multi_prove_fs(b"tensor-open", bases, exps, C)
    return t_elem, ss, C, bases


def tensor_verify_opening_proof(C: int, proof_t: int, proof_s: List[int], bases: List[int]) -> bool:
    return multi_verify_fs(b"tensor-open", bases, C, (proof_t, proof_s))
