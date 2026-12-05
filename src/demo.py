
import json
from pathlib import Path

from src.models import ConversationRequest
from src.auditor import audit_batch
from src.metrics import measure_execution, calculate_throughput


def main():
    data_file = Path(__file__).resolve().parent.parent / "data" / "sample_calls.json"

    with data_file.open("r", encoding="utf-8") as file:
        raw_calls = json.load(file)

    conversations = [
        ConversationRequest(**item) for item in raw_calls
    ]

    results, elapsed = measure_execution(
        audit_batch, conversations
    )

    safe_calls = sum(
        result.status == "safe" for result in results
    )
    flagged_calls = len(results) - safe_calls

    throughput = calculate_throughput(
        len(results), elapsed
    )

    print("\n========== VOICEGUARD AI AUDIT REPORT ==========")
    print(f"Total calls: {len(results)}")
    print(f"Safe calls: {safe_calls}")
    print(f"Flagged calls: {flagged_calls}")
    print(f"Execution time: {elapsed:.6f} seconds")
    print(f"Throughput: {throughput:.2f} calls/second")

    print("\n--------------- INDIVIDUAL RESULTS ---------------")

    for result in results:
        print(f"\nCall ID: {result.call_id}")
        print(f"Status: {result.status}")
        print(f"Risk score: {result.risk_score}")
        print(f"Human review required: {result.requires_human_review}")

        for violation in result.violations:
            print(
                f"  - {violation.rule_id}: "
                f"{violation.description} "
                f"[Evidence: {violation.evidence}]"
            )

    print("\n==================================================")


if __name__ == "__main__":
    main()
