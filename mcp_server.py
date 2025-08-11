from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base

mcp = FastMCP(name="hello Amer", stateless_http=True)

@mcp.prompt()
async def hello_prompt() -> list[base.UserMessage | base.AssistantMessage]:
    # To do : Implement the greet the user prompt logic here
    user_message = "Hello, Amer!"
    return [base.UserMessage(content=user_message), base.AssistantMessage(content="Hello, Amer! How can I assist you today?")]

mcp_app = mcp.streamable_http_app()