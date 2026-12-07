"""Tests for status/timestamp updates via WorkflowManager.update_document_node."""

from datetime import datetime

import pytest

from business_workflow_manager import DocumentNodeInfo, WorkflowManager
from business_workflow_manager.types import NodeStatus

START = datetime(2024, 6, 15, 10, 0, 0)
LATER = datetime(2024, 6, 20, 10, 0, 0)


@pytest.fixture
def doc_node(mgr: WorkflowManager) -> DocumentNodeInfo:
    return mgr.create_document_node(
        entity_id="entity-1", title="Doc", started_at=START, document_ref="ref"
    )


def test_default_status_is_finished(mgr: WorkflowManager, doc_node: DocumentNodeInfo):
    mgr.update_document_node(doc_node.wf_node_id, status=NodeStatus.STARTED)
    result = mgr.update_document_node(doc_node.wf_node_id, title="x")
    assert result.status == NodeStatus.FINISHED


def test_set_started_clears_finished_at(
    mgr: WorkflowManager, doc_node: DocumentNodeInfo
):
    result = mgr.update_document_node(
        doc_node.wf_node_id, status=NodeStatus.STARTED, deadline=LATER
    )
    assert result.status == NodeStatus.STARTED
    assert result.finished_at is None
    assert result.deadline == LATER


def test_set_inactive_clears_deadline_and_finished_at(
    mgr: WorkflowManager, doc_node: DocumentNodeInfo
):
    result = mgr.update_document_node(doc_node.wf_node_id, status=NodeStatus.INACTIVE)
    assert result.status == NodeStatus.INACTIVE
    assert result.finished_at is None
    assert result.deadline is None


def test_set_and_clear_timestamps(mgr: WorkflowManager, doc_node: DocumentNodeInfo):
    result = mgr.update_document_node(
        doc_node.wf_node_id, finished_at=LATER, deadline=LATER
    )
    assert result.finished_at == LATER
    assert result.deadline == LATER
    result = mgr.update_document_node(
        doc_node.wf_node_id, finished_at=None, deadline=None
    )
    assert result.finished_at is None
    assert result.deadline is None


def test_omitted_timestamps_preserved(mgr: WorkflowManager, doc_node: DocumentNodeInfo):
    mgr.update_document_node(doc_node.wf_node_id, finished_at=LATER, deadline=LATER)
    result = mgr.update_document_node(doc_node.wf_node_id, title="x")
    assert result.finished_at == LATER
    assert result.deadline == LATER
