import requests
from app.config import HF_TOKEN, QWEN_MODEL

API_URL = f"https://api-inference.huggingface.co/models/{QWEN_MODEL}"

headers = {
    "Authorization": f"Bearer {HF_TOKEN}"
}


def generate_explanation(code: str, prediction: str):

    prompt = f"""
You are a senior cybersecurity expert.

The vulnerability type detected is: {prediction}

Provide:
1. Why this vulnerability occurs
2. Real-world security impact
3. How to fix it
4. A secure corrected version of the code

Code:
{code}
"""

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 350,
            "temperature": 0.3,
            "return_full_text": False
        }
    }

    response = requests.post(API_URL, headers=headers, json=payload)

    if response.status_code != 200:
        return "Explanation service temporarily unavailable."

    result = response.json()

    try:
        return result[0]["generated_text"]
    except:
        return "Failed to generate explanation."