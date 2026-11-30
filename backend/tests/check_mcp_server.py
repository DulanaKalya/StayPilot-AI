import asyncio
import json

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from mcp import ClientSession

from mcp.client.streamable_http import (
    streamable_http_client
)

from src.infrastructure.config import settings


async def call_and_print(
    session: ClientSession,
    name: str,
    arguments: dict
):

    print(f"\nCalling tool: {name}")

    result = await session.call_tool(
        name,
        arguments=arguments
    )

    if result.isError:

        raise RuntimeError(
            f"MCP tool failed: {name}\n"
            f"{result.content}"
        )

    if result.structuredContent is not None:

        print(
            json.dumps(
                result.structuredContent,
                indent=2,
                ensure_ascii=False
            )
        )

    else:

        print(result.content)


async def main():

    async with streamable_http_client(
        settings.mcp_server_url
    ) as (read, write, _):

        async with ClientSession(
            read,
            write
        ) as session:

            # Initialize MCP communication.

            await session.initialize()

            print("Connected to StayPilot MCP server.")

            # Discover available tools.

            response = await session.list_tools()

            print("\nAvailable MCP tools:")

            for tool in response.tools:

                print(f"\n- {tool.name}")

                print(tool.description)

                print(
                    json.dumps(
                        tool.inputSchema,
                        indent=2
                    )
                )

            expected_tools = {
                "get_room_types",
                "check_room_availability",
                "search_hotel_knowledge"
            }

            discovered_tools = {
                tool.name
                for tool in response.tools
            }

            assert discovered_tools == expected_tools

            # Test 1: Room categories.

            await call_and_print(

                session,

                "get_room_types",

                {}
            )

            # Test 2: Room availability.

            today = datetime.now(
                ZoneInfo("Asia/Colombo")
            ).date()

            check_in = today + timedelta(days=7)

            check_out = check_in + timedelta(days=3)

            await call_and_print(

                session,

                "check_room_availability",

                {
                    "check_in": check_in.isoformat(),

                    "check_out": check_out.isoformat(),

                    "num_guests": 2,

                    "room_type": "Deluxe"
                }
            )

            # Test 3: Hotel knowledge.

            await call_and_print(

                session,

                "search_hotel_knowledge",

                {
                    "query": "Swimming pool opening hours"
                }
            )

            print("\nPASS: MCP server checks completed.")


if __name__ == "__main__":

    asyncio.run(main())