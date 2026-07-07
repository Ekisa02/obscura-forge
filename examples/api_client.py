import requests

BASE = "http://127.0.0.1:8000"


def main():
    print("Ping:", requests.get(BASE + "/").json())

    # Schnorr demo (server does proving for demo purposes only)
    prove = requests.post(BASE + "/schnorr/prove", json={"private_key": "12345", "message": "hi"}).json()
    print("Prove:", prove)
    verify = requests.post(BASE + "/schnorr/verify", json={
        "public_key": prove["public_key"],
        "message": "hi",
        "proof": prove["proof"],
    }).json()
    print("Verify:", verify)

    # Commitment opening demo
    pop = requests.post(BASE + "/commit/open/prove", json={"message_int": "777", "randomness_int": "42"}).json()
    print("Commit opening proof:", pop)
    v = requests.post(BASE + "/commit/open/verify", json={
        "commitment": pop["commitment"],
        "proof_t": pop["proof_t"],
        "proof_s": pop["proof_s"],
    }).json()
    print("Commit opening verify:", v)


if __name__ == "__main__":
    main()
