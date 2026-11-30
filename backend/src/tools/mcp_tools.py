from typing import Any

from langchain_core.tools import tool

from src.mcp_clients.hotel_client import (
    hotel_mcp_client,
    MCPToolError
)


@tool
def get_room_types() -> list[dict[str, Any]]:
    """Retrieve hotel room categories, prices,
    capacity, descriptions and amenities."""

    result = hotel_mcp_client.call_tool(
        name="get_room_types",
        arguments={}
    )

    rooms = result.get("result")

    if (
        not isinstance(rooms, list)
        or not all(
            isinstance(room, dict)
            for room in rooms
        )
    ):

        raise MCPToolError(
            "Invalid room types response."
        )

    return rooms


@tool
def check_room_availability(
    check_in: str,
    check_out: str,
    num_guests: int,
    room_type: str | None = None
) -> dict:
    """Check current room availability and total price.

    Dates must use YYYY-MM-DD format.
    Optionally filter by room category.
    """

    return hotel_mcp_client.call_tool(

        name="check_room_availability",

        arguments={
            "check_in": check_in,
            "check_out": check_out,
            "num_guests": num_guests,
            "room_type": room_type
        }
    )


@tool
def search_hotel_knowledge(
    query: str
) -> dict:
    """Search hotel knowledge for facilities,
    policies, menus and general information.

    Use retrieved evidence to support answers.
    """

    result = hotel_mcp_client.call_tool(
        name="search_hotel_knowledge",
        arguments={"query": query}
    )

    if not isinstance(
        result.get("documents"),
        list
    ):

        raise MCPToolError(
            "Invalid hotel knowledge response."
        )

    return result
