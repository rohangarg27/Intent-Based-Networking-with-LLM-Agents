from adapters.mock_adapter import apply_policy, rollback, get_state_copy

def apply_with_transaction(policy: dict):
    old_state = get_state_copy()

    try:
        apply_policy(policy)
        return {
            "status": "APPLIED",
            "message": "Policy applied successfully"
        }

    except Exception as e:
        rollback(old_state)
        return {
            "status": "ROLLED_BACK",
            "error": str(e)
        }
