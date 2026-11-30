import logging

from typing import Literal

from langgraph.runtime import Runtime

from langgraph.types import interrupt, Command

from src.orchestration.state import AgentState

from src.orchestration.context import AgentContext

from src.services.action_executor import (
    execute_pending_action
)

from langchain_core.messages import HumanMessage

logger = logging.getLogger(__name__)


def route_to_confirmation(
    state: AgentState
) -> Literal["bind_confirmation", "finish"]:

    if state["pending_action"] is not None:

        return "bind_confirmation"

    return "finish"


def bind_confirmation_node(
    state: AgentState,
    runtime: Runtime[AgentContext]
):

    if state["pending_action"] is None:

        raise ValueError(
            "No pending action exists."
        )

    return {
        "confirmation_owner": str(
            runtime.context.guest_id
        ),

        "confirmation_approved": None,

        "action_response": None
    }


def confirmation_node(
    state: AgentState,
    runtime: Runtime[AgentContext]
):

    pending_action = state["pending_action"]

    if pending_action is None:

        raise ValueError(
            "No pending action exists."
        )

    if state["confirmation_owner"] != str(
        runtime.context.guest_id
    ):

        raise PermissionError(
            "Unauthorized confirmation."
        )

    decision = interrupt({
        "type": "action_confirmation",

        "action_id": pending_action["action_id"],

        "action": pending_action["action"],

        "summary": pending_action["summary"],

        "message": "Do you approve this operation?"
    })

    # Validate the external approval response.

    if (
        not isinstance(decision, dict)

        or decision.get("action_id")
        != pending_action["action_id"]

        or type(decision.get("approved")) is not bool
    ):

        raise ValueError(
            "Invalid confirmation response."
        )

    return {
        "confirmation_approved": decision["approved"],

        "messages": [
            HumanMessage(
                content=(
                    "I approve the pending operation."
                    if decision["approved"]
                    else "I reject the pending operation."
                )
            )
        ]
    }


def execute_action_node(
    state: AgentState,
    runtime: Runtime[AgentContext]
):

    pending_action = state["pending_action"]

    if pending_action is None:

        raise ValueError(
            "No pending action exists."
        )

    if state["confirmation_owner"] != str(
        runtime.context.guest_id
    ):

        raise PermissionError(
            "Unauthorized operation."
        )

    if state["confirmation_approved"] is False:

        answer = (
            "Operation declined. "
            "No database changes have been made."
        )

    elif state["confirmation_approved"] is True:

        try:

            answer = execute_pending_action(
                guest_id=runtime.context.guest_id,

                pending_action=pending_action,

                approved=True
            )

        except ValueError as error:

            answer = (
                "Unable to complete the operation. "
                f"{error}"
            )

        except Exception:

            logger.exception(
                "Confirmed operation failed."
            )

            answer = (
                "I couldn't verify whether the operation "
                "completed successfully. Please check its "
                "current status before trying again."
            )

    else:

        raise ValueError(
            "Operation has not been authorized."
        )

    return {
        "pending_action": None,

        "confirmation_approved": None,

        "confirmation_owner": None,

        "action_response": answer
    }


def resume_confirmation(
    graph,
    config: dict,
    context: AgentContext,
    action_id: str,
    approved: bool
):

    if type(approved) is not bool:

        raise ValueError(
            "Approval must be a boolean."
        )

    snapshot = graph.get_state(config)

    if snapshot.values.get(
        "confirmation_owner"
    ) != str(context.guest_id):

        raise PermissionError(
            "Unauthorized confirmation thread."
        )

    pending_action = snapshot.values.get(
        "pending_action"
    )

    if pending_action is None:

        raise ValueError(
            "No pending operation exists."
        )

    if pending_action["action_id"] != action_id:

        raise ValueError(
            "Confirmation action ID does not match."
        )

    if "confirmation" not in snapshot.next:

        raise ValueError(
            "Graph is not awaiting confirmation."
        )

    if not any(
        task.interrupts
        for task in snapshot.tasks
    ):

        raise ValueError(
            "No active confirmation interrupt."
        )

    return graph.invoke(
        Command(
            resume={
                "action_id": action_id,

                "approved": approved
            }
        ),

        config=config,

        context=context
    )