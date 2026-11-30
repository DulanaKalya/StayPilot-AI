from langchain_core.messages import AIMessage

from src.orchestration.state import AgentState


def finalize_node(state: AgentState):

    routing_plan = state["routing_plan"]

    route_type = routing_plan["route_type"]

    memory_notice = state.get("memory_notice")

    if route_type == "preference_update":

        answer = (
            memory_notice
            or "No supported preference update "
               "could be verified."
        )

    elif route_type == "preference_query":

        preferences = state.get(
            "guest_preferences",
            {}
        )

        if state.get("memory_read_failed"):

            answer = (
                "I couldn't retrieve your saved "
                "preferences right now."
            )

        elif preferences:

            lines = [
                f"{key.replace('_', ' ').capitalize()}: "
                f"{value}"
                for key, value in preferences.items()
            ]

            answer = (
                "Your saved preferences:\n"
                + "\n".join(lines)
            )

        else:

            answer = (
                "You do not currently have any "
                "saved preferences."
            )

    elif route_type == "greeting":

        answer = (
            "Welcome to Azure Bay Resort! "
            "How can I assist you today?"
        )

    elif route_type == "unsupported":

        answer = (
            "I'm StayPilot AI, your hotel assistant. "
            "I can help with reservations, hotel "
            "information and guest services."
        )

    else:

        answers = [
            result["answer"]
            for result in state["agent_results"]
            if result["answer"].strip()
        ]

        answer = "\n\n".join(answers)

        if not answer:

            answer = (
                "I couldn't complete your request. "
                "Please try again."
            )

    if (
        memory_notice
        and route_type != "preference_update"
    ):

        answer += "\n\n" + memory_notice

    return {
        "final_response": answer,

        "messages": [
            AIMessage(content=answer)
        ]
    }


def finalize_action_node(state: AgentState):

    answer = state["action_response"]

    if not answer:

        answer = (
            "The operation result could not be verified. "
            "Please check its current status."
        )

    return {
        "final_response": answer,

        "messages": [
            AIMessage(content=answer)
        ]
    }