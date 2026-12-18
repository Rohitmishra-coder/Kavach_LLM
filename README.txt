# KavachLLM

**AI-Powered Source Code Vulnerability Detection and Remediation System**

KavachLLM is an AI-powered cybersecurity project designed to identify potential vulnerabilities in source code and provide detailed security explanations and remediation suggestions.

## Features

- Fine-tuned CodeBERT model for source-code vulnerability classification.
- Qwen2.5-Coder-7B-Instruct for detailed security explanations and remediation assistance.
- FastAPI backend for API-based interaction.
- OWASP-aligned vulnerability detection.
- Automated vulnerability analysis and security recommendations.

## Technologies Used

- Python 3.12
- PyTorch (CPU)
- CodeBERT
- Qwen2.5-Coder-7B-Instruct
- Hugging Face Transformers
- FastAPI
- Uvicorn
- JSON

## Architecture

```text
Source Code Input
       |
       v
   FastAPI Backend
       |
       v
 CodeBERT Detector
       |
       v
Vulnerability Classification
       |
       v
Qwen2.5-Coder-7B-Instruct
       |
       v
Security Explanation
and Remediation Suggestions
```

## System Requirements

- Windows 10/11 (64-bit)
- Python 3.12
- pip
- Internet connection for dependency installation and model downloads.
- Sufficient RAM and storage for the selected AI models.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Rohitmishra-coder/Kavach_LLM.git
cd Kavach_LLM
```

### 2. Create a virtual environment

```powershell
py -3.12 -m venv venv
```

### 3. Activate the virtual environment

```powershell
venv\Scripts\activate
```

### 4. Upgrade pip

```powershell
python -m pip install --upgrade pip
```

### 5. Install CPU-based PyTorch

```powershell
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

### 6. Install project dependencies

```powershell
pip install -r requirements.txt
```

## Running Locally

Start the FastAPI application:

```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8001
```

## API Documentation

After successfully starting the server, visit:

http://127.0.0.1:8001/docs

## Troubleshooting

**1. PyTorch DLL Import Error**

- Verify Python 3.12 and 64-bit architecture.
- Verify PyTorch installation.
- Install or repair Microsoft Visual C++ Redistributable.

**2. Port Already in Use**

- Choose another available port, such as 8001 or 8080.

**3. Connection Refused**

- Ensure the Uvicorn server is running.
- Check the terminal for Python errors.
- Keep the server terminal open.

## Project Status

Development in progress.

## Author

**Rohit Mishra**

GitHub: [Rohitmishra-coder](https://github.com/Rohitmishra-coder)