import requests
import uuid
from config.settings import settings


class MCPClient:
    def __init__(self):
        self.url = settings.MCP_SERVER_URL

    def call(self, method: str, params: dict = None):
        payload = {
            "jsonrpc": "2.0",
            "id": str(uuid.uuid4()),
            "method": method,
            "params": params or {}
        }

        res = requests.post(self.url, json=payload)
        res.raise_for_status()
        return res.json()["result"]

    def list_tools(self):
        return self.call("tools/list")

    def call_tool(self, name: str, arguments: dict):
        return self.call("tools/call", {
            "name": name,
            "arguments": arguments
        })