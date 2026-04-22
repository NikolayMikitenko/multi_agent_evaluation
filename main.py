from __future__ import annotations

import asyncio
import uuid

from langfuse_runtime import observe, propagate_attributes, langchain_config
from supervisor import supervisor


@observe(name="user-query", as_type="span")
async def run_one_query(query: str, user_id: str) -> str:
    session_id = f"session-{uuid.uuid4().hex[:8]}"

    with propagate_attributes(
        user_id=user_id,
        session_id=session_id,
        tags=["homework-12", "mas"],
        metadata={"app": "multi-agent-researcher"},
    ):
        result = await supervisor.ainvoke(
            {"messages": [{"role": "user", "content": query}]},
            config={
                **langchain_config(
                    user_id=user_id,
                    session_id=session_id,
                    tags=["homework-12", "mas"],
                ),
                "configurable": {"thread_id": f"thread-{uuid.uuid4().hex}"},
            },
        )
        return result["messages"][-1].content

async def amain():
    print("Homework 12: Langfuse observability demo (type 'exit' to quit)")
    user_id = "ai_and_ml_guru"

    while True:
        query = input("\nYou: ").strip()
        if query.lower() in {"exit", "quit"}:
            break
        if not query:
            continue

        answer = await run_one_query(query, user_id=user_id)
        print(f"\nAgent: {answer}")


if __name__ == "__main__":
    asyncio.run(amain())