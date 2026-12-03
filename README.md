# Instamart Customer Intelligence & Support Copilot

## Overview

This repository contains an educational, end-to-end customer analytics and support copilot for a fictional Instamart-style quick-commerce business. The project uses synthetic data only. It does not require a hosted language model, API key, or external network service to run the demo.

The workflow covers data quality and SQLite, customer segmentation and lapse prediction, privacy-aware support-ticket triage, policy retrieval (RAG), and a bounded refund-agent simulation.

## Reproduce

### Requirements

- Python 3.11 or newer is recommended.
- Git and VS Code (or another Python editor).
- The project dependencies listed in `requirements.txt`.

### Windows PowerShell setup

Run these commands from the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python generate_data.py
python run_project.py
```

If PowerShell blocks virtual-environment activation, follow your organization's device policy or use Command Prompt activation instead:

```bat
.venv\Scripts\activate.bat
```

To run the notebook, open `notebooks/Customer_Intelligence_Support_Copilot.ipynb` and execute its cells from top to bottom after completing setup.

### Expected generated artifacts

After a successful run, the workflow should create or update artifacts such as:

- `outputs/customer_segments.csv`
- `outputs/lapse_model.joblib`
- `outputs/lapse_model_metrics.json`
- `outputs/retention_list.csv`
- `outputs/triage_results.csv` and `outputs/triage_summary.json`
- `outputs/policy_eval_results.csv`
- `outputs/agent_scenario_results.json`

Generated artifacts should be inspected and compared with the exact Required Repository Contents and numeric checkpoints in the supplied capstone brief before submission. Do not assume that these examples replace the rubric's required filenames.

### Reproducibility notes

- `generate_data.py` creates deterministic synthetic source data using a fixed random seed.
- `run_project.py` runs the four capstone parts in order and saves evaluation outputs.
- Generated files are written under `data/clean/`, `outputs/`, and `state/` as applicable.
- A GitHub Actions smoke test is configured in `.github/workflows/project-smoke-test.yml`; check the Actions tab after a push to see whether the run passes.
- Review the console output and generated artifacts after each run. Do not treat a successful process exit alone as proof that every assignment checkpoint has passed.
- Do not commit secrets, real customer information, or a local virtual environment.

## Part A

**Data foundation and SQL**

The pipeline audits raw customer, product, and order CSV files; standardizes fields; handles invalid values and duplicate order IDs; writes cleaned CSV files; and loads tables into SQLite. Validation assertions check key data-quality rules.

SQL learning examples are in `sql/queries.sql`. They demonstrate filtering with aggregation, joins, subqueries, CTEs, window functions, and running totals. Execute and inspect each query against the generated SQLite database when validating the project.

## Part B

**Customer segments and lapse prediction**

The customer-model module calculates recency, frequency, and monetary (RFM) features from completed orders, evaluates K-means cluster counts, creates customer segment outputs, and fits a lapse classifier using historical features before the label window.

The Premium retention list is illustrative rather than a leakage-free evaluation because its segment label is based on the broader RFM window. Review the generated metrics and compare them with the capstone brief before reporting results.

## Part C

**Support-ticket triage and privacy**

The triage module skips empty or overly long tickets, redacts detected email addresses, phone numbers, and order IDs before classification, retries simulated transient errors, validates model output, and routes cases to support, premium, security, or human-review queues.

The included `mock_llm.py` is a deterministic offline simulation. It is not a real language model and its classification results should not be presented as production model performance.

## Part D

**Policy RAG and refund agent**

The policy retrieval component chunks local policy text, uses TF-IDF similarity to retrieve relevant passages, and evaluates answers against a local evaluation set. The refund agent uses SQLite-backed order lookup and a bounded tool loop to demonstrate policy lookup, refund calculation, escalation, and a local JSONL audit ledger.

This is a teaching simulation only. It does not issue real payments or connect to a payment provider.

## Limitations and Next Steps

- Run the complete workflow locally and compare every generated metric and required artifact with the supplied capstone rubric before submission.
- Confirm that all required output files are committed to the `main` branch. Generated outputs may vary if source code or dependencies change.
- The offline mock model uses rules and keyword matching; it is not evidence of real-world LLM quality.
- The refund ledger is a local audit file, not a secure or transactional payment system.
- Production use would require access controls, secret management, stronger PII handling, schema contracts, monitoring, data lineage, model-drift checks, and human approval for financial actions.
