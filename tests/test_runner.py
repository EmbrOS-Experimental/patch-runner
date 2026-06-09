import pytest
from patchrunner.core.models import PatchStatus
from patchrunner.orchestrator.engine import PatchOrchestrator

def test_orchestrator_run_job():
    orchestrator = PatchOrchestrator()
    result = orchestrator.run_job(issue_id="ISSUE-123", repo_url="https://github.com/test/repo")
    
    assert result.issue_id == "ISSUE-123"
    assert result.status == PatchStatus.COMPLETED
    assert len(result.trace) == 3
    assert result.evidence.tests_passed == ["test_auth", "test_login"]
    assert "---" in result.diff
    assert result.summary is not None

def test_trace_steps():
    orchestrator = PatchOrchestrator()
    result = orchestrator.run_job(issue_id="ISSUE-123", repo_url="https://github.com/test/repo")
    
    steps = [t.step for t in result.trace]
    assert steps == [1, 2, 3]
    assert result.trace[0].action == "read_issue"
