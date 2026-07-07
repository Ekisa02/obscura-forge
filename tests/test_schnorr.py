from obscura_forge.zk.schnorr import keygen, prove_fs, verify_fs


def test_schnorr_roundtrip():
    kp = keygen()
    msg = b"hello-zk"
    proof = prove_fs(msg, kp.sk, kp.pk)
    assert verify_fs(msg, kp.pk, proof)


def test_schnorr_fails_on_wrong_message():
    kp = keygen()
    proof = prove_fs(b"m1", kp.sk, kp.pk)
    assert not verify_fs(b"m2", kp.pk, proof)
