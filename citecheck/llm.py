"""Thin wrapper around the local Ollama server."""
import json
import re

import ollama

from .config import LLM_OPTIONS, MODEL


def chat(messages, tools=None, json_mode=False, model=MODEL, options=None):
    """One chat call. Returns the assistant message as a dict.
    `options` override LLM_OPTIONS for this call only (post-hoc v9: the votes of flag V)."""
    kwargs = {"model": model, "messages": messages, "options": {**LLM_OPTIONS, **(options or {})}}
    if tools:
        kwargs["tools"] = tools
    if json_mode:
        kwargs["format"] = "json"
    resp = ollama.chat(**kwargs)
    msg = resp["message"] if isinstance(resp, dict) else resp.message
    return _to_dict(msg)


def embed(texts, model):
    """Embed a list of strings. Returns a list of float lists."""
    resp = ollama.embed(model=model, input=texts)
    return resp["embeddings"] if isinstance(resp, dict) else resp.embeddings


def _to_dict(msg):
    if isinstance(msg, dict):
        d = dict(msg)
    else:
        d = {"role": msg.role, "content": msg.content or ""}
        if getattr(msg, "tool_calls", None):
            d["tool_calls"] = [
                {"function": {"name": tc.function.name, "arguments": dict(tc.function.arguments or {})}}
                for tc in msg.tool_calls
            ]
    d.setdefault("content", "")
    return d


def parse_json(text):
    """Pull the first JSON object out of a model answer. Returns {} if none."""
    if not text:
        return {}
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    m = re.search(r"\{.*\}", text, re.DOTALL)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            return {}
    return {}
