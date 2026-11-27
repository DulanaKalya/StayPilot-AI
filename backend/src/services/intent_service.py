from datetime import datetime
from zoneinfo import ZoneInfo

from langchain_core.prompts import ChatPromptTemplate

from src.infrastructure.llm import get_llm
from src.schemas.intent import GuestIntent
from src.prompts.intent import INTENT_SYSTEM_PROMPT


class IntentService:

    def __init__(self):

        self.llm = get_llm()

        self.structured_llm = (
            self.llm.with_structured_output(
                GuestIntent,
                method="json_schema"
            )
        )

        self.prompt = ChatPromptTemplate.from_messages([
            ("system", INTENT_SYSTEM_PROMPT),
            ("human", "{message}")
        ])

        self.chain = self.prompt | self.structured_llm

    @staticmethod
    def build_input(message: str):

        current_date = datetime.now(
            ZoneInfo("Asia/Colombo")
        ).date()

        return {
            "message": message,
            "current_date": current_date.isoformat()
        }

    def classify(self, message: str) -> GuestIntent:

        return self.chain.invoke(
            self.build_input(message)
        )

    async def aclassify(
        self,
        message: str
    ) -> GuestIntent:

        return await self.chain.ainvoke(
            self.build_input(message)
        )
