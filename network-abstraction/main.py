from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict
from transaction_manager import apply_with_transaction
from adapters.mock_adapter import get_state

app = FastAPI(title="Network Abstraction Layer")

class Policy(BaseModel):
    policy_type: str
    class_name: str | None = None
    match: Dict | None = None
    actions: Dict | None = None


@app.post("/apply-policy")
def apply_policy_endpoint(policy: Policy):
    result = apply_with_transaction(policy.dict())
    return {
        "result": result,
        "device_state": get_state()
    }
