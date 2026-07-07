from typing import List, Optional

from pydantic import BaseModel, Field


class SchnorrProveRequest(BaseModel):
    private_key: str = Field(description="Decimal string of the secret scalar")
    message: str = Field(description="Arbitrary message string")


class SchnorrProof(BaseModel):
    t: str
    s: str


class SchnorrProveResponse(BaseModel):
    public_key: str
    proof: SchnorrProof


class SchnorrVerifyRequest(BaseModel):
    public_key: str
    proof: SchnorrProof
    message: str


class VerifyResponse(BaseModel):
    valid: bool


class CommitRequest(BaseModel):
    message_int: str
    randomness_int: str


class CommitResponse(BaseModel):
    commitment: str


class CommitOpenProveRequest(BaseModel):
    message_int: str
    randomness_int: str


class CommitOpenProveResponse(BaseModel):
    commitment: str
    proof_t: str
    proof_s: List[str]


class CommitOpenVerifyRequest(BaseModel):
    commitment: str
    proof_t: str
    proof_s: List[str]
