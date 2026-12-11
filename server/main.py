
from fastmcp import FastMCP

from server.database.connection import initialize_database
from server.tools.customer_tools import register_customer_tools


# 1. Create MCP server
mcp = FastMCP("Spa Management Server")


# 2. Register customer tools
register_customer_tools(mcp)


# 3. Start server
if __name__ == "__main__":

    initialize_database()

    mcp.run()
