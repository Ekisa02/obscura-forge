from fastapi.testclient import TestClient

from obscura_forge.api.main import app


def test_root():
    client = TestClient(app)
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_schnorr_api():
    client = TestClient(app)
    # Simple secret for test
    req = {"private_key": "42", "message": "test"}
    r = client.post("/schnorr/prove", json=req)
    assert r.status_code == 200
    body = r.json()
    verify_req = {
        "public_key": body["public_key"],
        "message": "test",
        "proof": body["proof"],
    }
    v = client.post("/schnorr/verify", json=verify_req)
    assert v.status_code == 200
    assert v.json()["valid"] is True


def test_commit_open_api():
    client = TestClient(app)
    req = {"message_int": "7", "randomness_int": "11"}
    r = client.post("/commit/open/prove", json=req)
    assert r.status_code == 200
    payload = r.json()
    vreq = {
        "commitment": payload["commitment"],
        "proof_t": payload["proof_t"],
        "proof_s": payload["proof_s"],
    }
    v = client.post("/commit/open/verify", json=vreq)
    assert v.status_code == 200
    assert v.json()["valid"] is True
