import asyncio
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import PythonStdioTransport


async def main():
    server_path = Path(__file__).with_name("p.py")
    transport = PythonStdioTransport(
        script_path=server_path,
        args=["stdio"],
    )

    async with Client(transport) as client:
        tools = await client.list_tools()
        print("Available Tools:", tools)

        add_result = await client.call_tool(
            "add",
            {"a": 10, "b": 20},
        )
        print("Add Result:", add_result.data)

        multiply_result = await client.call_tool(
            "multiply",
            {"a": 10, "b": 5},
        )
        print("Multiply Result:", multiply_result.data)

        return {
            "add": add_result.data,
            "multiply": multiply_result.data,
        }


if __name__ == "__main__":
    asyncio.run(main())
