import copy

DEVICE_STATE = {
    "qos_policies": []
}

def get_state_copy():
    return copy.deepcopy(DEVICE_STATE)

def apply_policy(policy: dict):
    for p in DEVICE_STATE["qos_policies"]:
        if p.get("policy_id") == policy.get("policy_id"):
            raise Exception("Policy already applied")

    if not policy["match"]["applications"]:
        raise Exception("Invalid policy: no applications")

    DEVICE_STATE["qos_policies"].append(policy)


def rollback(old_state: dict):
    global DEVICE_STATE
    DEVICE_STATE = old_state

def get_state():
    return DEVICE_STATE
