# KavachLLM

AI-powered source code vulnerability detection system.

## Features

- Fine-tuned CodeBERT model for vulnerability classification
- Qwen2.5-Coder-7B-Instruct LLM for detailed security explanation
- FastAPI backend
- OWASP-aligned vulnerability detection

## Architecture

Frontend → FastAPI → CodeBERT Detector → Qwen LLM Explanation Engine

## Run Locally

pip install -r requirements.txt
uvicorn app.main:app --reload

Visit:
http://127.0.0.1:8000/docs