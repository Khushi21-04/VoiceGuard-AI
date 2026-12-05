
# VoiceGuard AI
### AI Voice Agent Safety and Invariant Verification Framework

VoiceGuard AI is a lightweight framework for auditing AI voice-agent conversations and identifying potential safety and policy violations.

## Problem

AI voice agents can accidentally expose personal information, make misleading financial promises, perform actions without consent, or fail to handle customer escalation requests.

VoiceGuard AI analyzes conversation transcripts and flags potential violations using configurable detection rules.

## Features

- Detects possible phone-number exposure.
- Identifies potentially misleading guaranteed-return claims.
- Detects phrases indicating actions without customer consent.
- Identifies requests for human assistance.
- Assigns risk scores based on violation severity.
- Recommends human review for high-risk conversations.
- Supports individual and batch conversation auditing.
- Provides REST APIs using FastAPI.
- Includes automated tests for rules, invariants, and API endpoints.

## Technology Stack

- Python 3.11
- FastAPI
- Pydantic
- Uvicorn
- Pytest

## Project Structure

```text
yubi-challenge/
├── data/
│   └── sample_calls.json
├── src/
│   ├── __init__.py
│   ├── auditor.py
│   ├── main.py
│   ├── metrics.py
│   ├── models.py
│   └── rules.py
├── tests/
│   ├── test_api.py
│   ├── test_invariants.py
│   └── test_rules.py
├── requirements.txt
└── README.md
```

## Setup

Python 3.11 is recommended.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it in Git Bash:

```bash
source .venv/Scripts/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the application

```bash
python -m uvicorn src.main:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application status |
| GET | /health | Health check |
| POST | /audit | Audit one conversation |
| POST | /audit/batch | Audit multiple conversations |

## Run tests

```bash
python -m pytest -v
```

## Current Limitations

- Detection is based on configurable regular expressions and context heuristics.
- Phone-number detection may produce false positives.
- Context checks do not provide complete natural-language understanding.
- Production deployment requires additional load testing, monitoring, and privacy controls.

## Future Improvements

- Speaker-aware transcript analysis.
- More robust contextual and adversarial detection.
- Scalable asynchronous batch processing.
- Monitoring and audit dashboards.
- Configurable policy rules.


## Performance Benchmark

VoiceGuard AI was tested with 100,000 generated conversations,
processed in 10 batches of 10,000 conversations each.

| Metric | Result |
|---|---:|
| Total conversations | 100,000 |
| Safe conversations | 25,000 |
| Flagged conversations | 75,000 |
| Execution time | 1.7837 seconds |
| Throughput | 56,064.16 calls/second |

The benchmark measures local in-memory processing, including
conversation model creation and auditing. It does not measure
HTTP/network overhead, concurrent API requests, database
operations, or production deployment performance.

The test data was synthetically generated with a 25% safe
and 75% flagged distribution. These results demonstrate
processing speed, not real-world detection accuracy.

