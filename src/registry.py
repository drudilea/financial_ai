from dataclasses import dataclass, asdict
from datetime import date
from pathlib import Path
from typing import Dict, List
import json


@dataclass
class ProcessedItem:
    id: str  # "0001"
    filename: str  # "audio_0001.mp3"
    date_processed: str  # "YYYY-MM-DD"
    status: str  # "completed" | "failed" | "pending"
    notes: str = ""  # opcional para errores/mensajes


class ProcessedRegistry:
    def __init__(self, registry_path: Path):
        self.registry_path = registry_path
        self._items: Dict[str, ProcessedItem] = {}  # key: filename
        self._load()

    def _load(self) -> None:
        if not self.registry_path.exists():
            self._items = {}
            return
        with self.registry_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        items = data.get("processed_files", [])
        self._items = {i["filename"]: ProcessedItem(**i) for i in items}

    def save(self) -> None:
        payload = {"processed_files": [asdict(i) for i in self._items.values()]}
        self.registry_path.parent.mkdir(parents=True, exist_ok=True)
        with self.registry_path.open("w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)

    def has(self, filename: str) -> bool:
        return filename in self._items

    def add_completed(self, file_id: str, filename: str, notes: str = "") -> None:
        self._items[filename] = ProcessedItem(
            id=file_id,
            filename=filename,
            date_processed=date.today().isoformat(),
            status="completed",
            notes=notes,
        )
        self.save()

    def add_failed(self, file_id: str, filename: str, notes: str) -> None:
        self._items[filename] = ProcessedItem(
            id=file_id,
            filename=filename,
            date_processed=date.today().isoformat(),
            status="failed",
            notes=notes,
        )
        self.save()

    def list_all(self) -> List[ProcessedItem]:
        return list(self._items.values())
