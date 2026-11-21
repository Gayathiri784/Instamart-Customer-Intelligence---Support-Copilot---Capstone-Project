
"""Run all five project stages in sequence."""

from src.data_pipeline import audit, clean_data, validate
from src.customer_models import rfm_and_segments, build_lapse_model
from src.triage import run_pipeline, FEW
from src.policy_rag import PolicyRAG, evaluate
from src.refund_agent import run_agent

def main():
    print("\n=== PART A: DATA FOUNDATION ===")
    audit()
    clean_data()
    validate()

    print("\n=== PART B: CUSTOMER SEGMENTATION ===")
    rfm, diagnostics, profile, pca = rfm_and_segments()
    print(diagnostics.to_string(index=False))
    print(profile.to_string(index=False))
    print("PCA explained variance:", pca)
    print("Lapse model:", build_lapse_model())

    print("\n=== PART C: TICKET TRIAGE ===")
    triage, summary = run_pipeline(prompt=FEW, token_budget=100000)
    print(summary)
    print(triage.head().to_string(index=False))

    print("\n=== PART D: POLICY RAG ===")
    rag = PolicyRAG()
    print("Chunks:", len(rag.chunks))
    print(evaluate(rag).to_string(index=False))

    print("\n=== PART E: REFUND AGENT ===")
    result = run_agent(
        "Check refund eligibility for order ORD-100048"
    )
    print("Status:", result["status"])
    print("Result:", result["final_answer"])
    print("Steps:", result["steps"])

    print("\nAll five project parts finished.")

if __name__ == "__main__":
    main()
