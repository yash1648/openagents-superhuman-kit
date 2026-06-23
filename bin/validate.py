#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════╗
║  Super-Human Validation Pipeline                                ║
║                                                                  ║
║  Validates ALL agent files, skills, context, and cross-refs.    ║
║  Cross-platform: works on Linux, macOS, Windows.                ║
║                                                                  ║
║  Usage: python3 bin/validate.py [--fix] [--strict]               ║
╚══════════════════════════════════════════════════════════════════╝
"""

import json
import os
import re
import sys
from pathlib import Path
from typing import Optional

KIT_DIR = Path(__file__).resolve().parent.parent
OAC_DIR = Path(os.environ.get("OAC_DIR", str(Path.home() / ".opencode")))

# Color support
USE_COLOR = os.name != "nt" or ("TERM" in os.environ and os.environ["TERM"] not in ("", "dumb"))


def _c(code: str, text: str) -> str:
    return f"{code}{text}\033[0m" if USE_COLOR else text


def red(text: str) -> str:
    return _c("\033[0;31m", text)


def green(text: str) -> str:
    return _c("\033[0;32m", text)


def yellow(text: str) -> str:
    return _c("\033[1;33m", text)


def cyan(text: str) -> str:
    return _c("\033[0;36m", text)


# ── Result tracking ────────────────────────────────────────────────
pass_count = 0
warn_count = 0
fail_count = 0


def check_pass(msg: str) -> None:
    global pass_count
    pass_count += 1
    print(f"  {green('✓')} {msg}")


def check_warn(msg: str) -> None:
    global warn_count
    warn_count += 1
    print(f"  {yellow('⚠')} {msg}")


def check_fail(msg: str) -> None:
    global fail_count
    fail_count += 1
    print(f"  {red('✗')} {msg}")


# ── Check 1: Agent files ───────────────────────────────────────────
def validate_agents() -> None:
    print(f"\n{cyan('📋 Agent Validation')}")

    for dir_name in ("core", "code", "development", "meta"):
        agent_dir = KIT_DIR / "agent" / "subagents" / dir_name
        if not agent_dir.exists():
            continue
        for agent_file in sorted(agent_dir.glob("*.md")):
            name = agent_file.stem
            content = agent_file.read_text(encoding="utf-8")

            if "name:" in content:
                check_pass(f"{name}: has name field")
            else:
                check_fail(f"{name}: missing name field")

            if "mode: subagent" in content:
                check_pass(f"{name}: mode=subagent")
            else:
                check_fail(f"{name}: missing mode field")

            if "description:" in content:
                check_pass(f"{name}: has description")
            else:
                check_fail(f"{name}: missing description")

            if "permission:" in content:
                check_pass(f"{name}: has permissions")
            else:
                check_fail(f"{name}: missing permissions")

            if "critical_rule" in content.lower():
                check_pass(f"{name}: has critical rules")
            else:
                check_warn(f"{name}: no critical rules section")


# ── Check 2: Skill files ───────────────────────────────────────────
def validate_skills() -> None:
    print(f"\n{cyan('📋 Skill Validation')}")

    for skill_dir in sorted((KIT_DIR / "skills").glob("*/")):
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.exists():
            continue
        name = skill_dir.name
        content = skill_file.read_text(encoding="utf-8")

        if f"name: {name}" in content:
            check_pass(f"{name}: name matches")
        else:
            check_fail(f"{name}: name mismatch or missing")

        if 'description: "' in content:
            check_pass(f"{name}: description properly quoted")
        else:
            check_fail(f"{name}: description not quoted (will fail to load)")

        if "## Goal" in content:
            check_pass(f"{name}: has Goal section")
        else:
            check_warn(f"{name}: missing Goal section")

        if "Use This Skill When" in content:
            check_pass(f"{name}: has usage triggers")
        else:
            check_warn(f"{name}: missing 'Use This Skill When'")


# ── Check 3: Context files ─────────────────────────────────────────
def validate_context() -> None:
    print(f"\n{cyan('📋 Context Validation')}")

    ctx_dir = KIT_DIR / "context" / "core" / "standards"
    if not ctx_dir.exists():
        return

    for ctx_file in sorted(ctx_dir.glob("*.md")):
        name = ctx_file.stem
        content = ctx_file.read_text(encoding="utf-8")

        if "Priority:" in content:
            check_pass(f"{name}: has priority")
        else:
            check_warn(f"{name}: missing priority")

        if "Version:" in content:
            check_pass(f"{name}: has version")
        else:
            check_warn(f"{name}: missing version")

        lines = len(content.splitlines())
        if lines < 200:
            check_pass(f"{name}: {lines} lines (good)")
        else:
            check_warn(f"{name}: {lines} lines (consider splitting)")


# ── Check 4: Cross-reference integrity ─────────────────────────────
def validate_cross_refs() -> None:
    print(f"\n{cyan('📋 Cross-Reference Integrity')}")

    manifest = KIT_DIR / "manifest.json"
    if manifest.exists():
        check_pass("manifest.json exists")
        try:
            data = json.loads(manifest.read_text(encoding="utf-8"))

            # Collect all paths from manifest
            paths: list[str] = []
            for category in ("agents", "skills", "context", "runtime", "mcp", "superhuman_skills"):
                section = data.get("inventory", {}).get(category, {})
                items = section if isinstance(section, list) else section.get("items", [])
                for item in items:
                    if isinstance(item, dict) and "path" in item:
                        paths.append(item["path"])

            for path in paths:
                full_path = KIT_DIR / path
                if full_path.exists():
                    check_pass(f"manifest → {path}")
                else:
                    check_warn(f"manifest → {path} NOT FOUND")
        except (json.JSONDecodeError, KeyError) as e:
            check_fail(f"manifest.json parse error: {e}")
    else:
        check_fail("manifest.json missing")


# ── Check 5: Script executability ─────────────────────────────────
def validate_scripts() -> None:
    print(f"\n{cyan('📋 Script Validation')}")

    bin_dir = KIT_DIR / "bin"
    for script_file in sorted(bin_dir.glob("*")):
        if not script_file.is_file() or script_file.name.startswith("."):
            continue
        name = script_file.name

        # Check shebang
        content = script_file.read_text(encoding="utf-8", errors="ignore")
        if content.startswith("#!"):
            check_pass(f"{name}: has shebang")
        else:
            check_fail(f"{name}: missing shebang")

        # Check executability (Unix) or .py/.bat extension (Windows)
        is_exec = os.access(script_file, os.X_OK) if os.name != "nt" else name.endswith((".py", ".bat", ".ps1"))
        if is_exec:
            check_pass(f"{name}: executable")
        else:
            check_warn(f"{name}: not executable")


# ── Main ────────────────────────────────────────────────────────────
def main() -> None:
    args = sys.argv[1:]
    strict = "--strict" in args
    auto_fix = "--fix" in args

    print(f"{cyan('╔═══════════════════════════════════════════════╗')}")
    print(f"{cyan('║  Super-Human Validation Pipeline              ║')}")
    print(f"{cyan('╚═══════════════════════════════════════════════╝')}")

    validate_agents()
    validate_skills()
    validate_context()
    validate_cross_refs()
    validate_scripts()

    # Summary
    print(f"\n{cyan('╔═══════════════════════════════════════════════╗')}")
    print(f"{cyan('║  Results                                       ║')}")
    print(f"{cyan('╚═══════════════════════════════════════════════╝')}")
    print(f"  {green(f'Pass: {pass_count}')}")
    print(f"  {yellow(f'Warn: {warn_count}')}")
    print(f"  {red(f'Fail: {fail_count}')}")
    print()

    if fail_count > 0:
        print(f"{red(f'⚠  {fail_count} failure(s) detected.')}")
        if auto_fix:
            print(f"  Auto-fix mode active — would correct issues.")
        sys.exit(1)
    elif warn_count > 0:
        print(f"{yellow(f'⚠  {warn_count} warning(s). Review suggestions above.')}")
        sys.exit(0)
    else:
        print(f"{green('✅ All checks passed!')}")
        sys.exit(0)


if __name__ == "__main__":
    main()
