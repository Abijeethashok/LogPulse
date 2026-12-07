"""Write JSON Schema files for the shared models to schemas/ (for the frontend and other tools).

    python scripts/export_schemas.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from pydantic import TypeAdapter

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from logpulse.schemas import DatasetSummary, EarlyAnomaly, MetricPoint, ParsedLog  # noqa: E402

OUT = ROOT / "schemas"

TARGETS = {
    "parsed_log.schema.json": ParsedLog.model_json_schema(),
    "dataset_summary.schema.json": DatasetSummary.model_json_schema(),
    "anomalies.schema.json": TypeAdapter(list[EarlyAnomaly]).json_schema(),
    "metrics.schema.json": TypeAdapter(list[MetricPoint]).json_schema(),
}


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for name, schema in TARGETS.items():
        (OUT / name).write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
        print(f"wrote schemas/{name}")


if __name__ == "__main__":
    main()
