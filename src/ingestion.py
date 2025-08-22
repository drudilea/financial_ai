from pathlib import Path
from typing import Iterable, Tuple
import re

from .constants import AUDIO_DIR, AUDIO_EXTENSIONS
from .registry import ProcessedRegistry
from .transcription import transcribe_audio, save_transcript
from .text_processing import clean_transcript
from .chunking import chunk_transcript, save_chunks

ID_PATTERN = re.compile(r"audio_(\d{4})\.[^.]+$", re.IGNORECASE)


def iter_audio_files() -> Iterable[Path]:
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    for p in sorted(AUDIO_DIR.iterdir()):
        if p.is_file() and p.suffix.lower() in AUDIO_EXTENSIONS:
            yield p


def extract_id(filename: str) -> str:
    m = ID_PATTERN.search(filename)
    if not m:
        raise ValueError(
            f"Invalid filename format (expected audio_0001.xxx): {filename}"
        )
    return m.group(1)


def find_pending_files(registry: ProcessedRegistry) -> Iterable[Tuple[str, Path]]:
    for path in iter_audio_files():
        if not registry.has(path.name):
            yield extract_id(path.name), path


def process_audio(file_id: str, audio_path: Path) -> None:
    """
    Step 1: transcribe -> clean -> save transcript
    Step 2: chunking -> save JSONL chunks
    """
    if not audio_path.exists():
        raise FileNotFoundError(f"Audio not found: {audio_path}")

    raw_text: str = transcribe_audio(audio_path)
    cleaned_text: str = clean_transcript(raw_text)
    _ = save_transcript(audio_path, cleaned_text)

    chunks = chunk_transcript(file_id)
    _ = save_chunks(file_id, chunks)
