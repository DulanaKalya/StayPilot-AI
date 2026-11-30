import logging

from livekit.agents import Agent
from livekit.agents.llm import (
    ChatContext,
    ChatMessage,
    StopResponse
)


logger = logging.getLogger(__name__)


class StayPilotVoiceAgent(Agent):

    def __init__(self):

        super().__init__(
            instructions=(
                "You are StayPilot AI, "
                "a hotel voice concierge."
            )
        )

    async def on_enter(self):

        self.session.say(
            "Welcome to Azure Bay Resort. "
            "I am your StayPilot AI assistant. "
            "Please say something to test "
            "our real-time voice connection."
        )

    async def on_user_turn_completed(
        self,
        turn_ctx: ChatContext,
        new_message: ChatMessage
    ):

        user_text = (
            new_message.text_content or ""
        ).strip()

        if not user_text:
            raise StopResponse()

        logger.info(
            "Completed user turn: %s",
            user_text
        )

        # Temporary reasoning logic.
        # We will replace this with LangGraph
        # backend integration in Step 5.7.

        response = (
            f"I heard you say: {user_text}"
        )

        self.session.say(response)

        raise StopResponse()
