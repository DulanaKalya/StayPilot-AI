"""Lightweight MCP health check.

Verifies that an MCP client can initialize a session with the
StayPilot hotel server and discover the expected tools. It does
not execute any tool, so no database, Qdrant or LLM calls are made.

Usage (from backend/):
    uv run python -m scripts.check_mcp_health

Override the URL with MCP_HEALTH_URL, e.g. http://mcp:8002/mcp
"""

import asyncio
import os
import sys

from mcp import ClientSession
from mcp.client.streamable_http import (
    streamable_http_client
)


MCP_URL = os.getenv(
    "MCP_HEALTH_URL",
    "http://127.0.0.1:8002/mcp"
)

EXPECTED_TOOLS = {
    "get_room_types",
    "check_room_availability",
    "search_hotel_knowledge"
}


async def main() -> None:

    async with asyncio.timeout(10):

        async with streamable_http_client(
            MCP_URL
        ) as (read, write, _):

            async with ClientSession(
                read,
                write
            ) as session:

                await session.initialize()

                result = await session.list_tools()

    available_tools = {
        tool.name for tool in result.tools
    }

    missing_tools = EXPECTED_TOOLS - available_tools

    if missing_tools:
        raise RuntimeError(
            "Missing MCP tools: "
            + ", ".join(sorted(missing_tools))
        )

    print("MCP health check passed.\n")

    for tool_name in sorted(available_tools):
        print(f"Available tool: {tool_name}")


if __name__ == "__main__":

    try:
        asyncio.run(main())

    except Exception as error:
        print(
            f"MCP health check failed: {error!r}",
            file=sys.stderr
        )
        sys.exit(1)
