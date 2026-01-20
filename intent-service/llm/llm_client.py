import json

def llm_parse_intent(text: str) -> dict:
    """
    MOCK LLM OUTPUT (for now).
    Replace later with OpenAI / Ollama call.
    """

    text = text.lower()

    if "video" in text:
        return {
            "intent_type": "QOS",
            "applications": ["video"],
            "priority": "HIGH",
            "confidence": 0.92
        }

    return {
        "intent_type": "UNKNOWN",
        "confidence": 0.40
    }
