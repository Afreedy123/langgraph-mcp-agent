import os
import asyncio

from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

load_dotenv()


async def main():

    api_key = os.getenv("GROQ_API_KEY")

    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathserver.py"],
                "transport": "stdio",
            },
            "weather": {
                "url": "http://127.0.0.1:8000/mcp",
                "transport": "streamable-http",
            },
        }
    )

    print("Loading MCP tools...")

    tools = await client.get_tools()

    print(f"Loaded {len(tools)} tools.")

    model = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
        api_key=api_key,
    )

    agent = create_react_agent(model, tools)

    print("\n========== MATH ==========")

    math_response = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "What is 245 * 17?"
                }
            ]
        }
    )

    print(math_response["messages"][-1].content)

    print("\n========== WEATHER ==========")

    weather_response = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "What is the weather in Tokyo?"
                }
            ]
        }
    )

    print(weather_response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())