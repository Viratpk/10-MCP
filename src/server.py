from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Jarvis MCP Server")


@mcp.tool()
def calculator(a: int, b: int) -> int:
    """
    Add two numbers.
    """
    return a + b


@mcp.tool()
def multiply(a: int, b: int) -> int:
    """
    Multiply two numbers.
    """
    return a * b


@mcp.tool()
def greet(name: str) -> str:
    """
    Greet a person.
    """
    return f"Hello {name}! Welcome to Jarvis."


if __name__ == "__main__":
    mcp.run()
