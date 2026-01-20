def fallback_parse(text: str) -> dict:
    text = text.lower()

    if "video" in text:
        return {
            "intent_type": "QOS",
            "applications": ["video"],
            "priority": "MEDIUM",
            "confidence": 0.60
        }

    return {
        "intent_type": "UNKNOWN",
        "confidence": 0.20
    }
