from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")


@mcp.tool()
async def get_weather(location: str) -> str:
    """Get the weather location"""
    return "It's always raining in India"
if __name__ == "__main__":
    print("starting server")
    mcp.run(transport="streamable-http")
    print("server exited")
