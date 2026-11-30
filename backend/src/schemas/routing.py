from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from src.orchestration.state import AgentName


class RoutingPlan(BaseModel):

    model_config = ConfigDict(extra="forbid")

    route_type: Literal[
        "hotel_request",
        "greeting",
        "unsupported",
        "preference_update",
        "preference_query"
    ]

    agents: list[AgentName] = Field(
        description=(
            "Ordered list of specialized agents required "
            "to handle the guest's request."
        )
    )

    @model_validator(mode="after")
    def validate_plan(self):

        if self.route_type == "hotel_request":

            if not self.agents:
                raise ValueError(
                    "Hotel requests require at least one agent."
                )

        elif self.agents:

            raise ValueError(
                "Direct responses must not contain agents."
            )

        return self