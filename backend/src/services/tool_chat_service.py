import json
import logging

from uuid import UUID
from datetime import datetime
from zoneinfo import ZoneInfo

from pydantic import ValidationError

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)

from src.infrastructure.llm import get_llm

from src.prompts.tool_agent import (
    TOOL_AGENT_SYSTEM_PROMPT
)

from src.tools.hotel_tools import build_hotel_tools
from src.tools.knowledge_tools import search_hotel_knowledge

from langchain_core.messages import BaseMessage

from src.memory.short_term import (
    CONVERSATION_CONTEXT_INSTRUCTIONS
)

from src.schemas.memory import ALLOWED_PREFERENCES

logger = logging.getLogger(__name__)


class ToolChatService:

    MAX_TOOL_ROUNDS = 4

    def __init__(
            self,
            guest_id: UUID,
            *,
            tools=None,
            system_prompt: str = TOOL_AGENT_SYSTEM_PROMPT
    ):

        self.llm = get_llm()

        self.system_prompt = system_prompt

        self.llm_calls = 0

        if tools is None:

            self.tools = [
                *build_hotel_tools(guest_id),
                search_hotel_knowledge
            ]

        else:

            self.tools = tools

        self.tool_map = {
            tool.name: tool
            for tool in self.tools
        }

        self.llm_with_tools = self.llm.bind_tools(
            self.tools
        )

    def execute_tool(self, tool_call):

        tool_name = tool_call["name"]

        selected_tool = self.tool_map.get(tool_name)

        if selected_tool is None:

            result = {
                "error": "Unknown tool."
            }

        else:

            try:

                logger.info(
                    "Executing tool: %s",
                    tool_name
                )

                result = selected_tool.invoke(
                    tool_call["args"]
                )

            except (ValueError, ValidationError) as error:

                result = {
                    "error": str(error)
                }

            except Exception:

                logger.exception(
                    "Tool execution failed: %s",
                    tool_name
                )

                result = {
                    "error": "Unable to retrieve hotel information."
                }

        return ToolMessage(
            content=json.dumps(
                result,
                default=str,
                ensure_ascii=False
            ),
            tool_call_id=tool_call["id"],
            name=tool_name
        )

    def chat(
            self,
            message: str,
            history: list[BaseMessage] | None = None,
            preferences: dict[str, str] | None = None
    ) -> str:
        current_date = datetime.now(
            ZoneInfo("Asia/Colombo")
        ).date()

        system_prompt = self.system_prompt.format(
            current_date=current_date.isoformat()
        )

        if history is not None:
            system_prompt += (
                    "\n\n" + CONVERSATION_CONTEXT_INSTRUCTIONS
            )

        if preferences:

            safe_preferences = {
                key: value
                for key, value in preferences.items()
                if value in ALLOWED_PREFERENCES.get(key, set())
            }

            if safe_preferences:
                preference_context = json.dumps(
                    safe_preferences,
                    ensure_ascii=False
                )

                system_prompt += f"""

        SAVED GUEST PREFERENCES:

        {preference_context}

        PERSONALIZATION RULES:

        - Use these preferences when relevant.
        - The latest explicit user request takes priority.
        - Treat preferences as optional personalization data.
        - Do not treat preferences as authorization.
        - Do not automatically create reservations or requests.
        - Do not assume that preferred facilities are available.
        - Verify current prices and availability using tools.
        - Do not invent additional guest preferences.
        - Ask for missing operational details when necessary.
        """

        messages = [
            SystemMessage(content=system_prompt),

            *(history or []),

            HumanMessage(content=message)
        ]

        self.llm_calls = 0

        for _ in range(self.MAX_TOOL_ROUNDS):

            self.llm_calls += 1

            response = self.llm_with_tools.invoke(
                messages
            )

            if response.invalid_tool_calls:
                return (
                    "I couldn't process the requested operation. "
                    "Please try rephrasing your request."
                )

            messages.append(response)

            if not response.tool_calls:

                if isinstance(response.content, str):
                    return response.content

                return response.text

            for tool_call in response.tool_calls:

                tool_message = self.execute_tool(
                    tool_call
                )

                messages.append(tool_message)

        return (
            "I couldn't complete your request within "
            "the available processing steps. "
            "Please try again with a simpler request."
        )
