from pydantic import BaseModel

class CodeRequest(BaseModel):
    code: str

class DetectionResponse(BaseModel):
    prediction: str
    confidence: float
    explanation: str