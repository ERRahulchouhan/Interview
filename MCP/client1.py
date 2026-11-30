
import asyncio

from fastmcp import Client

async def main():

    # Connect to the MCP server over HTTP
    async with Client("http://127.0.0.1:8000/mcp") as client:

        # Get available tools
        tools = await client.list_tools()
        print("Available Tools:", tools)

        # Call add tool
        add_result = await client.call_tool(
            "add",
            {"a": 10, "b": 20}
        )

        print("Add Result:", add_result.data)

        # Call multiply tool
        multiply_result = await client.call_tool(
            "multiply",
            {"a": 10, "b": 5}
        )

        print("Multiply Result:", multiply_result.data)

        return {
            "add": add_result.data,
            "multiply": multiply_result.data,
        }


if __name__ == "__main__":
    asyncio.run(main())
