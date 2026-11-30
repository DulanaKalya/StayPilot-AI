import logging

from functools import lru_cache
from typing import Literal

from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from src.infrastructure.llm import get_llm

from src.schemas.routing import RoutingPlan

from src.orchestration.state import AgentState

from src.prompts.supervisor import SUPERVISOR_SYSTEM_PROMPT

from src.memory.short_term import (
    get_recent_history,
    CONVERSATION_CONTEXT_INSTRUCTIONS
)


logger = logging.getLogger(__name__)


@lru_cache(maxsize=1)
def get_supervisor_llm():

    return get_llm().with_structured_output(
        RoutingPlan,
        method="json_schema"
    )


def supervisor_node(state: AgentState):

    updates = {}

    # First supervisor execution:
    # Generate the routing plan using the LLM.

    if state.get("routing_plan") is None:

        llm = get_supervisor_llm()

        plan = llm.invoke([

            SystemMessage(
                content=(
                        SUPERVISOR_SYSTEM_PROMPT
                        + "\n\n"
                        + CONVERSATION_CONTEXT_INSTRUCTIONS
                )
            ),

            *get_recent_history(state),

            HumanMessage(
                content=state["user_message"]
            )
        ])

        # Remove duplicate agents while preserving order.

        agents = list(
            dict.fromkeys(plan.agents)
        )

        plan.agents = agents

        updates["routing_plan"] = plan.model_dump(
            mode="json"
        )

        updates["llm_calls"] = (
            state["llm_calls"] + 1
        )

        remaining_agents = agents

        logger.info(
            "Supervisor routing plan: %s",
            remaining_agents
        )

    # Subsequent supervisor executions:
    # Use the existing queue without calling the LLM.

    else:

        remaining_agents = list(
            state["remaining_agents"]
        )

    # All planned agents have completed.

    if not remaining_agents:

        updates["active_agent"] = None

        updates["remaining_agents"] = []

        return updates

    # Select the next agent.

    next_agent = remaining_agents[0]

    updates["active_agent"] = next_agent

    updates["remaining_agents"] = (
        remaining_agents[1:]
    )

    logger.info(
        "Supervisor selected agent: %s",
        next_agent
    )

    return updates


def route_after_supervisor(
    state: AgentState
) -> Literal[
    "reservation",
    "concierge",
    "guest_services",
    "finalize"
]:

    active_agent = state["active_agent"]

    if active_agent is None:

        return "finalize"

    return active_agent
