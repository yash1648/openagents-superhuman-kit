#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════╗
║  Super-Human Self-Healing Engine                                ║
║                                                                  ║
║  Watches execution logs, detects failures, auto-fixes agents,   ║
║  skills, and context files.                                     ║
║  Cross-platform: works on Linux, macOS, Windows.                ║
║                                                                  ║
║  Usage: python3 bin/self_heal.py [--scan|--fix|--watch]          ║
╚══════════════════════════════════════════════════════════════════╝
"""

import json
import os
import re
import sys
import time
from pathlib import Path
from datetime import datetime, timezone

KIT_DIR = Path(__file__).resolve().parent.parent
MEMORY_DIR = KIT_DIR / ".tmp" / "memory"
EXEC_LOGS_DIR = MEMORY_DIR / "execution-logs"
IMPROVEMENTS_DIR = MEMORY_DIR / "improvements"
OAC_DIR = Path(os.environ.get("OAC_DIR", str(Path.home() / ".opencode")))

for d in (MEMORY_DIR, EXEC_LOGS_DIR, IMPROVEMENTS_DIR):
    d.mkdir(parents=True, exist_ok=True)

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


# ── Failure Pattern Definitions ────────────────────────────────────
FAILURE_PATTERNS = {
    "missing_context": {
        "keywords": ["missing context", "context not found", "no context for"],
        "description": "Missing context reference",
    },
    "permission_error": {
        "keywords": ["permission denied", "not allowed", "cannot use tool"],
        "description": "Permission error for tool",
    },
    "missing_agent": {
        "keywords": ["agent.*not found", "no agent for", "missing agent"],
        "description": "Agent file not found",
    },
    "skill_loading": {
        "keywords": ["skill not loading", "failed to load skill", "skill error"],
        "description": "Skill loading failure",
    },
    "missing_dependency": {
        "keywords": ["missing dependency", "dependency not found", "no dependency"],
        "description": "Missing dependency reference",
    },
}


# ── Scanning ───────────────────────────────────────────────────────
def scan_logs() -> int:
    """Scan execution logs for failure patterns. Returns count of failures."""
    print(f"{cyan('🔍 Scanning execution logs for failure patterns...')}")
    failures = 0

    log_files = list(EXEC_LOGS_DIR.glob("*.md"))
    if not log_files:
        print(f"  {yellow('No execution logs found.')}")
        return 0

    for log_file in sorted(log_files):
        name = log_file.stem
        content = log_file.read_text(encoding="utf-8", errors="ignore")
        lower_content = content.lower()

        found_patterns = []
        for pattern_name, pattern_info in FAILURE_PATTERNS.items():
            for keyword in pattern_info["keywords"]:
                if re.search(keyword, lower_content):
                    found_patterns.append(pattern_info["description"])
                    break

        if found_patterns:
            print(f"  {red('✗')} {name}: Failure detected ({'; '.join(found_patterns)})")

            # Extract root cause
            cause_lines = []
            for line in content.splitlines():
                if any(w in line.lower() for w in ["cause", "reason", "because", "missing", "error"]):
                    cause_lines.append(line.strip())
            if cause_lines:
                cause = "; ".join(cause_lines[:3])
                print(f"    Root cause: {yellow(cause)}")

            failures += 1
        else:
            print(f"  {green('✓')} {name}: Clean")

    print()
    if failures > 0:
        print(f"{red(f'⚠  {failures} failure(s) detected. Run --fix to auto-repair.')}")
    else:
        print(f"{green('✅ No failures found.')}")

    return failures


# ── Auto-Fix ───────────────────────────────────────────────────────
def auto_fix() -> int:
    """Auto-fix common failure patterns. Returns count of fixes applied."""
    print(f"{cyan('🔧 Running self-healing fixes...')}")
    fixed = 0

    for log_file in EXEC_LOGS_DIR.glob("*.md"):
        name = log_file.stem
        content = log_file.read_text(encoding="utf-8", errors="ignore")
        lower_content = content.lower()

        # Pattern 1: Missing context → create context stub
        if any(kw in lower_content for kw in FAILURE_PATTERNS["missing_context"]["keywords"]):
            # Try to extract the context name
            for line in content.splitlines():
                match = re.search(r"missing.*context[:\s]+(\S+)", line, re.IGNORECASE) or \
                        re.search(r"context[:\s]+(\S+).*not found", line, re.IGNORECASE)
                if match:
                    ctx_name = match.group(1).strip().strip('"').strip("'")
                    ctx_file = OAC_DIR / "context" / "core" / "standards" / f"{ctx_name}.md"
                    if not ctx_file.exists():
                        print(f"  {yellow(f'⚡ Creating missing context: {ctx_name}')}")
                        ctx_file.parent.mkdir(parents=True, exist_ok=True)
                        ctx_file.write_text(
                            f"<!-- Context: standards/{ctx_name} | Priority: generated | "
                            f"Version: 1.0 | Updated: {datetime.now().strftime('%Y-%m-%d')} -->\n"
                            f"\n"
                            f"# {ctx_name} Standards\n\n"
                            f"**Auto-generated by self-heal engine.**\n\n"
                            f"## Purpose\n"
                            f"{{Add description of this standard}}\n\n"
                            f"## Guidelines\n"
                            f"- {{Add guidelines here}}\n\n"
                            f"## Quick Reference\n"
                            f"{{Add reference here}}\n",
                            encoding="utf-8",
                        )
                        fixed += 1
                    break

        # Pattern 2: Permission error → update agent permissions
        if any(kw in lower_content for kw in FAILURE_PATTERNS["permission_error"]["keywords"]):
            agent_match = re.search(r"agent:\s*(\S+)", content, re.IGNORECASE)
            tool_match = re.search(r"(?:tool|command):\s*(\S+)", content, re.IGNORECASE)
            if agent_match and tool_match:
                agent_name = agent_match.group(1)
                tool_name = tool_match.group(1)
                agent_file = OAC_DIR / "agent" / f"{agent_name}.md"

                if not agent_file.exists():
                    # Search recursively
                    for found_agent in OAC_DIR.glob(f"agent/**/{agent_name}.md"):
                        agent_file = found_agent
                        break

                if agent_file.exists():
                    agent_content = agent_file.read_text(encoding="utf-8")
                    if tool_name not in agent_content:
                        print(f"  {yellow(f'⚡ Updating permissions for {agent_name} to allow {tool_name}')}")
                        # Add after the bash: line in permission block
                        agent_content = agent_content.replace(
                            "  bash:",
                            f"  bash:\n    \"{tool_name}\": \"allow\"",
                        )
                        agent_file.write_text(agent_content, encoding="utf-8")
                        fixed += 1

        # Pattern 3: Missing agent → generate stub
        if any(kw in lower_content for kw in FAILURE_PATTERNS["missing_agent"]["keywords"]):
            agent_match = re.search(r"agent[:\s]+['\"]?(\w+)['\"]?", content, re.IGNORECASE)
            if agent_match:
                missing_agent = agent_match.group(1)
                print(f"  {yellow(f'⚡ Generating missing agent: {missing_agent}')}")
                try:
                    # Run agent-gen as subprocess
                    import subprocess
                    agent_gen = KIT_DIR / "bin" / "agent_gen.py"
                    if agent_gen.exists():
                        result = subprocess.run(
                            [sys.executable, str(agent_gen), missing_agent, "code"],
                            capture_output=True, text=True, timeout=30,
                        )
                        if result.returncode == 0:
                            fixed += 1
                        else:
                            print(f"    {yellow(f'agent-gen failed: {result.stderr.strip()}')}")
                except Exception as e:  # noqa: BLE001
                    print(f"    {yellow(f'agent-gen error: {e}')}")

    if fixed > 0:
        print(f"{green(f'✅ Applied {fixed} fix(es).')}")
        # Log the improvement
        imp_file = IMPROVEMENTS_DIR / f"heal-{datetime.now().strftime('%Y%m%d-%H%M%S')}.json"
        imp_data = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "type": "self-heal",
            "fixes_applied": fixed,
            "engine": "self_heal.py",
            "verified": False,
        }
        imp_file.write_text(json.dumps(imp_data, indent=2), encoding="utf-8")
        print(f"  Logged: {imp_file}")
    else:
        print(f"{green('✅ No fixes needed.')}")

    return fixed


# ── Watch mode ─────────────────────────────────────────────────────
def watch_mode() -> None:
    """Continuously monitor for failures."""
    print(f"{cyan('👀 Watching for failures (Ctrl+C to stop)...')}")
    try:
        while True:
            # Clear screen cross-platform
            if os.name == "nt":
                os.system("cls")
            else:
                os.system("clear")

            print(f"{cyan('╔════════════════════════════════════════╗')}")
            print(f"{cyan('║  Self-Heal Watch Mode                   ║')}")
            now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"{cyan(f'║  {now_str}             ║')}")
            print(f"{cyan('╚════════════════════════════════════════╝')}")
            print()

            failures = scan_logs()
            if failures > 0:
                auto_fix()

            time.sleep(30)
    except KeyboardInterrupt:
        print("\nStopped.")


# ── Main ───────────────────────────────────────────────────────────
def main() -> None:
    args = sys.argv[1:]

    if not args:
        print(f"Usage: python3 {sys.argv[0]} [option]")
        print()
        print("Options:")
        print("  --scan, -s    Scan logs for failures (dry-run)")
        print("  --fix, -f     Scan and auto-fix failures")
        print("  --watch, -w   Continuous monitoring mode")
        print()
        scan_logs()
        return

    option = args[0]

    if option in ("--scan", "-s"):
        scan_logs()
    elif option in ("--fix", "-f"):
        failures = scan_logs()
        if failures > 0:
            auto_fix()
    elif option in ("--watch", "-w"):
        watch_mode()
    else:
        print(f"{red(f'Unknown option: {option}')}")
        sys.exit(1)


if __name__ == "__main__":
    main()
