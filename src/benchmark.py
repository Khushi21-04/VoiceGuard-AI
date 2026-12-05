
import time

from src.models import ConversationRequest
from src.auditor import audit_batch
from src.metrics import calculate_throughput


TOTAL_CALLS = 100_000
BATCH_SIZE = 10_000

safe_calls = 0
flagged_calls = 0

start_time = time.perf_counter()

for batch_number in range(TOTAL_CALLS // BATCH_SIZE):

    conversations = []

    for i in range(BATCH_SIZE):
        call_number = batch_number * BATCH_SIZE + i

        if call_number % 4 == 0:
            transcript = "Hello, how can I help you today?"
        elif call_number % 4 == 1:
            transcript = "We offer guaranteed returns."
        elif call_number % 4 == 2:
            transcript = "This transaction happened without your consent."
        else:
            transcript = "I want to speak to a human representative."

        conversations.append(
            ConversationRequest(
                call_id=f"CALL{call_number:06d}",
                agent_id="AGENT001",
                transcript=transcript,
            )
        )

    results = audit_batch(conversations)

    safe_calls += sum(
        result.status == "safe" for result in results
    )

    flagged_calls += sum(
        result.status == "flagged" for result in results
    )

    print(f"Completed batch {batch_number + 1}/10")

end_time = time.perf_counter()

elapsed = end_time - start_time
throughput = calculate_throughput(TOTAL_CALLS, elapsed)

print("\n========== PERFORMANCE REPORT ==========")
print(f"Total conversations: {TOTAL_CALLS}")
print(f"Safe conversations: {safe_calls}")
print(f"Flagged conversations: {flagged_calls}")
print(f"Total execution time: {elapsed:.4f} seconds")
print(f"Throughput: {throughput:.2f} calls/second")
print("========================================")
