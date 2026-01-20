from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import hashlib

app = FastAPI(title="Policy Engine")

# This MUST match output of intent-service
class ParsedIntent(BaseModel):
    intent_type: str
    applications: Optional[List[str]] = None
    priority: Optional[str] = None
    action: Optional[str] = None
    confidence: float


@app.post("/generate-policy")
def generate_policy(intent: ParsedIntent):

    if intent.intent_type == "QOS":
        return generate_qos_policy(intent)

    if intent.intent_type == "SECURITY":
        return generate_security_policy(intent)

    raise HTTPException(
        status_code=400,
        detail="Unsupported intent type"
    )


def generate_qos_policy(intent: ParsedIntent):

    # Deterministic policy identity
    raw = f"{intent.intent_type}:{intent.applications}:{intent.priority}"
    policy_id = hashlib.sha256(raw.encode()).hexdigest()[:12]

    priority_map = {
        "HIGH": {"dscp": "EF", "min_bandwidth_percent": 30},
        "MEDIUM": {"dscp": "AF41", "min_bandwidth_percent": 20},
        "LOW": {"dscp": "BE", "min_bandwidth_percent": 10}
    }

    profile = priority_map.get(intent.priority, priority_map["MEDIUM"])

    return {
        "policy_id": policy_id,
        "policy_type": "QOS",
        "class_name": "realtime_video",
        "match": {
            "applications": intent.applications
        },
        "actions": {
            "dscp": profile["dscp"],
            "priority_queue": True,
            "min_bandwidth_percent": profile["min_bandwidth_percent"]
        }
    }

def generate_security_policy(intent: ParsedIntent):

    return {
        "policy_type": "SECURITY",
        "action": intent.action
    }
