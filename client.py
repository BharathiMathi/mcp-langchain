from tabnanny import verbose
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_mcp_adapters.client import MultiServerMCPClient
from dotenv import load_dotenv
import asyncio

# Load env vars (no manual os.environ assignment!)
load_dotenv()


async def main():
    mcp_client = MultiServerMCPClient(
        {
            "math-server": {
                "command": "python",
                "args": ["mathserver.py"],
                "transport": "stdio",
            },
            "weather-server": {
                "url": "http://127.0.0.1:8000/mcp",
                "transport": "streamable-http",
            },
        }
    )

    # ✅ MCP tools MUST be awaited
    tools = await mcp_client.get_tools()

    llm = ChatGroq(model="llama-3.1-8b-instant")

    # ✅ Create agent
    agent = create_agent(llm, tools)


    # ✅ Correct input format
    result = await agent.ainvoke(
        {
    "messages": [
        {"role": "user", "content": "What is the weather in Tokyo?"}
    ]
}
    )

    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
