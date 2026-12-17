from pathlib import Path
from src.models import Chunk


def save_chunks(chunks: list[Chunk], path: str | Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8') as f:
        for chunk in chunks:
            f.write(chunk.model_dump_json() + '\n')


def load_chunks(path: str | Path) -> list[Chunk]:
    path = Path(path)
    with path.open('r', encoding='utf-8') as f:
        return [Chunk.model_validate_json(line) for line in f if line.strip()]
