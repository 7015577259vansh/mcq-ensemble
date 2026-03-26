from pydantic import BaseModel
from typing import Dict

class MCQRequest(BaseModel):
    question: str
    options: Dict[str, str]
