import re

from enum import Enum


class ConfirmationDecision(str, Enum):

    APPROVE = "approve"
    REJECT = "reject"
    UNCLEAR = "unclear"


APPROVAL_PHRASES = {
    "confirm this action",
    "i confirm this action"
}


REJECTION_PHRASES = {
    "reject this action",
    "i reject this action"
}


def parse_confirmation(
    text: str
) -> ConfirmationDecision:

    normalized = text.casefold().strip()

    normalized = re.sub(
        r"\s+",
        " ",
        normalized
    )

    normalized = normalized.rstrip(".!?").strip()

    if normalized in APPROVAL_PHRASES:

        return ConfirmationDecision.APPROVE

    if normalized in REJECTION_PHRASES:

        return ConfirmationDecision.REJECT

    return ConfirmationDecision.UNCLEAR
