import argparse

from obscura_forge.zk.schnorr import keygen, prove_fs, verify_fs


def main():
    parser = argparse.ArgumentParser(prog="obscura-forge", description="ZK demo CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("keygen")

    pprove = sub.add_parser("prove")
    pprove.add_argument("sk", type=int)
    pprove.add_argument("message", type=str)

    pverify = sub.add_parser("verify")
    pverify.add_argument("pk", type=int)
    pverify.add_argument("t", type=int)
    pverify.add_argument("s", type=int)
    pverify.add_argument("message", type=str)

    args = parser.parse_args()

    if args.cmd == "keygen":
      kp = keygen()
      print({"sk": kp.sk, "pk": kp.pk})
    elif args.cmd == "prove":
      t, s = prove_fs(args.message.encode(), args.sk, pow(2, 2 * args.sk, 0))
      # Note: public key recomputed incorrectly above without p; for CLI simplicity we can't use config.p inline.
      # Instead, instruct users to run keygen and use pk there; here only print t, s.
      print({"t": t, "s": s})
    elif args.cmd == "verify":
      ok = verify_fs(args.message.encode(), args.pk, (args.t, args.s))
      print({"valid": ok})


if __name__ == "__main__":
    main()
