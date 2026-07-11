from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")


@mcp.tool()
async def get_weather(city: str) -> str:
    """Returns dummy weather information."""
    return f"The current weather in {city} is 27°C and Sunny."


if __name__ == "__main__":
    mcp.run(transport="streamable-http")