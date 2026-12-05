
from typing import List

from src.models import ConversationRequest, AuditResult, Violation
from src.rules import detect_violations


SEVERITY_POINTS = {
    "low": 10,
    "medium": 25,
    "high": 40,
    "critical": 70,
}


def audit_conversation(
    conversation: ConversationRequest
) -> AuditResult:
    """
    Audit one conversation and return its safety assessment.
    """

    # Step 1: Detect possible violations.
    detected = detect_violations(conversation.transcript)

    # Step 2: Convert detected violations into Pydantic objects.
    violations = [
        Violation(**item)
        for item in detected
    ]

    # Step 3: Calculate risk score, capped at 100.
    risk_score = min(
        100,
        sum(
            SEVERITY_POINTS.get(v.severity, 0)
            for v in violations
        )
    )

    # Step 4: Check for critical violations.
    has_critical = any(
        v.severity == "critical"
        for v in violations
    )

    # Step 5: Check whether the customer requested a human.
    has_escalation_request = any(
        v.rule_id == "ESC_001"
        for v in violations
    )

    # Step 6: Decide whether human review is required.
    requires_review = (
        has_critical
        or risk_score >= 40
        or has_escalation_request
    )

    # Step 7: Determine conversation status.
    status = "flagged" if violations else "safe"

    # Step 8: Return the final audit result.
    return AuditResult(
        call_id=conversation.call_id,
        agent_id=conversation.agent_id,
        status=status,
        risk_score=risk_score,
        violations=violations,
        requires_human_review=requires_review,
    )


def audit_batch(
    conversations: List[ConversationRequest]
) -> List[AuditResult]:
    """
    Audit multiple conversations.
    """

    return [
        audit_conversation(conversation)
        for conversation in conversations
    ]
