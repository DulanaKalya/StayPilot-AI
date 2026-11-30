import asyncio
import logging

from livekit.agents import Agent

from livekit.agents.llm import (
    ChatContext,
    ChatMessage,
    StopResponse
)

from src.voice.backend_client import (
    VoiceBackendClient
)

from src.voice.session_state import (
    VoiceSessionState
)

from src.voice.speech_formatter import (
    format_for_speech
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

        self.backend = VoiceBackendClient()

        self.state = VoiceSessionState()

        self._request_task: (
            asyncio.Task[str] | None
        ) = None

    async def on_enter(self):

        self.session.say(
            "Welcome to Azure Bay Resort. "
            "I am your StayPilot AI assistant. "
            "How may I assist you today?"
        )

    async def _process_message(
        self,
        user_text: str
    ) -> str:

        try:

            result = await self.backend.chat(

                message=user_text,

                thread_id=self.state.thread_id
            )

            self.state.update(result)

            logger.info(
                "Backend response: thread=%s, "
                "status=%s, llm_calls=%s",

                result.thread_id,

                result.status,

                result.llm_calls
            )

            if self.state.pending_confirmation:

                return (
                    self.state.pending_confirmation.summary
                    + ". Voice confirmation is not yet "
                    "enabled in this version."
                )

            return format_for_speech(
                result.response
            )

        except Exception:

            logger.exception(
                "Voice backend request failed."
            )

            # The server may have processed the request
            # even if the client did not receive a reply.
            self.state.blocked = True

            return (
                "I could not verify the result "
                "of your request. Please check "
                "with reception before trying again."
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

        if self.state.blocked:

            self.session.say(
                "The previous request could not "
                "be verified. Please end this session "
                "and check its status before continuing."
            )

            raise StopResponse()

        if self.state.pending_confirmation:

            self.session.say(
                "There is a pending operation. "
                "Voice confirmation is not yet enabled. "
                "Please resolve the proposal through "
                "the backend interface."
            )

            raise StopResponse()

        if (
            self._request_task is not None
            and not self._request_task.done()
        ):

            self.session.say(
                "I am still processing "
                "your previous request."
            )

            raise StopResponse()

        self._request_task = asyncio.create_task(
            self._process_message(user_text)
        )

        response = await asyncio.shield(
            self._request_task
        )

        self.session.say(
            response,
            allow_interruptions=(
                self.state.pending_confirmation is None
            )
        )

        raise StopResponse()
