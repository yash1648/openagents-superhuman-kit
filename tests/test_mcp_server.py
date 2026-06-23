"""
Tests for the Super-Human MCP Server core logic.
"""

import json
import os
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

import pytest

# Add kit root to path
KIT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KIT_DIR))

# Import MCP server functions directly
from mcp.superhuman_server import (
    tool_think,
    tool_plan,
    tool_checkpoint,
    tool_digest,
    tool_verify,
    tool_learn,
)


class TestToolThink:
    """Tests for the think() tool."""

    def test_basic_think(self):
        result = tool_think({"turn_type": "reason"})
        assert result["status"] == "ready"
        assert "loop" in result
        assert "acknowledge" in result["loop"]
        assert "observe" in result["loop"]
        assert "execute" in result["loop"]
        assert "verify" in result["loop"]

    def test_think_with_context(self):
        result = tool_think({"turn_type": "code", "context": "Some context", "goal": "Fix bug"})
        assert result["status"] == "ready"
        assert "Fix bug" in result["loop"]["acknowledge"]

    def test_think_code_type(self):
        result = tool_think({"turn_type": "code"})
        assert "compile" in result["loop"]["verify"]
        assert "Read the relevant code" in result["loop"]["execute"]

    def test_think_debug_type(self):
        result = tool_think({"turn_type": "debug"})
        assert "hypotheses" in result["loop"]["execute"]
        assert "root cause" in result["loop"]["verify"]

    def test_think_research_type(self):
        result = tool_think({"turn_type": "research"})
        assert "Search multiple sources" in result["loop"]["execute"]
        assert "credible" in result["loop"]["verify"]

    def test_think_default_type(self):
        result = tool_think({})
        assert result["status"] == "ready"
        assert "step by step" in result["loop"]["execute"]

    def test_think_includes_instruction(self):
        result = tool_think({"turn_type": "code"})
        assert "instruction" in result
        assert "VERIFY" in result["instruction"]


