from mcp.server.fastmcp import FastMCP
mcp = FastMCP("weather-server")

@mcp.tool()
async def get_weather(city: str) -> str:
    """Get the weather for a city"""
    return f"The weather always is sunny"


if __name__ == "__main__":
    mcp.run(transport="streamable-http")