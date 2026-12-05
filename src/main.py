
from fastapi import FastAPI, HTTPException
from src.models import (
    ConversationRequest,
    AuditResult,
    BatchAuditRequest,
    BatchAuditResponse,
)
from src.auditor import audit_conversation, audit_batch
from src.metrics import measure_execution, calculate_throughput


app = FastAPI(
    title="VoiceGuard AI",
    description="AI Voice Agent Safety and Invariant Verification Framework",
    version="1.0.0",
)


@app.get("/")
def home():
    return {
        "message": "VoiceGuard AI is running",
        "status": "active",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }


@app.post("/audit", response_model=AuditResult)
def audit_single_call(conversation: ConversationRequest):
    try:
        return audit_conversation(conversation)
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="An internal audit error occurred",
        ) from error


@app.post("/audit/batch", response_model=BatchAuditResponse)
def audit_multiple_calls(request: BatchAuditRequest):
    try:
        results, elapsed = measure_execution(
            audit_batch,
            request.conversations,
        )

        safe_calls = sum(
            1 for result in results
            if result.status == "safe"
        )

        flagged_calls = len(results) - safe_calls

        throughput = calculate_throughput(
            len(results),
            elapsed,
        )

        return BatchAuditResponse(
            total_calls=len(results),
            safe_calls=safe_calls,
            flagged_calls=flagged_calls,
            results=results,
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Batch audit failed",
        ) from error
