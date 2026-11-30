from langchain_core.tools import tool

from langgraph.runtime import Runtime

from src.orchestration.state import AgentState

from src.orchestration.context import AgentContext

from src.services.tool_chat_service import ToolChatService

from src.tools.knowledge_tools import (
    search_hotel_knowledge as knowledge_search_tool
)

from src.prompts.concierge_agent import (
    CONCIERGE_AGENT_SYSTEM_PROMPT
)

from src.memory.short_term import get_recent_history

from src.memory.procedural import build_agent_prompt

def concierge_node(
    state: AgentState,
    runtime: Runtime[AgentContext]
):

    guest_id = runtime.context.guest_id

    retrieved_documents = []

    @tool
    def search_hotel_knowledge(query: str) -> dict:
        """Search the hotel knowledge base for information
        about facilities, policies, restaurant menus,
        transportation and local attractions.

        Args:
            query: A clear standalone search query.
        """

        result = knowledge_search_tool.invoke({
            "query": query
        })

        retrieved_documents.extend(
            result.get("documents", [])
        )

        return result

    system_prompt = build_agent_prompt(
        agent="concierge",
        base_prompt=CONCIERGE_AGENT_SYSTEM_PROMPT
    )

    service = ToolChatService(
        guest_id=guest_id,

        tools=[
            search_hotel_knowledge
        ],

        system_prompt=system_prompt

    )

    answer = service.chat(

        message=state["user_message"],

        history=get_recent_history(state),

        preferences=state.get(
            "guest_preferences",
            {}
        )
    )

    # Programmatic grounding guardrail.

    if not retrieved_documents:

        answer = (
            "I couldn't verify that information "
            "from our hotel knowledge base. "
            "Please contact reception for assistance."
        )

    return {
        "agent_results": [
            {
                "agent": "concierge",
                "answer": answer
            }
        ],

        "llm_calls": (
            state["llm_calls"] + service.llm_calls
        )
    }