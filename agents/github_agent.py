from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from llm.llm_provider import get_llm
from mcp.tool_loader import build_langchain_tools


SYSTEM_PROMPT = """
You are an autonomous GitHub automation agent using MCP tools.

Capabilities:
- Discover available tools dynamically
- Use tools to perform actions

Goal:
1. Generate project files
2. Create branch
3. Commit files
4. Create PR

Rules:
- ALWAYS use available MCP tools
- Input must be valid JSON
- Think step-by-step
"""


def create_agent():
    tools = build_langchain_tools()
    llm = get_llm()

    # Create prompt template for ReAct agent
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])

    # Create the agent
    agent = create_tool_calling_agent(llm, tools, prompt)

    # Create agent executor
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True,
        max_iterations=10
    )

    return agent_executor


def run_agent(prompt: str):
    agent_executor = create_agent()
    result = agent_executor.invoke({"input": prompt})
    return result["output"]