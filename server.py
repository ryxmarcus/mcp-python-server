from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("Echo Server")

@mcp.tool()
def echo(message: str) -> str:
    """
    Echo back the input message.
    """
    return f"Echo: {message}"

if __name__ == "__main__":
    mcp.run()
