from obscura_forge.crypto.commitments import pedersen_commit
from obscura_forge.zk.schnorr import multi_prove_fs, multi_verify_fs
from obscura_forge.config import g, h, q


def test_pedersen_opening_proof():
    m = 123456 % q
    r = 654321 % q
    C = pedersen_commit(m, r)
    bases = [g, h]
    exps = [m, r]
    t_elem, s_vec = multi_prove_fs(b"commit-open", bases, exps, C)
    assert multi_verify_fs(b"commit-open", bases, C, (t_elem, s_vec))


def test_pedersen_binding_commit_rejects_wrong_opening():
    m = 1 % q
    r = 2 % q
    C = pedersen_commit(m, r)
    bases = [g, h]
    exps = [m + 1, r]  # wrong opening
    t_elem, s_vec = multi_prove_fs(b"commit-open", bases, exps, C)
    # The proof should fail since target doesn't match exps
    assert not multi_verify_fs(b"commit-open", bases, C, (t_elem, s_vec))
