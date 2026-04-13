from pathlib import Path
import json
from typing import Any

def load_goldens(path: str = "tests/golden_dataset.json") -> list[dict[str, Any]]:
    with open(path, 'r') as file:
        data = json.load(file)
        return data
    
def _extract_last_text(messages: list[Any]) -> str:
    for msg in reversed(messages):
        content = getattr(msg, "content", None)
        if isinstance(content, str) and content.strip():
            return content.strip()

        if isinstance(content, list):
            texts = []
            for item in content:
                if isinstance(item, dict):
                    text = item.get("text") or item.get("content")
                    if text:
                        texts.append(str(text))
                else:
                    text = getattr(item, "text", None)
                    if text:
                        texts.append(str(text))
            joined = "\n".join(texts).strip()
            if joined:
                return joined
    return ""