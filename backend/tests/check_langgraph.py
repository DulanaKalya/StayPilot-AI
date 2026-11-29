from typing import TypedDict

from langgraph.graph import StateGraph, START, END


class State(TypedDict):

    guest_name: str

    message: str


def welcome_guest(state: State):

    return {
        "message": f"Welcome, {state['guest_name']}!"
    }


def introduce_hotel(state: State):

    return {
        "message": (
            state["message"]
            + " Welcome to Azure Bay Resort."
        )
    }


builder = StateGraph(State)

builder.add_node(
    "welcome",
    welcome_guest
)

builder.add_node(
    "introduce",
    introduce_hotel
)

builder.add_edge(START, "welcome")

builder.add_edge("welcome", "introduce")

builder.add_edge("introduce", END)

graph = builder.compile()


if __name__ == "__main__":

    result = graph.invoke({
        "guest_name": "Kavindu",
        "message": ""
    })

    print(result)