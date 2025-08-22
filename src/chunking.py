from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable, List

from .constants import (
    CHUNKS_DIR,
    CHUNK_SIZE_CHARS,
    CHUNK_OVERLAP_CHARS,
    TRANSCRIPTS_DIR,
)


@dataclass(frozen=True)
class Chunk:
    id: str  # p.ej. "0001_01"
    source_id: str  # p.ej. "0001"
    order: int  # 1..N
    text: str


def _split_text_by_chars(text: str, size: int, overlap: int) -> List[str]:
    """
    Particiona 'text' en ventanas de 'size' con 'overlap' de solape.
    Respeta espacios cuando sea posible para no cortar palabras.
    """
    chunks: List[str] = []
    n: int = len(text)
    if n == 0:
        return chunks

    start: int = 0
    while start < n:
        end: int = min(start + size, n)
        # intenta retroceder hasta un espacio para no cortar palabra (si no es el último chunk)
        if end < n:
            last_space: int = text.rfind(" ", start + int(size * 0.8), end)
            if last_space != -1 and last_space > start:
                end = last_space

        chunk: str = text[start:end].strip()
        if chunk:
            chunks.append(chunk)

        if end >= n:
            break

        # mover ventana con solape
        start = max(0, end - overlap)

    return chunks


def chunk_transcript(file_id: str) -> list[Chunk]:
    """
    Carga el transcript desde data/transcripts/audio_<id>.txt, lo divide en chunks
    y devuelve la lista tipada.
    """
    transcript_path: Path = TRANSCRIPTS_DIR / f"audio_{file_id}.txt"
    if not transcript_path.exists():
        raise FileNotFoundError(f"Transcript not found: {transcript_path}")

    raw: str = transcript_path.read_text(encoding="utf-8")
    parts: List[str] = _split_text_by_chars(raw, CHUNK_SIZE_CHARS, CHUNK_OVERLAP_CHARS)

    chunks: list[Chunk] = []
    for idx, part in enumerate(parts, start=1):
        chunk_id: str = f"{file_id}_{idx:02d}"
        chunks.append(Chunk(id=chunk_id, source_id=file_id, order=idx, text=part))
    return chunks


def save_chunks(file_id: str, chunks: Iterable[Chunk]) -> Path:
    """
    Guarda los chunks como JSONL en data/chunks/audio_<id>.jsonl
    (una línea por chunk).
    """
    CHUNKS_DIR.mkdir(parents=True, exist_ok=True)
    out_path: Path = CHUNKS_DIR / f"audio_{file_id}.jsonl"

    # escribimos de forma atómica
    tmp_path: Path = out_path.with_suffix(".jsonl.tmp")
    with tmp_path.open("w", encoding="utf-8") as f:
        for ch in chunks:
            # JSONL por línea
            import json

            f.write(json.dumps(asdict(ch), ensure_ascii=False) + "\n")
    tmp_path.replace(out_path)
    return out_path
