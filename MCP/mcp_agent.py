import asyncio
import os
import json
from unittest import result
from openai import OpenAI
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from dotenv import load_dotenv

load_dotenv()
os.environ["GITHUB_TOKEN"]


client = OpenAI()

async def main():
    # Connect to GitHub MCP server via stdio
    server_params = StdioServerParameters(
        command="npx",
        args=["@modelcontextprotocol/server-github"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize MCP session
            await session.initialize()

            # ---------------------------
            # 1. List available tools
            # ---------------------------
            tools = await session.list_tools()
            print("\nAvailable MCP tools:")
            #for t in tools:
                #print("-", t["name"])
            #    print("-", t)

            # ---------------------------
            # 2. Call list_repositories
            # ---------------------------
            result = await session.call_tool("search_repositories", {"query": "user:vijay8689"})
            #print(result.output)

            # ---------------------------
            # 3. Print repo names
            # ---------------------------
            print("\nRepo full_name values:")
            
            # The response is in result.content[0].text as a JSON string
            try:
                if hasattr(result, "content") and result.content and hasattr(result.content[0], "text"):
                    data = json.loads(result.content[0].text)
                    if "items" in data:
                        for repo in data["items"]:
                            print(repo["full_name"])
                    else:
                        print("No 'items' key in response:", data)
                else:
                    print("No content in result or unexpected format:", result)
            except Exception as e:
                print("Error parsing response:", e)


if __name__ == "__main__":
    asyncio.run(main())



