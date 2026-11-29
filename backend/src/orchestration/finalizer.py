from langchain_core.messages import AIMessage

from src.orchestration.state import AgentState


def finalize_node(state: AgentState):

    routing_plan = state["routing_plan"]

    route_type = routing_plan["route_type"]

    if route_type == "greeting":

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