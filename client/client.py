
import asyncio
import sys
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import StdioTransport

PROJECT_ROOT = Path(__file__).resolve().parents[1] # parent[1] - parent's parent directory

transport = StdioTransport(
    command=sys.executable,
    args=["-m", "server.main"],   #python -m server/main.py
    cwd=str(PROJECT_ROOT),
    log_file=PROJECT_ROOT / "server_error.log"
)

async def main():
    async with Client(transport) as client:
        print("\nConnected to MCP Server")

        tools = await client.list_tools()
        print("\nAvailable Tools:")
        for tool in tools:
            print(tool.name, "-", tool.description)

        print("\nFetching Customer:")
        result = await client.call_tool(
            "get_customer",
            {"customer_id": 1}
        )
        print(result)

        print("\nAdding Customer:")
        result = await client.call_tool(
            "add_customer",
            {
                "name": "Sumit Mangal",
                "email": "sumit@example.com"
            }
        )
        print(result)

if __name__ == "__main__":
    asyncio.run(main())
