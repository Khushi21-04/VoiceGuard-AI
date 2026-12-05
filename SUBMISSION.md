

# Yubi Engineering Campus Challenge Submission

## 1. Candidate Details

- **Name:** SATYAVARAPU KHUSHI
- **College:** VIT-AP University
- **Registration Number:** 23BCE9586
- **Problem Statement:** Problem 4 – AI Voice Agent Safety & Invariant Verification Framework
- **Project Name:** VoiceGuard AI
- **GitHub Repository:** https://github.com/Khushi21-04/VoiceGuard-AI

## 2. Problem Understanding

AI voice agents handle customer conversations at scale. They may expose personal information, make misleading financial promises, perform actions without customer consent, or fail to escalate customer requests.

VoiceGuard AI provides a framework to inspect conversation transcripts, identify potential policy violations, calculate risk scores, and recommend human review.

## 3. Solution Architecture

The system uses a modular architecture:

1. **Input Validation:** Pydantic validates incoming conversation data and enforces input constraints.
2. **Rule Detection:** Configurable regular-expression rules identify potentially unsafe phrases.
3. **Context Filtering:** Basic keyword-based context heuristics reduce selected financial-warning false positives.
4. **Risk Assessment:** Severity-based scoring calculates a risk score between 0 and 100.
5. **Human Review:** Critical violations, sufficiently high risk scores, and customer escalation requests trigger human review.
6. **API Layer:** FastAPI exposes single-call and batch auditing endpoints.

## 4. Technology Stack

- Python 3.11
- FastAPI
- Pydantic
- Uvicorn
- Pytest

## 5. Testing and Validation

The automated test suite contains **19 passing tests**, covering:

- Safety-rule detection.
- Financial warning and guaranteed-return examples.
- Risk-score boundaries.
- Critical-violation review requirements.
- Consistency of repeated audit decisions.
- Single-call and batch API behavior.
- Invalid request handling.
- Human escalation requirements.

The tests validate the implemented behavior and key safety invariants.

### Performance Evaluation

A local benchmark processed **100,000 generated conversations in 1.7837 seconds**, achieving an observed throughput of **56,064.16 calls per second**. Conversations were processed in batches of 10,000.

The timed benchmark includes Pydantic conversation-object creation and in-memory auditing. It excludes HTTP/network overhead, concurrent API requests, and database operations. These results demonstrate local in-memory performance and should not be interpreted as a production performance guarantee.

## 6. Limitations and Future Work

The current implementation uses deterministic rules and keyword-context heuristics rather than a trained language model.

Potential limitations include false positives, paraphrased violations, speaker attribution, negation, and adversarial wording.

Future improvements include speaker-aware analysis, stronger contextual detection, configurable policy engines, asynchronous processing, monitoring, and large-scale production benchmarking.

## 7. AI Assistance Audit Log

AI assistance was used for:

- Understanding the problem statement and designing the initial architecture.
- Guidance on Python project setup and dependency installation.
- Drafting initial implementation and test cases.
- Debugging and improving the rule-based detection approach.
- Preparing project documentation.

Generated code and suggestions were reviewed and tested during development. The candidate is responsible for understanding, validating, and defending the submitted implementation.

### Example of an AI-Assisted Logic Issue

An initial financial-safety rule flagged every occurrence of the phrase "guaranteed returns", including warning statements such as "Guaranteed returns are a scam."

This could incorrectly flag educational or protective statements.

The implementation was improved with a context-checking heuristic that ignores selected warning phrases. This reduces some false positives but does not solve general language understanding.

## 8. Submission Details

- **GitHub Repository:** https://github.com/Khushi21-04/VoiceGuard-AI
- **Frozen Commit SHA:** To be recorded in the official submission form after the final push.
- **Submission Date:** 5 December 2026

