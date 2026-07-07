from obscura_forge.zk.schnorr import keygen, prove_fs, verify_fs


def main():
    kp = keygen()
    message = b"demo-message"
    t, s = prove_fs(message, kp.sk, kp.pk)
    ok = verify_fs(message, kp.pk, (t, s))
    print("pk=", kp.pk)
    print("proof=", {"t": t, "s": s})
    print("verify=", ok)


if __name__ == "__main__":
    main()
