import asyncio

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from src.mcp_clients.hotel_client import (
    hotel_mcp_client,
    ALLOWED_MCP_TOOLS
)

from src.tools.mcp_tools import (
    get_room_types,
    check_room_availability,
    search_hotel_knowledge
)


def main():

    discovered = asyncio.run(
        hotel_mcp_client.discover_tools()
    )

    discovered_names = {
        tool["name"]
        for tool in discovered
    }

    assert discovered_names == ALLOWED_MCP_TOOLS

    print("PASS: MCP tool discovery.")

    rooms = get_room_types.invoke({})

    assert isinstance(rooms, list)
    assert rooms

    print("PASS: Remote room types.")
    print(rooms)

    today = datetime.now(
        ZoneInfo("Asia/Colombo")
    ).date()

    check_in = today + timedelta(days=7)

    check_out = check_in + timedelta(days=3)

    availability = check_room_availability.invoke({
        "check_in": check_in.isoformat(),
        "check_out": check_out.isoformat(),
        "num_guests": 2,
        "room_type": "Deluxe"
    })

    assert "available" in availability
    assert "options" in availability

    print("PASS: Remote availability.")
    print(availability)

    knowledge = search_hotel_knowledge.invoke({
        "query": "Swimming pool opening hours"
    })

    assert isinstance(
        knowledge.get("documents"),
        list
    )

    assert knowledge["documents"]

    print("PASS: Remote knowledge retrieval.")

    print("\nAll MCP adapter checks passed.")


if __name__ == "__main__":
    main()
