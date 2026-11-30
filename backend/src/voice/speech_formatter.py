import re


def format_for_speech(text: str) -> str:

    # Remove internal document citations.
    text = re.sub(
        r"\(\s*Source(?:s)?\s*:[^)]*\)",
        "",
        text,
        flags=re.IGNORECASE
    )

    # Remove Markdown headings.
    text = re.sub(
        r"(?m)^\s*#{1,6}\s+",
        "",
        text
    )

    # Remove Markdown emphasis.
    text = text.replace("**", "")
    text = text.replace("__", "")
    text = text.replace("`", "")

    # Replace bullet markers with natural pauses.
    text = re.sub(
        r"(?m)^\s*[-*]\s+",
        ". ",
        text
    )

    # Improve currency pronunciation.
    text = re.sub(
        r"USD\s*([\d,.]+)",
        r"\1 US dollars",
        text
    )

    # Remove technical date-format instructions.
    text = text.replace("(YYYY-MM-DD)", "")

    # Normalize whitespace.
    text = re.sub(r"\s+", " ", text)

    return text.strip()