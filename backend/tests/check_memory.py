from langchain_core.messages import (
    HumanMessage,
    AIMessage
)

from langgraph.graph import (
    StateGraph,
    MessagesState,
    START,
    END
)

from langgraph.checkpoint.memory import InMemorySaver


def agent_node(state: MessagesState):

    user_messages = [
        message.content
        for message in state["messages"]
        if isinstance(message, HumanMessage)
    ]

    answer = (
        "Messages I remember: "
        + " | ".join(user_messages)
    )

    return {
        "messages": [
            AIMessage(content=answer)
        ]
    }


builder = StateGraph(MessagesState)

builder.add_node("agent", agent_node)

builder.add_edge(START, "agent")

builder.add_edge("agent", END)


checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer
)


def chat(message: str, thread_id: str):

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=message)
            ]
        },
        config={
            "configurable": {
                "thread_id": thread_id
            }
        }
    )

    print(f"\nThread: {thread_id}")

    print(f"Guest: {message}")

    print(
        f"AI: {result['messages'][-1].content}"
    )


if __name__ == "__main__":

    chat(
        "I prefer Ocean View rooms.",
        "thread-001"
    )

    chat(
        "I am visiting in December.",
        "thread-001"
    )

    chat(
        "I prefer Deluxe rooms.",
        "thread-002"
    )

    chat(
        "There will be two guests.",
        "thread-001"
    )