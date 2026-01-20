from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI(title="Intent-Based Networking API")

class IntentRequest(BaseModel):
    intent: str

@app.post("/intent")
def submit_intent(req: IntentRequest):

    # 1️⃣ Parse intent
    parsed_response = requests.post(
        "http://127.0.0.1:8001/parse",
        json={"intent": req.intent}
    )

    if parsed_response.status_code != 200:
        return {
            "stage": "intent_parsing",
            "error": parsed_response.json()
        }

    parsed_intent = parsed_response.json()

    # 2️⃣ Generate policy
    policy_response = requests.post(
        "http://127.0.0.1:8002/generate-policy",
        json=parsed_intent
    )

    if policy_response.status_code != 200:
        return {
            "stage": "policy_generation",
            "intent": parsed_intent,
            "error": policy_response.json()
        }

    policy = policy_response.json()

    # 3️⃣ Apply policy to network
    apply_response = requests.post(
        "http://127.0.0.1:8003/apply-policy",
        json=policy
    )

    if apply_response.status_code != 200:
        return {
            "stage": "policy_application",
            "intent": parsed_intent,
            "policy": policy,
            "error": apply_response.json()
        }

    return {
        "intent": parsed_intent,
        "policy": policy,
        "network_result": apply_response.json()
    }
