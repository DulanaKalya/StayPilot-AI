import asyncio
import logging

from uuid import UUID

from livekit.agents import Agent

from livekit.agents.llm import (
    ChatContext,
    ChatMessage,
    StopResponse
)

from src.voice.backend_client import (
    VoiceBackendClient
)

from src.voice.confirmation import (
    ConfirmationDecision,
    parse_confirmation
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

        self._proposal_handle = None

        self._proposal_text: str | None = None

        self._proposal_action_id: UUID | None = None

        self._eligible_action_id: UUID | None = None

    async def on_enter(self):

        self.session.on(
            "user_state_changed",
            self._on_user_state_changed
        )

        self.session.say(
            "Welcome to Azure Bay Resort. "
            "I am your StayPilot AI assistant. "
            "How may I assist you today?"
        )

    async def on_exit(self):

        self.session.off(
            "user_state_changed",
            self._on_user_state_changed
        )

    @staticmethod
    def _normalize_text(text: str) -> str:

        return " ".join(text.split()).strip()

    def _proposal_played(self) -> bool:

        handle = self._proposal_handle

        if handle is None:

            return False

        if not handle.done():

            return False

        if handle.interrupted:

            return False

        if handle.exception() is not None:

            return False

        # Check the assistant message committed
        # to the speech handle's chat history.

        spoken_text = " ".join(
            item.text_content or ""
            for item in handle.chat_items
            if isinstance(item, ChatMessage)
            and item.role == "assistant"
        )

        return (
            self._normalize_text(spoken_text)
            == self._normalize_text(
                self._proposal_text or ""
            )
        )

    def _on_user_state_changed(self, event):

        if event.new_state != "speaking":

            return

        self._eligible_action_id = None

        pending = self.state.pending_confirmation

        if (
            pending is not None
            and not self.state.blocked
            and pending.action_id
                == self._proposal_action_id
            and self._proposal_played()
        ):

            self._eligible_action_id = (
                pending.action_id
            )

    def _clear_proposal_gate(self):

        self._proposal_handle = None

        self._proposal_text = None

        self._proposal_action_id = None

        self._eligible_action_id = None

    def _speak_proposal(self):

        pending = self.state.pending_confirmation

        if pending is None:

            return

        self._clear_proposal_gate()

        summary = format_for_speech(
            pending.summary
        )

        text = (
            f"Here is your proposed action. {summary}. "
            "This action has not been completed. "
            "To approve, say confirm this action. "
            "To reject, say reject this action. "
            "Please respond after I finish speaking."
        )

        self._proposal_action_id = (
            pending.action_id
        )

        self._proposal_text = text

        self._proposal_handle = self.session.say(
            text,
            allow_interruptions=False,
            add_to_chat_ctx=True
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

            if (
                self.state.thread_id is not None
                and result.thread_id
                    != self.state.thread_id
            ):
                raise RuntimeError(
                    "Unexpected backend thread ID."
                )

            if (
                result.status == "awaiting_confirmation"
                and result.confirmation is None
            ):
                raise RuntimeError(
                    "Missing confirmation details."
                )

            self.state.update(result)

            logger.info(
                "Backend response: thread=%s, "
                "status=%s, llm_calls=%s",
                result.thread_id,
                result.status,
                result.llm_calls
            )

            return format_for_speech(
                result.response
            )

        except Exception:

            logger.exception(
                "Voice backend request failed."
            )

            self.state.blocked = True

            return (
                "I could not verify the result "
                "of your request. Please check "
                "with reception before trying again."
            )

    async def _process_confirmation(
        self,
        thread_id: UUID,
        action_id: UUID,
        approved: bool
    ) -> str:

        try:

            result = await self.backend.confirm(
                thread_id=thread_id,
                action_id=action_id,
                approved=approved
            )

            if result.thread_id != thread_id:

                raise RuntimeError(
                    "Unexpected confirmation thread."
                )

            if (
                result.status != "completed"
                or result.confirmation is not None
            ):
                raise RuntimeError(
                    "Unexpected confirmation result."
                )

            self.state.update(result)

            logger.info(
                "Confirmation processed: "
                "thread=%s, action=%s, approved=%s",
                thread_id,
                action_id,
                approved
            )

            # Speak the actual executor result.
            # Completed graph does not necessarily
            # mean successful business operation.

            return format_for_speech(
                result.response
            )

        except Exception:

            logger.exception(
                "Voice confirmation request failed."
            )

            self.state.blocked = True

            return (
                "I could not verify whether "
                "the action was completed. "
                "Please check its status with reception. "
                "I will not automatically repeat it."
            )

    async def on_user_turn_completed(
        self,
        turn_ctx: ChatContext,
        new_message: ChatMessage
    ):

        user_text = (
            new_message.text_content or ""
        ).strip()

        # Eligibility is valid for one turn only.

        eligible_action_id = (
            self._eligible_action_id
        )

        self._eligible_action_id = None

        if not user_text:

            raise StopResponse()

        if self.state.blocked:

            self.session.say(
                "The previous operation could not "
                "be verified. Please check its status "
                "before continuing."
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

        pending = self.state.pending_confirmation

        if pending is not None:

            if (
                eligible_action_id != pending.action_id
                or not self._proposal_played()
            ):

                self._speak_proposal()

                raise StopResponse()

            decision = parse_confirmation(
                user_text
            )

            if decision == ConfirmationDecision.UNCLEAR:

                self._speak_proposal()

                raise StopResponse()

            if self.state.thread_id is None:

                self.state.blocked = True

                self.session.say(
                    "I could not identify the "
                    "pending conversation."
                )

                raise StopResponse()

            approved = (
                decision
                == ConfirmationDecision.APPROVE
            )

            thread_id = self.state.thread_id

            action_id = pending.action_id

            # Consume the current proposal gate
            # before sending the confirmation.

            self._clear_proposal_gate()

            task = asyncio.create_task(
                self._process_confirmation(
                    thread_id=thread_id,
                    action_id=action_id,
                    approved=approved
                )
            )

        else:

            decision = parse_confirmation(
                user_text
            )

            if decision != ConfirmationDecision.UNCLEAR:

                self.session.say(
                    "There is no pending action "
                    "to confirm or reject."
                )

                raise StopResponse()

            task = asyncio.create_task(
                self._process_message(user_text)
            )

        self._request_task = task

        response = await asyncio.shield(task)

        if self._request_task is not task:

            raise StopResponse()

        if self.state.blocked:

            self.session.say(response)

        elif self.state.pending_confirmation:

            self._speak_proposal()

        else:

            self._clear_proposal_gate()

            self.session.say(response)

        raise StopResponse()
