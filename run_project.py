"""Run all four capstone parts and save reproducible evaluation outputs."""

import json
from pathlib import Path

import pandas as pd

from src.data_pipeline import audit, clean_data, validate
from src.customer_models import rfm_and_segments, build_lapse_model
from src.triage import run_pipeline, FEW
from src.policy_rag import PolicyRAG, evaluate
from src.refund_agent import run_agent

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"


def main():
    OUT.mkdir(parents=True, exist_ok=True)

    print("\n=== PART A: DATA FOUNDATION ===")
    audit()
    clean_data()
    validate()

    print("\n=== PART B: CUSTOMER SEGMENTS AND LAPSE PREDICTION ===")
    rfm, diagnostics, profile, pca = rfm_and_segments()
    print("\nK-means diagnostics:")
    print(diagnostics.to_string(index=False))
    print("\nSegment profile:")
    print(profile.to_string(index=False))
    print("PCA explained variance:", pca)

    lapse_result = build_lapse_model()
    # Save scalar metrics and confusion matrices; omit the DataFrame and fitted search object.
    lapse_metrics = {
        key: value
        for key, value in lapse_result.items()
        if key != "retention_list"
    }
    (OUT / "lapse_model_metrics.json").write_text(
        json.dumps(lapse_metrics, indent=2, default=str) + "\n",
        encoding="utf-8",
    )
    print("Lapse model metrics saved to outputs/lapse_model_metrics.json")
    print("Lapse model summary:", json.dumps(lapse_metrics, default=str))

    print("\n=== PART C: SUPPORT-TICKET TRIAGE ===")
    triage, triage_summary = run_pipeline(prompt=FEW, token_budget=100000)
    (OUT / "triage_summary.json").write_text(
        json.dumps(triage_summary, indent=2, default=str) + "\n",
        encoding="utf-8",
    )
    print("Triage summary:", triage_summary)
    print(triage.head().to_string(index=False))

    print("\n=== PART D: POLICY RAG AND REFUND AGENT ===")
    rag = PolicyRAG()
    policy_results = evaluate(rag)
    policy_results.to_csv(OUT / "policy_eval_results.csv", index=False)
    print("Policy evaluation saved to outputs/policy_eval_results.csv")
    print("Policy chunks:", len(rag.chunks))
    print(policy_results.to_string(index=False))

    agent_result = run_agent("Check refund eligibility for order ORD-100048")
    agent_summary = {
        "scenario": "Check refund eligibility for order ORD-100048",
        "status": agent_result.get("status"),
        "final_answer": agent_result.get("final_answer"),
        "steps": agent_result.get("steps", []),
        "llm_calls": agent_result.get("llm_calls"),
        "tokens_used": agent_result.get("tokens_used"),
    }
    (OUT / "agent_scenario_results.json").write_text(
        json.dumps(agent_summary, indent=2, default=str) + "\n",
        encoding="utf-8",
    )
    print("Agent scenario saved to outputs/agent_scenario_results.json")
    print("Agent status:", agent_summary["status"])
    print("Agent result:", agent_summary["final_answer"])

    print("\nAll four capstone parts finished. Review outputs/ and compare every checkpoint with the supplied rubric.")


if __name__ == "__main__":
    main()
