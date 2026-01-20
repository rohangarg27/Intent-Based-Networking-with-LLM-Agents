from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ValidationError
from schemas.intent_schema import ParsedIntent
from llm.llm_client import llm_parse_intent
from llm.fallback_parser import fallback_parse

app = FastAPI(title="Intent Parsing Service")

class RawIntent(BaseModel):
    intent: str

CONFIDENCE_THRESHOLD = 0.7

@app.post("/parse")
def parse_intent(data: RawIntent):
    text = data.intent

    # 1️⃣ LLM attempt
    llm_result = llm_parse_intent(text)

    try:
        parsed = ParsedIntent(**llm_result)

        if parsed.confidence >= CONFIDENCE_THRESHOLD:
            return parsed.dict()

    except ValidationError:
        pass

    # 2️⃣ Fallback parser
    fallback_result = fallback_parse(text)

    try:
        parsed = ParsedIntent(**fallback_result)

        if parsed.confidence >= 0.5:
            return parsed.dict()

    except ValidationError:
        pass

    # 3️⃣ Reject safely
    raise HTTPException(
        status_code=400,
        detail="Intent is ambiguous or unsupported"
    )
