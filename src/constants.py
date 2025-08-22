from pathlib import Path

PROJECT_ROOT: Path = Path(__file__).resolve().parents[1]

DATA_DIR: Path = PROJECT_ROOT / "data"
AUDIO_DIR: Path = DATA_DIR / "audios"
TRANSCRIPTS_DIR: Path = DATA_DIR / "transcripts"
CHUNKS_DIR: Path = DATA_DIR / "chunks"
PROCESSED_REGISTRY: Path = DATA_DIR / "processed.json"

AUDIO_EXTENSIONS: set[str] = {".mp3", ".wav", ".m4a"}

MAX_RETRIES: int = 3

# Open-AI whisper local
WHISPER_MODEL_NAME: str = "medium"  # "tiny", "base", "small", "medium", "large"

# Chunking (a nivel caracteres; simple y robusto para prototipo)
CHUNK_SIZE_CHARS: int = 1200  # ~ aprox 300-500 tokens
CHUNK_OVERLAP_CHARS: int = 200  # solape entre chunks para coherencia
