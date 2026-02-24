import os
from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

SERVER_PATH = os.path.join(os.path.dirname(__file__), "mcp_server.py")

root_agent = LlmAgent(
    model=LiteLlm(model="mistral/mistral-tiny"),
    name="notes_agent",
    instruction="You are a helpful notes assistant.",
    tools=[
        MCPToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="fastmcp",
                    args=["run", SERVER_PATH]
                ),
                timeout=30,
            )
        )
    ]
)