import logging

from threading import Lock
from uuid import UUID, uuid4

#from langgraph.checkpoint.memory import InMemorySaver

from src.orchestration.state import create_initial_state

from src.orchestration.context import AgentContext

from src.orchestration.multi_agent_graph import (
    build_multi_agent_graph
)

from src.orchestration.confirmation import (
    resume_confirmation
)

from src.schemas.chat import (
    ChatResponse,
    ConfirmationDetails
)


logger = logging.getLogger(__name__)


class ConfirmationNotFound(Exception):
    pass


class ConfirmationConflict(Exception):
    pass


class GraphChatService:

    def __init__(self, checkpointer):

        self.checkpointer = checkpointer

        self.graph = build_multi_agent_graph(
            checkpointer=self.checkpointer
        )

        self.lock = Lock()

    @staticmethod
    def build_config(thread_id: UUID):

        return {
            "configurable": {
                "thread_id": str(thread_id)
            },
            "recursion_limit": 30
        }

    @staticmethod
    def format_response(
        result: dict,
        thread_id: UUID
    ) -> ChatResponse:

        interrupts = result.get(
            "__interrupt__",
            ()
        )

        if interrupts:

            payload = interrupts[0].value

            return ChatResponse(
                thread_id=thread_id,

                status="awaiting_confirmation",

                response=result["final_response"],

                confirmation=ConfirmationDetails(
                    action_id=payload["action_id"],
                    action=payload["action"],
                    summary=payload["summary"]
                ),

                llm_calls=result["llm_calls"]
            )

        return ChatResponse(
            thread_id=thread_id,

            status="completed",

            response=result["final_response"],

            confirmation=None,

            llm_calls=result["llm_calls"]
        )

    def cleanup_thread(self, thread_id: UUID):

        try:

            self.checkpointer.delete_thread(
                str(thread_id)
            )

        except Exception:

            logger.exception(
                "Checkpoint cleanup failed."
            )

    def chat(
        self,
        guest_id: UUID,
        message: str
    ) -> ChatResponse:

        thread_id = uuid4()

        config = self.build_config(thread_id)

        context = AgentContext(
            guest_id=guest_id
        )

        initial_state = create_initial_state(
            message
        )

        with self.lock:

            try:

                result = self.graph.invoke(
                    initial_state,

                    config=config,

                    context=context
                )

                response = self.format_response(
                    result,
                    thread_id
                )

            except Exception:

                self.cleanup_thread(thread_id)

                raise

            if response.status == "completed":

                self.cleanup_thread(thread_id)

            return response

    def confirm(
        self,
        guest_id: UUID,
        thread_id: UUID,
        action_id: UUID,
        approved: bool
    ) -> ChatResponse:

        config = self.build_config(thread_id)

        context = AgentContext(
            guest_id=guest_id
        )

        with self.lock:

            snapshot = self.graph.get_state(config)

            # Verify ownership before exposing
            # any information about the proposal.

            if snapshot.values.get(
                "confirmation_owner"
            ) != str(guest_id):

                raise ConfirmationNotFound(
                    "Confirmation not found."
                )

            pending_action = snapshot.values.get(
                "pending_action"
            )

            if pending_action is None:

                raise ConfirmationConflict(
                    "No pending operation exists."
                )

            if pending_action["action_id"] != str(action_id):

                raise ConfirmationConflict(
                    "Action ID does not match."
                )

            if (
                "confirmation" not in snapshot.next

                or not any(
                    task.interrupts
                    for task in snapshot.tasks
                )
            ):

                raise ConfirmationConflict(
                    "The operation is not awaiting confirmation."
                )

            result = resume_confirmation(
                graph=self.graph,

                config=config,

                context=context,

                action_id=str(action_id),

                approved=approved
            )

            response = self.format_response(
                result,
                thread_id
            )

            if response.status == "completed":

                self.cleanup_thread(thread_id)

            return response


# Shared service instance for this backend process.

# graph_chat_service = GraphChatService()
