import re


def format_for_speech(text: str) -> str:

    # Remove Markdown heading markers.
    text = re.sub(
        r"(?m)^\s*#{1,6}\s+",
        "",
        text
    )

    # Remove common emphasis markers.
    text = text.replace("**", "")
    text = text.replace("__", "")
    text = text.replace("`", "")

    # Remove bullet markers.
    text = re.sub(
        r"(?m)^\s*[-*]\s+",
        "",
        text
    )

    # Normalize whitespace.
    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()