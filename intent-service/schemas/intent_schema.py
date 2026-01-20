from pydantic import BaseModel, Field
from typing import List, Optional

class ParsedIntent(BaseModel):
    intent_type: str = Field(..., example="QOS")
    applications: Optional[List[str]] = None
    priority: Optional[str] = None
    action: Optional[str] = None
    confidence: float = Field(..., ge=0.0, le=1.0)
