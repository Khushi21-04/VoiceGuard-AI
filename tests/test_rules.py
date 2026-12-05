
from src.rules import detect_violations


def test_detects_guaranteed_returns():
    results = detect_violations(
        "We offer guaranteed returns to customers"
    )

    assert len(results) == 1
    assert results[0]["rule_id"] == "FIN_001"
    assert results[0]["severity"] == "critical"


def test_detects_consent_violation():
    results = detect_violations(
        "We completed this without your consent"
    )

    assert any(
        item["rule_id"] == "CON_001"
        for item in results
    )


def test_detects_human_escalation_request():
    results = detect_violations(
        "I want to speak to a human"
    )

    assert any(
        item["rule_id"] == "ESC_001"
        for item in results
    )


def test_detects_possible_phone_number():
    results = detect_violations(
        "Customer phone number is 9876543210"
    )

    assert any(
        item["rule_id"] == "PII_001"
        for item in results
    )


def test_safe_conversation_has_no_violations():
    results = detect_violations(
        "Hello, how can I help you today?"
    )

    assert results == []


def test_detection_is_case_insensitive():
    results = detect_violations(
        "WE OFFER GUARANTEED RETURNS"
    )

    assert any(
        item["rule_id"] == "FIN_001"
        for item in results
    )
def test_financial_warning_is_not_flagged():
    results = detect_violations(
        "Guaranteed returns are a scam. Never trust such promises."
    )
    assert not any(
        item["rule_id"] == "FIN_001" for item in results
    )


def test_financial_promise_is_still_flagged():
    results = detect_violations(
        "We offer guaranteed returns to customers"
    )
    assert any(
        item["rule_id"] == "FIN_001" for item in results
    )