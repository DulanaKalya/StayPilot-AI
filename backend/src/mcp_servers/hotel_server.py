import json
import logging

from typing import Any, Annotated

from pydantic import Field

from mcp.server.fastmcp import FastMCP

from mcp.server.fastmcp.exceptions import ToolError

from mcp.server.transport_security import (
    TransportSecuritySettings
)

from mcp.types import ToolAnnotations

from src.infrastructure.config import settings

from src.tools.hotel_tools import (
    get_room_types as room_types_tool,
    check_room_availability as availability_tool
)

from src.tools.knowledge_tools import (
    search_hotel_knowledge as knowledge_tool
)


logger = logging.getLogger(__name__)


mcp = FastMCP(

    name="StayPilot Hotel Server",

    instructions=(
        "Provides read-only hotel room information, "
        "room availability and hotel knowledge. "
        "All prices are in USD."
    ),

    host=settings.mcp_host,

    port=settings.mcp_port,

    stateless_http=True,

    json_response=True,

    # DNS rebinding protection. This is not authentication:
    # the MCP server must stay on a restricted internal network.
    transport_security=TransportSecuritySettings(

        enable_dns_rebinding_protection=True,

        allowed_hosts=[
            f"localhost:{settings.mcp_port}",
            f"127.0.0.1:{settings.mcp_port}",
            f"mcp:{settings.mcp_port}"
        ],

        # Only server-side Python clients call this server,
        # so no browser origins are allowed.
        allowed_origins=[]
    )
)


def execute_read_tool(
    selected_tool,
    arguments: dict
):

    try:

        logger.info(
            "Executing MCP tool: %s",
            selected_tool.name
        )

        result = selected_tool.invoke(arguments)

        # Convert Decimal, UUID and other values
        # into JSON-compatible representations.

        return json.loads(
            json.dumps(
                result,
                default=str,
                ensure_ascii=False
            )
        )

    except Exception:

        logger.exception(
            "MCP tool execution failed: %s",
            selected_tool.name
        )

        raise ToolError(
            "Unable to retrieve the requested hotel information."
        ) from None


@mcp.tool(
    annotations=ToolAnnotations(
        readOnlyHint=True
    )
)
def get_room_types() -> list[dict[str, Any]]:
    """Retrieve hotel room categories, prices, capacity,
    descriptions and available amenities."""

    return execute_read_tool(
        selected_tool=room_types_tool,
        arguments={}
    )


@mcp.tool(
    annotations=ToolAnnotations(
        readOnlyHint=True
    )
)
def check_room_availability(

    check_in: str,

    check_out: str,

    num_guests: Annotated[int, Field(ge=1)],

    room_type: str | None = None

) -> dict[str, Any]:
    """Check current room availability and total pricing.

    check_in and check_out must use YYYY-MM-DD format.
    Optionally filter by room category.
    Availability is not a guaranteed reservation.
    """

    return execute_read_tool(

        selected_tool=availability_tool,

        arguments={
            "check_in": check_in,

            "check_out": check_out,

            "num_guests": num_guests,

            "room_type": room_type
        }
    )


@mcp.tool(
    annotations=ToolAnnotations(
        readOnlyHint=True
    )
)
def search_hotel_knowledge(

    query: Annotated[
        str,
        Field(min_length=1, max_length=2000)
    ]

) -> dict[str, Any]:
    """Search hotel knowledge for facilities, policies,
    restaurant menus, transportation and general information.

    Retrieved documents must explicitly support the answer.
    No matching document does not prove a service is unavailable.
    """

    return execute_read_tool(

        selected_tool=knowledge_tool,

        arguments={
            "query": query
        }
    )


def main():

    logging.basicConfig(
        level=logging.INFO
    )

    mcp.run(
        transport="streamable-http"
    )


if __name__ == "__main__":

    main()
