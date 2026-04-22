from config import Settings, SUPERVISOR_SYSTEM_PROMPT 
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langgraph.checkpoint.memory import InMemorySaver
from langchain.tools import tool
from agents.planner import planner
from agents.research import researcher
from agents.critic import critic

from tools import save_report

from langfuse_runtime import observe, propagate_attributes, langchain_config
from prompt_loader import get_text_prompt

settings = Settings()


llm = ChatOpenAI(
        model=settings.openai_lm_model,
        temperature=settings.temperature,
        base_url=settings.openai_api_base,
        api_key=settings.openai_api_key.get_secret_value()
    )

@tool
@observe(name="planner-agent", as_type="span")
async def plan(request: str, user_id: str = "homework-user", session_id: str = "homework-session") -> str:
    """Create a structured research plan for the user request."""
    with propagate_attributes(
        user_id=user_id,
        session_id=session_id,
        tags=["planner", "homework-12"],
        metadata={"agent_role": "planner"},
    ):
        result = await planner.ainvoke(
            {"messages": [{"role": "user", "content": request}]},
            config=langchain_config(user_id=user_id, session_id=session_id, tags=["planner", "homework-12"]),
        )
        return result["structured_response"].model_dump_json(indent=2, ensure_ascii=False)

@tool
@observe(name="researcher-agent", as_type="span")
async def research(request: str, user_id: str = "homework-user", session_id: str = "homework-session") -> str:
    """Execute research based on a plan or revision request."""
    with propagate_attributes(
        user_id=user_id,
        session_id=session_id,
        tags=["researcher", "homework-12"],
        metadata={"agent_role": "researcher"},
    ):
        result = await researcher.ainvoke(
            {"messages": [{"role": "user", "content": request}]},
            config=langchain_config(user_id=user_id, session_id=session_id, tags=["researcher", "homework-12"]),
        )
        return result["messages"][-1].content

@tool
@observe(name="critic-agent", as_type="span")
async def critique(findings: str, user_id: str = "homework-user", session_id: str = "homework-session") -> str:
    """Critique research findings and return a structured verdict."""
    with propagate_attributes(
        user_id=user_id,
        session_id=session_id,
        tags=["critic", "homework-12"],
        metadata={"agent_role": "critic"},
    ):
        result = await critic.ainvoke(
            {"messages": [{"role": "user", "content": findings}]},
            config=langchain_config(user_id=user_id, session_id=session_id, tags=["critic", "homework-12"]),
        )
        return result["structured_response"].model_dump_json(indent=2, ensure_ascii=False)

supervisor = create_agent(
    model=llm,
    tools=[plan, research, critique, save_report],
    # system_prompt=SUPERVISOR_SYSTEM_PROMPT,
    system_prompt=get_text_prompt("supervisor-system-prompt"),
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={"save_report": True}
        )
    ],
    checkpointer=InMemorySaver(),
)