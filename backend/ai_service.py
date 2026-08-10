import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = "gpt-4o-mini"


def explain_code(code: str, language: str) -> str:
    prompt = f"""You are a senior software engineer reviewing code.
Explain what the following {language} code does. Be concise (3-6 sentences),
use plain English, and mention any non-obvious logic or edge cases.

Code:
``````{language}
{code}
`````"""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )
    return response.choices[0].message.content


def fix_code(code: str, language: str) -> dict:
    prompt = f"""You are a senior {language} engineer doing a code review.
Analyze the following code for bugs, errors, or bad practices.

Respond in EXACTLY this format (no extra text):
ISSUES: <one-line summary of what's wrong, or "No issues found">
FIXED_CODE:
````{language}
<the corrected code here — if no issues, return the original code unchanged>
````

Code:
````{language}
{code}
```"""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    raw = response.choices[0].message.content
    return _parse_fix_response(raw, code)


def _parse_fix_response(raw: str, original_code: str) -> dict:
    issues = "No issues found"
    fixed = original_code

    if "ISSUES:" in raw:
        issues = raw.split("ISSUES:")[1].split("FIXED_CODE:")[0].strip()

    if "FIXED_CODE:" in raw:
        code_block = raw.split("FIXED_CODE:")[1]
        if "```" in code_block:
            parts = code_block.split("```")
            fixed = parts[1].split("\n", 1)[-1].strip() if len(parts) > 1 else fixed

    was_changed = fixed.strip() != original_code.strip()
    return {"fixed_code": fixed, "issues_found": issues, "was_changed": was_changed}


def chat_about_file(question: str, file_content: str) -> str:
    prompt = f"""You are an AI pair programmer. Here is the current file:

```
{file_content}
````

The developer asks: "{question}"

Answer concisely and specifically, referencing line logic where relevant."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4,
    )
    return response.choices[0].message.content
