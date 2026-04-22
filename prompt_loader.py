from __future__ import annotations

from config import Settings

from typing import Any

from langfuse_runtime import get_langfuse_client


settings = Settings()


def get_text_prompt(name: str, **variables: Any) -> str:
    langfuse = get_langfuse_client()
    prompt = langfuse.get_prompt(
        name,
        label=settings.langfuse_prompt_label,
        type="text",
    )

    if hasattr(prompt, "compile"):
        return prompt.compile(**variables)

    if hasattr(prompt, "get_langchain_prompt"):
        return prompt.get_langchain_prompt(**variables)

    return str(prompt)


def get_chat_prompt_messages(name: str, **variables: Any):
    langfuse = get_langfuse_client()
    prompt = langfuse.get_prompt(
        name,
        label=settings.langfuse_prompt_label,
        type="chat",
    )

    if hasattr(prompt, "compile"):
        return prompt.compile(**variables)

    if hasattr(prompt, "get_langchain_prompt"):
        return prompt.get_langchain_prompt(**variables)

    raise TypeError(f"Prompt '{name}' does not expose a usable chat prompt interface")