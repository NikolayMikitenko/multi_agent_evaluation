from config import Settings, RESEARCH_SYSTEM_PROMPT 
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from tools import web_search, read_url, knowledge_search
from prompt_loader import get_text_prompt

settings = Settings()

llm = ChatOpenAI(
        model=settings.openai_lm_model,
        temperature=settings.temperature,
        base_url=settings.openai_api_base,
        api_key=settings.openai_api_key
    )

researcher = create_agent(
    model=llm,
    tools=[web_search, read_url, knowledge_search],
    # system_prompt=RESEARCH_SYSTEM_PROMPT,
    system_prompt=get_text_prompt("researcher-system-prompt"),
)

