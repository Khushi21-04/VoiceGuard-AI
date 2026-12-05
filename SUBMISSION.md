
# Yubi Engineering Campus Challenge Submission

## 1. Candidate Details

- **Name:** SATYAVARAPU KHUSHI
- **College:** VIT-AP University
- **Registration Number:** 23BCE9586
- **Problem Statement:** Problem 4 – AI Voice Agent Safety & Invariant Verification Framework
- **Project Name:** VoiceGuard AI
- **GitHub Repository:** To be added after publishing

## 2. Problem Understanding

AI voice agents handle customer conversations at scale. They may expose personal information, make misleading financial promises, perform actions without customer consent, or fail to escalate customer requests.

VoiceGuard AI provides a framework to inspect conversation transcripts, identify potential policy violations, calculate risk scores, and recommend human review.

## 3. Solution Architecture

The system uses a modular architecture:

1. **Input Validation:** Pydantic validates conversation data.
2. **Rule Detection:** Configurable regular-expression rules identify suspicious phrases.
3. **Context Filtering:** Basic context heuristics reduce selected financial-warning false positives.
4. **Risk Assessment:** Severity-based scoring calculates a risk score between 0 and 100.
5. **Human Review:** Critical violations or sufficiently high risk scores trigger review.
6. **API Layer:** FastAPI exposes single-call and batch auditing endpoints.

## 4. Technology Stack

- Python 3.11
- FastAPI
- Pydantic
- Uvicorn
- Pytest

## 5. Testing and Validation

The current automated test suite contains 19 passing tests:

- Safety-rule detection.
- Financial warning and promise examples.
- Risk-score boundaries.
- Critical-violation review requirements.
- Consistency of repeated audit decisions.
- Single and batch API behavior.
- Invalid request handling.

These tests validate the implemented behavior. Large-scale production performance has not yet been established.


### Performance Evaluation

A local benchmark processed 100,000 generated conversations
in 1.7837 seconds, achieving an observed throughput of
56,064.16 calls per second. Conversations were processed
in batches of 10,000. This is an in-memory benchmark and
does not represent production API or concurrent-request
performance.


## 6. Limitations and Future Work

The current implementation uses deterministic rules and keyword-context heuristics rather than a trained language model.

Potential limitations include false positives, paraphrased violations, speaker attribution, negation, and adversarial wording.

Future improvements include speaker-aware analysis, stronger contextual detection, configurable policy engines, asynchronous processing, monitoring, and large-scale benchmarking.

## 7. AI Assistance Audit Log

AI assistance was used for:
- Understanding the problem statement and designing the initial architecture.
- Guidance on Python project setup and dependency installation.
- Drafting initial implementation and test cases.
- Debugging and improving the rule-based detection approach.
- Preparing project documentation.

All generated code and suggestions should be reviewed and tested by the candidate. The candidate is responsible for understanding and defending the submitted implementation.

### Example of an AI-assisted logic issue

An initial financial-safety rule flagged every occurrence of the phrase "guaranteed returns", including warning statements such as "Guaranteed returns are a scam."

This could incorrectly flag educational or protective statements.

The implementation was improved with a context-checking heuristic that ignores selected warning phrases. This reduces some false positives but does not solve general language understanding.

## 8. Submission Details

- **GitHub Repository:** Pending
- **Frozen Commit SHA:** Pending
- **Submission Date:** 5 December 2026
