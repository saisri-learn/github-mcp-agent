import json
from langchain.agents import Tool
from mcp.client import MCPClient

client = MCPClient()


def build_langchain_tools():
    tools_data = client.list_tools()["tools"]

    tools = []

    for t in tools_data:
        name = t["name"]
        description = t.get("description", "MCP Tool")

        def make_func(tool_name):
            def _tool_func(input_text: str):
                try:
                    args = json.loads(input_text)
                except:
                    raise ValueError("Input must be valid JSON")

                return client.call_tool(tool_name, args)
            return _tool_func

        tools.append(
            Tool(
                name=name,
                func=make_func(name),
                description=f"{description}. Input must be JSON."
            )
        )

    return tools