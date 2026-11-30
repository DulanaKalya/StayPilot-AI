from src.voice.confirmation import (
    ConfirmationDecision,
    parse_confirmation
)


def main():

    cases = [

        (
            "Confirm this action.",
            ConfirmationDecision.APPROVE
        ),

        (
            "I confirm this action.",
            ConfirmationDecision.APPROVE
        ),

        (
            "  CONFIRM THIS ACTION  ",
            ConfirmationDecision.APPROVE
        ),

        (
            "Reject this action.",
            ConfirmationDecision.REJECT
        ),

        (
            "I reject this action.",
            ConfirmationDecision.REJECT
        ),

        (
            "Yes",
            ConfirmationDecision.UNCLEAR
        ),

        (
            "Okay",
            ConfirmationDecision.UNCLEAR
        ),

        (
            "Don't confirm this action.",
            ConfirmationDecision.UNCLEAR
        ),

        (
            "Confirm this action but change the date.",
            ConfirmationDecision.UNCLEAR
        ),

        (
            "Confirm this action. No, wait.",
            ConfirmationDecision.UNCLEAR
        ),

        (
            "That's all.",
            ConfirmationDecision.UNCLEAR
        ),

        (
            "",
            ConfirmationDecision.UNCLEAR
        )
    ]

    for text, expected in cases:

        actual = parse_confirmation(text)

        assert actual == expected, (
            f"Failed: {text!r}. "
            f"Expected {expected}, got {actual}"
        )

        print(
            f"PASS: {text!r} -> {actual.value}"
        )

    print(
        f"\nAll {len(cases)} tests passed."
    )


if __name__ == "__main__":

    main()