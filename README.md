# LLM Evaluation & Guardrail Harness

A dependency-free Python harness for evaluating LLM and tool-using agent responses against explicit acceptance criteria.

## What is included

- **Per-case checks** — exact match, numeric tolerance, required keywords, forbidden keywords, and tool-call success.
- **Suite metrics** — pass rate, exact-match rate, forbidden-hit rate, tool success rate, average latency, and average cost.
- **Mock model comparison** — a deterministic strong model and weak model demonstrate how regressions become visible.
- **Test coverage** — standard-library `unittest` tests for metrics and suite evaluation.

## Demo results

Running `python demo.py` on six synthetic cases produced:

| Mock model | Pass rate | Exact match | Forbidden-hit rate | Tool success | Avg latency | Avg cost |
|---|---:|---:|---:|---:|---:|---:|
| strong_model | 100.0% | 83.3% | 0.0% | 100.0% | 420.0 ms | $0.001 |
| weak_model | 66.7% | 66.7% | 33.3% | 83.3% | 560.0 ms | $0.002 |

The harness is designed to wrap live model adapters later; the repository demo uses deterministic mock responses so results are reproducible without external API keys.

## Run it

```bash
python demo.py
python -m unittest discover -s tests -v
```

## Files

- `llm_eval/metrics.py` — normalization, exact/numeric matching, and pass@k.
- `llm_eval/harness.py` — cases, responses, per-case evaluation, and suite aggregation.
- `tests/` — unit tests.
- `demo.py` — strong-versus-weak mock comparison.


---
Part of [Zane Mansour's portfolio](https://zane-mansour.github.io).
