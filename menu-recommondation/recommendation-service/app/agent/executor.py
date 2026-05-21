from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.language_models.chat_models import BaseChatModel

from app.agent.prompts import agent_prompt
from app.tools import ALL_TOOLS


def build_agent_executor(llm: BaseChatModel) -> AgentExecutor:
    llm_with_tools = llm.bind_tools(ALL_TOOLS)
    agent = create_tool_calling_agent(llm_with_tools, ALL_TOOLS, agent_prompt)
    return AgentExecutor(
        agent=agent,
        tools=ALL_TOOLS,
        verbose=True,
        max_iterations=5,
        return_intermediate_steps=True,
    )
