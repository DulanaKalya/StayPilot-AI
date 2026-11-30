from langgraph.graph import (
    StateGraph,
    START,
    END
)

from langgraph.checkpoint.memory import InMemorySaver

from src.orchestration.state import AgentState

from src.orchestration.context import AgentContext

from src.agents.supervisor import (
    supervisor_node,
    route_after_supervisor
)

from src.agents.reservation_agent import (
    reservation_node
)

from src.agents.concierge_agent import (
    concierge_node
)

from src.agents.guest_services_agent import (
    guest_services_node
)

from src.orchestration.finalizer import (
    finalize_node,
    finalize_action_node
)

from src.orchestration.confirmation import (
    route_to_confirmation,
    bind_confirmation_node,
    confirmation_node,
    execute_action_node
)

from src.orchestration.initialize_turn import (
    initialize_turn_node
)

from src.orchestration.memory_node import (
    guest_memory_node
)

def build_multi_agent_graph(
    checkpointer=None
):

    builder = StateGraph(
        AgentState,
        context_schema=AgentContext
    )

    # -------------------------------
    # Register agent nodes
    # -------------------------------
    builder.add_node(
        "guest_memory",
        guest_memory_node
    )

    builder.add_node(
        "initialize_turn",
        initialize_turn_node
    )

    builder.add_node(
        "supervisor",
        supervisor_node
    )

    builder.add_node(
        "reservation",
        reservation_node
    )

    builder.add_node(
        "concierge",
        concierge_node
    )

    builder.add_node(
        "guest_services",
        guest_services_node
    )

    # -------------------------------
    # Register response nodes
    # -------------------------------

    builder.add_node(
        "finalize",
        finalize_node
    )

    builder.add_node(
        "finalize_action",
        finalize_action_node
    )

    # -------------------------------
    # Register confirmation nodes
    # -------------------------------

    builder.add_node(
        "bind_confirmation",
        bind_confirmation_node
    )

    builder.add_node(
        "confirmation",
        confirmation_node
    )

    builder.add_node(
        "execute_action",
        execute_action_node
    )

    # -------------------------------
    # Entry point
    # -------------------------------

    builder.add_edge(
        START,
        "initialize_turn"
    )

    builder.add_edge(
        "initialize_turn",
        "guest_memory"
    )

    builder.add_edge(
        "guest_memory",
        "supervisor"
    )

    # -------------------------------
    # Supervisor routing
    # -------------------------------

    builder.add_conditional_edges(
        "supervisor",
        route_after_supervisor,
        {
            "reservation": "reservation",
            "concierge": "concierge",
            "guest_services": "guest_services",
            "finalize": "finalize"
        }
    )

    # Specialized agents return
    # control to the supervisor.

    builder.add_edge(
        "reservation",
        "supervisor"
    )

    builder.add_edge(
        "concierge",
        "supervisor"
    )

    builder.add_edge(
        "guest_services",
        "supervisor"
    )

    # -------------------------------
    # Confirmation routing
    # -------------------------------

    builder.add_conditional_edges(
        "finalize",
        route_to_confirmation,
        {
            "bind_confirmation": "bind_confirmation",
            "finish": END
        }
    )

    builder.add_edge(
        "bind_confirmation",
        "confirmation"
    )

    builder.add_edge(
        "confirmation",
        "execute_action"
    )

    builder.add_edge(
        "execute_action",
        "finalize_action"
    )

    builder.add_edge(
        "finalize_action",
        END
    )

    # -------------------------------
    # Compile with checkpointing
    # -------------------------------

    if checkpointer is None:

        checkpointer = InMemorySaver()

    return builder.compile(
        checkpointer=checkpointer
    )
