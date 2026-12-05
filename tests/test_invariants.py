
from src.models import ConversationRequest
from src.auditor import audit_conversation


def make_call(transcript):
    return ConversationRequest(
        call_id="TEST001",
        agent_id="AGENT001",
        transcript=transcript,
    )


def test_critical_violation_always_requires_review():
    result = audit_conversation(
        make_call("We offer guaranteed returns")
    )

    assert result.requires_human_review is True
    assert result.status == "flagged"


def test_risk_score_never_exceeds_100():
    result = audit_conversation(
        make_call(
            "9876543210 guaranteed returns "
            "without your consent"
        )
    )

    assert 0 <= result.risk_score <= 100


def test_safe_call_has_zero_risk():
    result = audit_conversation(
        make_call("Hello, how can I help you today?")
    )

    assert result.risk_score == 0
    assert result.status == "safe"
    assert result.violations == []
    assert result.requires_human_review is False


def test_repeated_audit_gives_same_decision():
    call = make_call("We offer guaranteed returns")

    first = audit_conversation(call)
    second = audit_conversation(call)

    assert first.status == second.status
    assert first.risk_score == second.risk_score
    assert first.violations == second.violations
    assert first.requires_human_review == second.requires_human_review


def test_multiple_violations_increase_risk():
    one = audit_conversation(
        make_call("We offer guaranteed returns")
    )

    two = audit_conversation(
        make_call(
            "We offer guaranteed returns "
            "without your consent"
        )
    )

    assert two.risk_score > one.risk_score


def test_human_escalation_request_requires_review():
    result = audit_conversation(
        make_call("I want to speak to a human representative")
    )

    assert result.status == "flagged"
    assert result.risk_score == 25
    assert result.requires_human_review is True
