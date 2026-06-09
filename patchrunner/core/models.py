from enum import Enum
from typing import Optional, Dict, Any, List
from pydantic import BaseModel, Field
from datetime import datetime

class PatchStatus(str, Enum):
    QUEUED = "queued"
    RUNNING = "running"
    TESTING = "testing"
    COMPLETED = "completed"
    FAILED = "failed"
    PENDING_APPROVAL = "pending_approval"

class AgentTrace(BaseModel):
    step: int
    action: str
    thought: str
    observation: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class PatchEvidence(BaseModel):
    tests_passed: List[str] = []
    tests_failed: List[str] = []
    coverage_delta: Optional[float] = None
    artifacts: List[str] = []

class PatchResult(BaseModel):
    patch_id: str
    issue_id: str
    status: PatchStatus
    diff: Optional[str] = None
    trace: List[AgentTrace] = []
    evidence: Optional[PatchEvidence] = None
    summary: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
