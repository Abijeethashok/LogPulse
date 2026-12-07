"""Module 1A (Joshith): windowed baselines and early-warning signal engine (the Log Analysis Agent).

In:  ParsedLog records (tests/fixtures/sample_parsed_logs.jsonl first, then data/processed/parsed_logs.jsonl)
Out: data/processed/anomalies.json  (list of EarlyAnomaly)
     data/processed/metrics.json    (list of MetricPoint, for the dashboard trend charts)

Baselines are learned on dataset_split == "normal" and applied to "abnormal".

Branch: feat/early-warning-engine
"""
