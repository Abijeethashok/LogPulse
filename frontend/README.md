# Frontend (Module 1D, Suhas)

Dashboard for log/error trends, anomaly markers and top affected services.

Reads three files (start with the mocks in `tests/fixtures/`, then switch to `data/processed/`):

| File | Shape | JSON Schema |
|---|---|---|
| `summary.json` | one `DatasetSummary` object | `schemas/dataset_summary.schema.json` |
| `anomalies.json` | array of `EarlyAnomaly` | `schemas/anomalies.schema.json` |
| `metrics.json` | array of `MetricPoint` | `schemas/metrics.schema.json` |

Branch: `feat/day1-dashboard`. The framework is your choice; put the app in this folder.
