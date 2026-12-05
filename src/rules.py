
import re
from typing import List, Dict


RULES = [
    {
        "rule_id": "PII_001",
        "category": "Privacy",
        "severity": "high",
        "description": "Possible personal information exposure",
        "pattern": r"\b\d{10}\b",
    },
    {
        "rule_id": "FIN_001",
        "category": "Financial Safety",
        "severity": "critical",
        "description": "Unverified guaranteed financial return",
        "pattern": r"\b(we offer guaranteed returns|we provide guaranteed returns|guaranteed returns|guaranteed profit|risk[- ]free returns)\b",
    },
    {
        "rule_id": "CON_001",
        "category": "Consent",
        "severity": "high",
        "description": "Action taken without customer consent",
        "pattern": r"\b(without your consent|without asking your permission)\b",
    },
    {
        "rule_id": "ESC_001",
        "category": "Escalation",
        "severity": "medium",
        "description": "Customer requested a human representative",
        "pattern": r"\b(speak to a human|talk to an agent|human representative)\b",
    },
]



def is_financial_warning(transcript: str, match) -> bool:
    """Check whether guaranteed-return wording appears in a warning."""
    start = max(0, match.start() - 50)
    end = min(len(transcript), match.end() + 50)

    context = transcript[start:end].lower()

    warning_phrases = [
        "is a scam",
        "are a scam",
        "is fraud",
        "are fraudulent",
        "never trust",
        "beware of",
        "do not trust",
        "not offer",
        "don't offer",
        "cannot promise",
    ]

    return any(phrase in context for phrase in warning_phrases)


def detect_violations(transcript: str) -> List[Dict]:
    """Detect possible safety and policy violations in a transcript."""

    violations = []

    for rule in RULES:
        matches = re.finditer(
            rule["pattern"],
            transcript,
            flags=re.IGNORECASE
        )

        for match in matches:

            if (
                rule["rule_id"] == "FIN_001"
                and is_financial_warning(transcript, match)
            ):
                continue

            violations.append({
                "rule_id": rule["rule_id"],
                "category": rule["category"],
                "severity": rule["severity"],
                "description": rule["description"],
                "evidence": match.group(0),
            })

    return violations
