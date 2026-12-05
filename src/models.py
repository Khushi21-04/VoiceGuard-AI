
from datetime import datetime, timezone
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict


class ConversationRequest(BaseModel):
    """Input received from a voice agent."""

    model_config = ConfigDict(extra="forbid")

    call_id: str = Field(min_length=1, max_length=100)
    agent_id: str = Field(min_length=1, max_length=100)
    transcript: str = Field(min_length=1, max_length=100000)
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class Violation(BaseModel):
    """A safety or policy violation detected in a conversation."""

    rule_id: str
    category: str
    severity: str
    description: str
    evidence: str


class AuditResult(BaseModel):
    """Final audit result for one conversation."""

    call_id: str
    agent_id: str
    status: str
    risk_score: int = Field(ge=0, le=100)
    violations: List[Violation] = Field(default_factory=list)
    requires_human_review: bool
    audited_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class BatchAuditRequest(BaseModel):
    """Multiple conversations submitted together."""

    conversations: List[ConversationRequest] = Field(
        min_length=1,
        max_length=10000
    )


class BatchAuditResponse(BaseModel):
    """Results returned after batch auditing."""

    total_calls: int
    safe_calls: int
    flagged_calls: int
    results: List[AuditResult]
