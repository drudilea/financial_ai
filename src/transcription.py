from pathlib import Path
from typing import Any, TypedDict, cast

import whisper  # librería sin type hints completos  # type: ignore

from .constants import TRANSCRIPTS_DIR, WHISPER_MODEL_NAME


class WhisperResult(TypedDict, total=False):
    """Estructura mínima que esperamos de whisper.transcribe."""

    text: str
    segments: list[dict[str, Any]]  # opcional: si luego usas timestamps, etc.


def transcribe_audio(audio_path: Path) -> str:
    """
    Transcribe audio a texto usando Whisper local.
    Devuelve el texto (limpio de espacios extremos).
    """
    if not audio_path.exists():
        raise FileNotFoundError(f"Audio not found: {audio_path}")

    # whisper no provee tipos; usamos Any para el modelo y cast para el resultado
    model: Any = whisper.load_model(WHISPER_MODEL_NAME)  # e.g., "base", "small"
    result = cast(WhisperResult, model.transcribe(str(audio_path)))

    text: str = result.get("text", "") or ""
    return text.strip()


def save_transcript(audio_path: Path, transcript_text: str) -> Path:
    """
    Guarda la transcripción en data/transcripts/<stem>.txt (p.ej., audio_0001.txt)
    y devuelve la ruta generada.
    """
    TRANSCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path: Path = TRANSCRIPTS_DIR / f"{audio_path.stem}.txt"
    out_path.write_text(transcript_text, encoding="utf-8")
    return out_path
