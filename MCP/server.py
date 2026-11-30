
from fastmcp import FastMCP

mcp = FastMCP("my")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b


if __name__ == "__main__":
    import sys

    transport = sys.argv[1] if len(sys.argv) > 1 else "stdio"

    if transport == "stdio":
        mcp.run(transport="stdio")

    elif transport == "http":
        mcp.run(
            transport="http",
            host="127.0.0.1",
            port=8000,
            path="/mcp"
        )
