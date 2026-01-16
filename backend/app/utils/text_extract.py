def normalize_text(t: str) -> str:
    return t.replace("\r\n", "\n").replace("\r", "\n").strip()

def safe_truncate(t: str, max_chars: int) -> str:
    t = t.strip()
    if len(t) <= max_chars:
        return t
    return t[: max_chars - 3] + "..."
