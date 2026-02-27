import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from app.config import HF_TOKEN, device

HF_REPO = "RohitMishra2005/KavachLLM"
CHECKPOINT_PATH = "detector_checkpoints/checkpoint-186000"

ID2LABEL = {
    0: "safe",
    1: "sql_injection",
    2: "path_traversal",
    3: "xss",
    4: "command_injection",
    5: "hardcoded_credentials"
}

print("🔐 Loading Tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(
    HF_REPO,
    subfolder="tokenizer",
    token=HF_TOKEN
)

print("🔐 Loading Fine-tuned CodeBERT...")
model = AutoModelForSequenceClassification.from_pretrained(
    HF_REPO,
    subfolder=CHECKPOINT_PATH,
    token=HF_TOKEN
)

model.to(device)
model.eval()

print("✅ Model Loaded Successfully")


def detect_vulnerability(code: str):
    inputs = tokenizer(
        code,
        padding=True,
        truncation=True,
        max_length=256,
        return_tensors="pt"
    ).to(device)

    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.softmax(outputs.logits, dim=-1)[0]

    pred_id = int(torch.argmax(probs))
    confidence = float(probs[pred_id] * 100)

    return ID2LABEL[pred_id], round(confidence, 2)