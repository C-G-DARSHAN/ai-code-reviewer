import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3:8b"

def explain_issue(code, issue):
    prompt = f"""
You are a senior cybersecurity engineer performing a professional code review.

Security Issue Detected:
- Issue: {issue['issue']}
- Severity: {issue['severity']}
- Confidence: {issue['confidence']}
- Line: {issue['line']}

Code:
{code}

Explain clearly:
1. Why this is dangerous
2. What attack can happen
3. Real-world impact
4. How to fix it properly
5. Provide corrected secure code example
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]