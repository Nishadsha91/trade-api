def format_markdown(text):
    if not text:
        text = ""
    required = [
        "# Sector Analysis",
        "## Market Trends",
        "## Trade Opportunities",
        "## Risks",
        "## Summary"
    ]

    for section in required:
        if section not in text:
            text += f"\n\n{section}\n"

    return text.strip() + "\n"