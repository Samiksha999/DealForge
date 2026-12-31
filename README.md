# DealForge

### Multi-Document Financial Audit and Exception Detection

DealForge is a Python-based financial document auditing system designed to identify inconsistencies across financial records.

## Features
- Invoice-to-ledger reconciliation
- Contract-limit violation detection
- Conflicting contract record detection
- Missing evidence identification
- Multi-document auditing
- Benchmark evaluation
- Adversarial robustness testing

## Benchmark
50 synthetic tasks across five categories:
- Clean records
- Invoice discrepancies
- Contract violations
- Cross-document conflicts
- Missing or ambiguous evidence

## Evaluation
Run:
python -m src.benchmark_evaluate
python -m src.benchmark_validation
python -m src.adversarial_tests

## Technology
Python, CSV, JSON, Pandas, NumPy, Pytest.

## Scope
Current implementation uses deterministic, rule-based auditing. This is a research prototype, not a production financial auditing system.
