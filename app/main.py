from fastapi import FastAPI
from app.schemas import CodeRequest, DetectionResponse
from app.detector import detect_vulnerability
from app.explanation import generate_explanation

app = FastAPI(
    title="KavachLLM API",
    description="AI-powered Source Code Vulnerability Detection System",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "KavachLLM API is running 🚀"}


@app.post("/analyze", response_model=DetectionResponse)
def analyze_code(request: CodeRequest):

    prediction, confidence = detect_vulnerability(request.code)

    explanation = generate_explanation(
        request.code,
        prediction
    )

    return DetectionResponse(
        prediction=prediction,
        confidence=confidence,
        explanation=explanation
    )