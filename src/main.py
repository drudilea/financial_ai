from .constants import PROCESSED_REGISTRY
from .registry import ProcessedRegistry
from .ingestion import find_pending_files, process_audio


def main() -> None:
    registry = ProcessedRegistry(PROCESSED_REGISTRY)

    pending = list(find_pending_files(registry))
    if not pending:
        print("No pending audio files. ✅")
        return

    for file_id, audio_path in pending:
        print(f"Processing {audio_path.name} (id={file_id}) ...")
        try:
            process_audio(file_id, audio_path)
            registry.add_completed(file_id, audio_path.name)
            print(f"{audio_path.name} -> completed")
        except Exception as e:
            registry.add_failed(file_id, audio_path.name, notes=str(e))
            print(f"{audio_path.name} -> failed: {e}")


if __name__ == "__main__":
    main()
