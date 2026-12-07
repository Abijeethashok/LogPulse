"""Day 2 agents. Planned pipeline:

    Parser (1B) -> Log Analysis (1A) -> Correlation -> Prediction -> Advisor (LLM, natural-language Q&A)

Each Day 2 agent gets its own module here (correlation.py, prediction.py, advisor.py).
Their input/output schemas get added to logpulse/schemas.py in a Day 2 schema PR.
"""
