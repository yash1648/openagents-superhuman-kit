"""
Tests for the converted Python scripts (validate, agent_gen, composer, memory, self_heal).
"""

import json
import os
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

import pytest

KIT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KIT_DIR))


# ── validate.py tests ──────────────────────────────────────────────
class TestValidateScript:
    """Tests for bin/validate.py core functions."""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Import the module fresh for each test."""
        self.module = __import__("bin.validate", fromlist=["main"])
        # Reset counters
        self.module.pass_count = 0
        self.module.warn_count = 0
        self.module.fail_count = 0
        yield

    def test_basic_import(self):
        """Script imports without error."""
        assert self.module is not None

    def test_validate_agents(self):
        """Agent validation runs without error."""
        self.module.validate_agents()
        # Should not crash — counts don't matter for this test

    def test_validate_skills(self):
        """Skill validation runs without error."""
        self.module.validate_skills()

    def test_validate_context(self):
        """Context validation runs without error."""
        self.module.validate_context()

    def test_validate_cross_refs(self):
        """Cross-reference validation runs without error."""
        self.module.validate_cross_refs()

    def test_validate_scripts(self):
        """Script validation runs without error."""
        self.module.validate_scripts()


# ── agent_gen.py tests ─────────────────────────────────────────────
class TestAgentGenScript:
    """Tests for bin/agent_gen.py."""

    @pytest.fixture(autouse=True)
    def setup(self):
        self.module = __import__("bin.agent_gen", fromlist=["main"])
        yield

    def test_basic_import(self):
        assert self.module is not None

    def test_to_kebab(self):
        assert self.module.to_kebab("SecurityAuditor") == "security-auditor"
        assert self.module.to_kebab("MyCoolAgent") == "my-cool-agent"
        assert self.module.to_kebab("simple") == "simple"

    def test_valid_categories(self):
        assert "core" in self.module.VALID_CATEGORIES
        assert "code" in self.module.VALID_CATEGORIES
        assert "development" in self.module.VALID_CATEGORIES
        assert "meta" in self.module.VALID_CATEGORIES
        assert len(self.module.VALID_CATEGORIES) == 4

    def test_agent_template_renders(self):
        content = self.module.AGENT_TEMPLATE.format(name="TestAgent", category="code")
        assert "TestAgent" in content
        assert "code" in content
        assert "name: TestAgent" in content

    def test_manifest_stub_renders(self):
        content = self.module.MANIFEST_STUB.format(
            name="TestAgent", category="code", kebab="test-agent",
        )
        assert "test-agent" in content
        assert "TestAgent" in content
        assert "code" in content


# ── composer.py tests ──────────────────────────────────────────────
class TestComposerScript:
    """Tests for bin/composer.py."""

    @pytest.fixture(autouse=True)
    def setup(self):
        self.module = __import__("bin.composer", fromlist=["main"])
        yield

    def test_basic_import(self):
        assert self.module is not None

    def test_validate_valid_plan(self):
        plan = {
            "task": "Build feature",
            "chain": [{"agent": "CoderAgent", "description": "Write code"}],
        }
        with tempfile.TemporaryDirectory() as tmp:
            plan_path = Path(tmp) / "plan.json"
            assert self.module.validate_plan(plan, plan_path) is True

    def test_validate_invalid_plan_no_task(self):
        plan = {"chain": []}
        with tempfile.TemporaryDirectory() as tmp:
            plan_path = Path(tmp) / "plan.json"
            assert self.module.validate_plan(plan, plan_path) is False

    def test_validate_plan_no_chain_or_parallel(self):
        plan = {"task": "Test"}
        with tempfile.TemporaryDirectory() as tmp:
            plan_path = Path(tmp) / "plan.json"
            assert self.module.validate_plan(plan, plan_path) is False

    def test_validate_plan_with_parallel(self):
        plan = {
            "task": "Test",
            "parallel": [{"agents": ["A", "B"]}],
        }
        with tempfile.TemporaryDirectory() as tmp:
            plan_path = Path(tmp) / "plan.json"
            assert self.module.validate_plan(plan, plan_path) is True

    def test_dry_run_output(self, capsys):
        plan = {"task": "Test task", "chain": [{"agent": "AgentA", "description": "Step 1"}]}
        self.module.dry_run(plan)
        captured = capsys.readouterr()
        assert "Test task" in captured.out
        assert "AgentA" in captured.out


# ── memory.py tests ────────────────────────────────────────────────
class TestMemoryScript:
    """Tests for bin/memory.py."""

    @pytest.fixture(autouse=True)
    def setup(self):
        self.module = __import__("bin.memory", fromlist=["main"])
        yield

    def test_basic_import(self):
        assert self.module is not None

    def test_cmd_store_and_get(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("bin.memory.MEMORY_DIR", Path(tmp)):
                self.module.cmd_store("key1", "value1")
                # Manually read the file
                kv_file = Path(tmp) / "kv-store.jsonl"
                assert kv_file.exists()
                lines = kv_file.read_text().strip().split("\n")
                assert len(lines) == 1
                entry = json.loads(lines[0])
                assert entry["key"] == "key1"
                assert entry["value"] == "value1"

    def test_cmd_get_existing(self, capsys):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("bin.memory.MEMORY_DIR", Path(tmp)):
                self.module.cmd_store("mykey", "myvalue")
                self.module.cmd_get("mykey")
                captured = capsys.readouterr()
                assert "myvalue" in captured.out

    def test_cmd_get_nonexistent(self, capsys):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("bin.memory.MEMORY_DIR", Path(tmp)):
                self.module.cmd_get("nonexistent")
                captured = capsys.readouterr()
                # Strip ANSI color codes for assertion
                import re
                clean = re.sub(r'\033\[[0-9;]*m', '', captured.out)
                assert "No memory store found" in clean or "not found" in clean.lower()

    def test_cmd_query(self, capsys):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("bin.memory.MEMORY_DIR", Path(tmp)):
                self.module.cmd_store("alpha", "beta gamma")
                self.module.cmd_query("gamma")
                captured = capsys.readouterr()
                assert "Found" in captured.out or "alpha" in captured.out

    def test_cmd_stats(self, capsys):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("bin.memory.MEMORY_DIR", Path(tmp)):
                self.module.cmd_stats()
                captured = capsys.readouterr()
                assert "Memory Statistics" in captured.out

    def test_cmd_recent(self, capsys):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("bin.memory.MEMORY_DIR", Path(tmp)):
                self.module.cmd_recent(5)
                captured = capsys.readouterr()
                # Should not crash

    def test_cmd_pattern_creates_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            patterns_dir = Path(tmp) / "patterns"
            patterns_dir.mkdir(parents=True, exist_ok=True)
            with patch("bin.memory.PATTERNS_DIR", patterns_dir):
                self.module.cmd_pattern("test_pattern", "A pattern for testing")
                pf = patterns_dir / "test_pattern.md"
                assert pf.exists()
                content = pf.read_text()
                assert "test_pattern" in content
                assert "A pattern for testing" in content


# ── self_heal.py tests ─────────────────────────────────────────────
class TestSelfHealScript:
    """Tests for bin/self_heal.py."""

    @pytest.fixture(autouse=True)
    def setup(self):
        self.module = __import__("bin.self_heal", fromlist=["main"])
        yield

    def test_basic_import(self):
        assert self.module is not None

    def test_scan_empty_logs(self, capsys):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            logs_dir = tmp_path / "execution-logs"
            with patch("bin.self_heal.EXEC_LOGS_DIR", logs_dir):
                logs_dir.mkdir(parents=True, exist_ok=True)
                failures = self.module.scan_logs()
                assert failures == 0
                captured = capsys.readouterr()
                assert "No execution logs found" in captured.out

    def test_scan_clean_log(self, capsys):
        with tempfile.TemporaryDirectory() as tmp:
            logs_dir = Path(tmp) / "execution-logs"
            logs_dir.mkdir(parents=True, exist_ok=True)
            (logs_dir / "clean_log.md").write_text("Everything worked fine", encoding="utf-8")

            with patch("bin.self_heal.EXEC_LOGS_DIR", logs_dir):
                failures = self.module.scan_logs()
                assert failures == 0
                captured = capsys.readouterr()
                assert "Clean" in captured.out

    def test_scan_detects_failure(self, capsys):
        with tempfile.TemporaryDirectory() as tmp:
            logs_dir = Path(tmp) / "execution-logs"
            logs_dir.mkdir(parents=True, exist_ok=True)
            (logs_dir / "failed_log.md").write_text(
                "Error: missing context file for config\nCause: file not found",
                encoding="utf-8",
            )

            with patch("bin.self_heal.EXEC_LOGS_DIR", logs_dir):
                failures = self.module.scan_logs()
                assert failures >= 1
                captured = capsys.readouterr()
                assert "Failure detected" in captured.out

    def test_failure_patterns_defined(self):
        assert "missing_context" in self.module.FAILURE_PATTERNS
        assert "permission_error" in self.module.FAILURE_PATTERNS
        assert "missing_agent" in self.module.FAILURE_PATTERNS
        assert "skill_loading" in self.module.FAILURE_PATTERNS
        assert "missing_dependency" in self.module.FAILURE_PATTERNS


# ── Cross-platform tests ───────────────────────────────────────────
class TestCrossPlatformScripts:
    """Cross-platform compatibility tests for all scripts."""

    @pytest.mark.parametrize("script_name", [
        "validate.py",
        "agent_gen.py",
        "composer.py",
        "memory.py",
        "self_heal.py",
    ])
    def test_scripts_compile(self, script_name):
        """All Python scripts must compile without syntax errors."""
        script_path = KIT_DIR / "bin" / script_name
        assert script_path.exists(), f"{script_name} not found"
        with open(script_path, encoding="utf-8") as f:
            code = f.read()
        compile(code, str(script_path), "exec")  # Will raise SyntaxError if invalid

    @pytest.mark.parametrize("script_name", [
        "validate.py",
        "agent_gen.py",
        "composer.py",
        "memory.py",
        "self_heal.py",
    ])
    def test_no_bash_specific_features(self, script_name):
        """Python scripts must not contain bash-specific code."""
        script_path = KIT_DIR / "bin" / script_name
        content = script_path.read_text(encoding="utf-8")
        forbidden = [
            "set -euo", "#!/bin/bash", "#!/usr/bin/env bash",
            "os.execvp",  # Unix-only syscall
        ]
        for item in forbidden:
            assert item not in content, f"{script_name} contains {item}"

    @pytest.mark.parametrize("bat_name", [
        "validate.bat",
        "agent-gen.bat",
        "composer.bat",
        "memory.bat",
        "self-heal.bat",
        "harness.bat",
        "orchestrate.bat",
        "superhuman-health.bat",
    ])
    def test_windows_bat_files(self, bat_name):
        """All .bat files must exist and call python."""
        bat_path = KIT_DIR / "bin" / bat_name
        assert bat_path.exists(), f"{bat_name} not found"
        content = bat_path.read_text(encoding="utf-8")
        assert "@echo off" in content, f"{bat_name} missing @echo off"
        assert "python" in content, f"{bat_name} missing python call"

    def test_install_bat_exists(self):
        """install.bat must exist at root."""
        bat_path = KIT_DIR / "install.bat"
        assert bat_path.exists()
        content = bat_path.read_text(encoding="utf-8")
        assert "@echo off" in content
        assert "install.py" in content or "python" in content

    def test_install_py_compiles(self):
        """install.py must compile."""
        install_path = KIT_DIR / "install.py"
        assert install_path.exists()
        with open(install_path, encoding="utf-8") as f:
            code = f.read()
        compile(code, str(install_path), "exec")
