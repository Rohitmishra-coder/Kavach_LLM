import os
import torch
from dotenv import load_dotenv

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")
QWEN_MODEL = os.getenv("QWEN_MODEL")

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")