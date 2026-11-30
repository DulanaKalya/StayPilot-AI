import asyncio
import logging

from contextlib import asynccontextmanager
from typing import Any

from mcp import ClientSession

from mcp.client.streamable_http import (
    streamable_http_client
)

from src.infrastructure.config import settings


logger = logging.getLogger(__name__)


ALLOWED_MCP_TOOLS = frozenset({
    "get_room_types",
    "check_room_availability",
    "search_hotel_knowledge"
})


class MCPToolError(RuntimeError):
    pass


class HotelMCPClient:

    def __init__(self):

        self.url = settings.mcp_server_url

        self.timeout = settings.mcp_timeout

    @asynccontextmanager
    async def create_session(self):

        async with asyncio.timeout(self.timeout):

            async with streamable_http_client(
                self.url
            ) as (read, write, _):

                async with ClientSession(
                    read,
                    write
                ) as session:

                    await session.initialize()

                    yield session

    async def discover_tools(self) -> list[dict]:

        async with self.create_session() as session:

            response = await session.list_tools()

            return [
                {
                    "name": tool.name,
                    "description": tool.description,
                    "input_schema": tool.inputSchema
                }
                for tool in response.tools
                if tool.name in ALLOWED_MCP_TOOLS
            ]

    async def call_tool_async(
        self,
        name: str,
        arguments: dict[str, Any]
    ):

        if name not in ALLOWED_MCP_TOOLS:

            raise ValueError(
                "Unsupported MCP tool."
            )

        logger.info(
            "Calling remote MCP tool: %s",
            name
        )

        try:

            async with self.create_session() as session:

                result = await session.call_tool(
                    name,
                    arguments=arguments
                )

                if result.isError:

                    raise MCPToolError(
                        "The MCP server reported a tool error."
                    )

                if result.structuredContent is None:

                    raise MCPToolError(
                        "Expected a structured MCP response."
                    )

                return result.structuredContent

        except MCPToolError:

            raise

        except Exception as error:

            logger.exception(
                "MCP communication failed: %s",
                name
            )

            raise MCPToolError(
                "The hotel MCP service is unavailable."
            ) from error

    def call_tool(
        self,
        name: str,
        arguments: dict[str, Any]
    ):

        # This method is intended for synchronous callers.

        try:
            asyncio.get_running_loop()

        except RuntimeError:
            pass

        else:
            raise RuntimeError(
                "Use call_tool_async inside async code."
            )

        return asyncio.run(
            self.call_tool_async(
                name=name,
                arguments=arguments
            )
        )


hotel_mcp_client = HotelMCPClient()