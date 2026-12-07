"""Read/write helpers so every module handles the shared files the same way."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable, Iterator, TypeVar

from pydantic import BaseModel, TypeAdapter

M = TypeVar("M", bound=BaseModel)


def read_jsonl(path: str | Path, model: type[M]) -> Iterator[M]:
    """Yield one validated model per non-blank line (e.g. parsed_logs.jsonl)."""
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                yield model.model_validate_json(line)


def write_jsonl(path: str | Path, records: Iterable[BaseModel]) -> int:
    """Write models one per line. Returns the number written."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for r in records:
            f.write(r.model_dump_json(exclude_none=True))
            f.write("\n")
            n += 1
    return n


def read_json(path: str | Path, model: type[M]) -> M:
    """Read a single object (e.g. summary.json)."""
    return model.model_validate_json(Path(path).read_text(encoding="utf-8"))


def read_json_list(path: str | Path, model: type[M]) -> list[M]:
    """Read a JSON array (e.g. anomalies.json, metrics.json)."""
    return TypeAdapter(list[model]).validate_json(Path(path).read_text(encoding="utf-8"))


def write_json(path: str | Path, data: BaseModel | list[BaseModel]) -> None:
    """Write one model or a list of models as pretty JSON."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, list):
        payload = [d.model_dump(mode="json", exclude_none=True) for d in data]
    else:
        payload = data.model_dump(mode="json", exclude_none=True)
    Path(path).write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
