def clean_transcript(text: str) -> str:
    """
    Minimal cleaning: collapse spaces and trim.
    Extend later (um, ah, timestamps, etc.).
    """
    cleaned: str = " ".join(text.split())
    return cleaned
