"""Baseline: the same model with a plain prompt. No retrieval, no tools, no loop."""
from .labels import rules_for
from .llm import chat, parse_json

SYSTEM = "You check academic citations. Use only your own knowledge.\n\n{rules}\n\nAnswer only with JSON: {{\"verdict\": \"<LABEL>\", \"reason\": \"<one sentence>\"}}"


def user_prompt(item):
    if item["type"] == "reference":
        return f"Reference: {item['input']}\n\nIs this reference VALID, METADATA_ERROR or FABRICATED?"
    return (f"Claim: {item['input']}\nCited paper: arXiv:{item['paper']}\n\n"
            "Is the claim SUPPORTED or UNSUPPORTED by the cited paper?")


def predict(item):
    messages = [
        {"role": "system", "content": SYSTEM.format(rules=rules_for(item["type"]))},
        {"role": "user", "content": user_prompt(item)},
    ]
    msg = chat(messages, json_mode=True)
    data = parse_json(msg["content"])
    return {
        "verdict": str(data.get("verdict", "")).strip().upper(),
        "evidence": data.get("reason", ""),
        "steps": 1,
        "trace": [{"role": "assistant", "content": msg["content"]}],
    }
