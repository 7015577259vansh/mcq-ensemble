def extract_option(text: str) -> str:
    if not text:
        return "ERROR"

    text = text.strip().upper()
    for ch in ["A", "B", "C", "D"]:
        if ch in text:
            return ch
    return "ERROR"
