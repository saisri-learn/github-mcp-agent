from langchain.agents import initialize_agent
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

    return initialize_agent(
        tools=tools,
        llm=get_llm(),
        agent="zero-shot-react-description",
        verbose=True
    )


def run_agent(prompt: str):
    agent = create_agent()
    return agent.run(f"{SYSTEM_PROMPT}\nUser Request: {prompt}")