class TestToolPlan:
    """Tests for the plan() tool."""

    def test_basic_plan(self):
        result = tool_plan({"goal": "Test goal"})
        assert result["status"] == "created"
        assert "plan_id" in result
        assert result["total_steps"] > 0
        assert result["current_step"] == 0
        assert result["next_step"] is not None

    def test_plan_max_steps(self):
        result = tool_plan({"goal": "Test", "max_steps": 3})
        assert result["total_steps"] == 3

    def test_plan_clamps_max_steps(self):
        result = tool_plan({"goal": "Test", "max_steps": 100})
        assert result["total_steps"] <= 8  # framework limit

    def test_plan_creates_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("mcp.superhuman_server.PLANS_DIR", Path(tmp)):
                result = tool_plan({"goal": "File test"})
                plan_file = Path(tmp) / f"{result['plan_id']}.json"
                assert plan_file.exists()
                data = json.loads(plan_file.read_text())
                assert data["goal"] == "File test"

    def test_plan_steps_have_verify_criteria(self):
        result = tool_plan({"goal": "Test"})
        for step in result.get("steps", []):
            assert "verify" in step

    def test_plan_steps_have_phases(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            with patch("mcp.superhuman_server.PLANS_DIR", Path(tmp)):
                result = tool_plan({"goal": "Test"})
                # Steps are written to the plan file
                plan_file = Path(tmp) / f"{result['plan_id']}.json"
                assert plan_file.exists()
                data = json.loads(plan_file.read_text())
                phases = [s["phase"] for s in data["steps"]]
                assert "understand" in phases
                assert "execute" in phases


class TestToolCheckpoint:
    """Tests for the checkpoint() tool."""

    def test_save_checkpoint(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("mcp.superhuman_server.CHECKPOINT_DIR", Path(tmp)):
                result = tool_checkpoint({
                    "action": "save",
                    "plan_id": "test123",
                    "step": 3,
                    "data": {"key": "value"},
                })
                assert result["status"] == "saved"
                assert result["plan_id"] == "test123"
                assert result["step"] == 3

                cp_file = Path(tmp) / "test123.json"
                assert cp_file.exists()

    def test_restore_checkpoint(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("mcp.superhuman_server.CHECKPOINT_DIR", Path(tmp)):
                # Save first
                tool_checkpoint({"action": "save", "plan_id": "restore_test", "step": 5})

                # Restore
                result = tool_checkpoint({"action": "restore", "plan_id": "restore_test"})
                assert result["status"] == "restored"
                assert result["step"] == 5

    def test_restore_nonexistent(self):
        result = tool_checkpoint({"action": "restore", "plan_id": "nonexistent"})
        assert result["status"] == "not_found"

    def test_list_checkpoints(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("mcp.superhuman_server.CHECKPOINT_DIR", Path(tmp)):
                tool_checkpoint({"action": "save", "plan_id": "list_test_1", "step": 1})
                tool_checkpoint({"action": "save", "plan_id": "list_test_2", "step": 2})

                result = tool_checkpoint({"action": "list"})
                assert len(result["checkpoints"]) >= 2

    def test_delete_checkpoint(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("mcp.superhuman_server.CHECKPOINT_DIR", Path(tmp)):
                tool_checkpoint({"action": "save", "plan_id": "delete_test"})
                result = tool_checkpoint({"action": "delete", "plan_id": "delete_test"})
                assert result["status"] == "deleted"

    def test_delete_nonexistent(self):
        result = tool_checkpoint({"action": "delete", "plan_id": "no_such_file"})
        assert result["status"] == "not_found"

    def test_unknown_action(self):
        result = tool_checkpoint({"action": "unknown_action"})
        assert result["status"] == "error"


class TestToolDigest:
    """Tests for the digest() tool."""

    def test_empty_messages(self):
        result = tool_digest({})
        assert result["compressed"] is True
        assert "No messages to digest" in result["digest"]

    def test_basic_digest(self):
        messages = [
            {"content": "Some conversation text"},
            {"content": "More text here"},
        ]
        result = tool_digest({"messages": messages})
        assert result["compressed"] is True
        assert result["original_turns"] == 2

    def test_digest_preserves_goal(self):
        messages = [{"content": "Hello"}]
        result = tool_digest({"messages": messages, "goal": "My important goal"})
        assert "My important goal" in result["digest"]

    def test_digest_extracts_decisions(self):
        messages = [{"content": "decision: use PostgreSQL for storage"}]
        result = tool_digest({"messages": messages, "goal": "Design DB"})
        assert "decisions" in result["digest"].lower() or "PostgreSQL" in result["digest"]

    def test_digest_compression_ratio(self):
        messages = [{"content": "A" * 1000} for _ in range(10)]
        result = tool_digest({"messages": messages})
        assert result["compression_pct"] > 0
        assert result["original_chars"] > result["digest_chars"]


class TestToolVerify:
    """Tests for the verify() tool."""

    def test_basic_verify(self):
        result = tool_verify({"goal": "Test goal"})
        assert result["status"] == "ready"
        assert result["total_checks"] > 0

    def test_verify_with_criteria(self):
        criteria = ["Output should be correct", "Output should be complete"]
        result = tool_verify({"goal": "Test", "criteria": criteria})
        assert result["total_checks"] == 2
        assert len(result["checks"]) == 2

    def test_verify_each_check_has_id(self):
        result = tool_verify({"goal": "Test"})
        for check in result["checks"]:
            assert "id" in check
            assert "criterion" in check
            assert "status" in check

    def test_verify_has_verification_prompt(self):
        result = tool_verify({"goal": "Test"})
        assert "verification_prompt" in result
        assert "should be" in result["verification_prompt"]

    def test_verify_auto_generates_criteria(self):
        result = tool_verify({"goal": "Build a login system"})
        assert result["total_checks"] >= 3  # At least the auto-generated ones


class TestToolLearn:
    """Tests for the learn() tool."""

    def test_store_and_query(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("mcp.superhuman_server.MEMORY_DIR", Path(tmp)):
                # Store
                result = tool_learn({
                    "action": "store",
                    "key": "test_key",
                    "value": "test_value",
                    "tags": ["test"],
                })
                assert result["status"] == "stored"
                assert result["key"] == "test_key"

                # Query
                result = tool_learn({
                    "action": "query",
                    "query": "test_key",
                })
                assert result["count"] >= 1

    def test_store_requires_key_and_value(self):
        result = tool_learn({"action": "store", "key": "", "value": ""})
        assert result["status"] == "error"

    def test_query_no_results(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("mcp.superhuman_server.MEMORY_DIR", Path(tmp)):
                result = tool_learn({
                    "action": "query",
                    "query": "nonexistent_term_xyz",
                })
                assert result["count"] == 0

    def test_recent_memories(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("mcp.superhuman_server.MEMORY_DIR", Path(tmp)):
                # Store a few items
                tool_learn({"action": "store", "key": "a", "value": "1", "tags": []})
                tool_learn({"action": "store", "key": "b", "value": "2", "tags": []})

                result = tool_learn({"action": "recent", "limit": 10})
                assert result["count"] >= 2

    def test_recent_respects_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("mcp.superhuman_server.MEMORY_DIR", Path(tmp)):
                tool_learn({"action": "store", "key": "a", "value": "1", "tags": []})

                result = tool_learn({"action": "recent", "limit": 1})
                assert len(result["results"]) <= 1

    def test_unknown_action(self):
        result = tool_learn({"action": "invalid_action"})
        assert result["status"] == "error"


class TestCrossPlatform:
    """Tests for cross-platform compatibility."""

    def test_path_uses_posix(self):
        """All paths should use forward slashes or pathlib."""
        from mcp.superhuman_server import MEMORY_DIR, CHECKPOINT_DIR, PLANS_DIR, LOGS_DIR
        # Verify they are Path objects (cross-platform safe)
        assert isinstance(MEMORY_DIR, Path)
        assert isinstance(CHECKPOINT_DIR, Path)
        assert isinstance(PLANS_DIR, Path)
        assert isinstance(LOGS_DIR, Path)

    def test_no_hardcoded_bash(self):
        """Verify MCP server doesn't contain hardcoded bash commands."""
        server_path = KIT_DIR / "mcp" / "superhuman_server.py"
        content = server_path.read_text()
        assert "bash" not in content
        assert "shutil" not in content  # only uses pathlib

    @pytest.mark.skipif(sys.platform == "win32", reason="Unix-only test")
    def test_shebang_python3(self):
        """All Python scripts should have proper shebang (Unix)."""
        py_files = list((KIT_DIR / "mcp").glob("*.py")) + \
                    list((KIT_DIR / "bin").glob("*.py")) + \
                    [KIT_DIR / "install.py"]
        for py_file in py_files:
            if py_file.exists():
                content = py_file.read_text()
                assert content.startswith("#!/usr/bin/env python3"), \
                    f"{py_file.name} missing shebang"
