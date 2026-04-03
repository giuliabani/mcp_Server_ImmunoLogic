from mcp.server.fastmcp import FastMCP

# Create the mcp Server instance with the name "ImmunoLogic"
mcp = FastMCP("ImmunoLogic")


@mcp.tool()
def greet() -> str:
    """Print a welcoming message from ImmunoLogic."""
    return "Hi, I'm ImmunoLogic!"

if __name__ == "__main__":
    mcp.run()
