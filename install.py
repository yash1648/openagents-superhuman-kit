#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════╗
║  OpenAgents Super-Human Kit — Cross-Platform Installer          ║
║                                                                  ║
║  Merges super-human agents, skills, and context into OpenAgents  ║
║  Control's .opencode/ directory.                                 ║
║                                                                  ║
║  Supports: Linux, macOS, Windows (native + WSL)                  ║
║                                                                  ║
║  Usage:                                                          ║
║    python3 install.py                                            ║
║    OAC_DIR=/custom/path python3 install.py                       ║
║    OAC_DIR=C:\\Users\\me\\.opencode python3 install.py             ║
╚══════════════════════════════════════════════════════════════════╝
"""

import json
import os
import shutil
import stat
import sys
from pathlib import Path
from typing import Optional


# ── Config ──────────────────────────────────────────────────────────
KIT_DIR = Path(__file__).resolve().parent

# Determine OAC_DIR: env var > platform default
_env_oac = os.environ.get("OAC_DIR")
if _env_oac:
    OAC_DIR = Path(_env_oac)
else:
    # Cross-platform default: ~/.opencode
    OAC_DIR = Path.home() / ".opencode"

VERSION = "1.0.0"


# ── Color Helpers (cross-platform) ─────────────────────────────────
def _supports_color() -> bool:
    """Detect if terminal supports ANSI color."""
    if os.name == "nt":
        # Windows 10 build 14393+ supports ANSI via Virtual Terminal Processing
        try:
            import ctypes

            kernel32 = ctypes.windll.kernel32
            return kernel32.GetConsoleMode(kernel32.GetStdHandle(-11), ctypes.byref(ctypes.c_ulong())) != 0
        except Exception:  # noqa: BLE001
            return False
    return hasattr(sys.stderr, "isatty") and sys.stderr.isatty()


_USE_COLOR = _supports_color()


def _c(code: str, text: str) -> str:
    if _USE_COLOR:
        return f"{code}{text}\033[0m"
    return text


def red(text: str) -> str:
    return _c("\033[0;31m", text)


def green(text: str) -> str:
    return _c("\033[0;32m", text)


def yellow(text: str) -> str:
    return _c("\033[1;33m", text)


def cyan(text: str) -> str:
    return _c("\033[0;36m", text)


# ── I/O Helpers ─────────────────────────────────────────────────────
def confirm(prompt: str, default: bool = True) -> bool:
    """Ask user for yes/no confirmation."""
    prompt_str = f"{prompt} [{'Y/n' if default else 'y/N'}] "
    while True:
        try:
            reply = input(prompt_str).strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            return False
        if not reply:
            return default
        if reply in ("y", "yes"):
            return True
        if reply in ("n", "no"):
            return False
        print(f"  Please answer 'y' or 'n'.")


# ── File Operations ─────────────────────────────────────────────────
def make_executable(path: Path) -> None:
    """Make a file executable (cross-platform)."""
    try:
        current = path.stat().st_mode
        path.chmod(current | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    except Exception:  # noqa: BLE001
        pass  # Best-effort on Windows


def copy_file(src: Path, dst: Path, *, executable: bool = False) -> bool:
    """Copy a single file. Returns True on success."""
    try:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        if executable:
            make_executable(dst)
        return True
    except OSError as e:
        print(f"  {red('✗')} {src.name}: {e}")
        return False


def copy_glob(src_dir: Path, pattern: str, dst_dir: Path, *, executable: bool = False) -> int:
    """Copy all files matching glob pattern. Returns count copied."""
    count = 0
    for f in src_dir.glob(pattern):
        if f.is_file():
            dst = dst_dir / f.name
            if copy_file(f, dst, executable=executable):
                count += 1
    return count


# ── Installation Steps ──────────────────────────────────────────────
def step_header(msg: str) -> None:
    print(f"\n{cyan(msg)}")


def install_openagent_core() -> int:
    """Install super-human enabled OpenAgent core."""
    step_header("Installing OpenAgent core (super-human enabled)...")
    count = 0

    src = KIT_DIR / "agent" / "core" / "openagent.md"
    dst = OAC_DIR / "agent" / "core" / "openagent.md"
    if copy_file(src, dst):
        count += 1
        print(f"  {green('✅')} openagent.md (super-human)")

    return count


def install_subagents() -> int:
    """Install all subagents."""
    step_header("Installing subagents...")
    count = 0

    mappings = [
        ("core", "research-agent.md"),
        ("development", "architecture-planner.md"),
        ("development", "api-designer.md"),
        ("code", "performance-auditor.md"),
        ("meta", "decision-agent.md"),
        ("meta", "self-improvement-agent.md"),
    ]

    for category, filename in mappings:
        src = KIT_DIR / "agent" / "subagents" / category / filename
        dst = OAC_DIR / "agent" / "subagents" / category / filename
        if src.exists():
            if copy_file(src, dst):
                count += 1
                print(f"  {green('✅')} {filename}")
        else:
            print(f"  {yellow('⚠')} {filename} (skipped — not found)")

    return count


def install_skills() -> int:
    """Install all skills."""
    step_header("Installing skills...")
    count = 0

    skills = [
        "deep-research",
        "knowledge-graph",
        "architecture-design",
        "agent-orchestration",
        "self-improvement",
    ]
    for skill in skills:
        src = KIT_DIR / "skills" / skill / "SKILL.md"
        dst = OAC_DIR / "skills" / skill / "SKILL.md"
        if copy_file(src, dst):
            count += 1
            print(f"  {green('✅')} {skill}")

    return count


def install_superhuman_skills() -> int:
    """Install all super-human reasoning skills."""
    step_header("Installing super-human reasoning skills...")
    count = 0

    skills = [
        "superhuman-think",
        "superhuman-code",
        "superhuman-debug",
        "superhuman-architect",
        "superhuman-verify",
    ]
    for skill in skills:
        src = KIT_DIR / "skills" / skill / "SKILL.md"
        dst = OAC_DIR / "skills" / skill / "SKILL.md"
        if copy_file(src, dst):
            count += 1
            print(f"  {green('✅')} {skill}")

    return count


def install_context() -> int:
    """Install context standards."""
    step_header("Installing context standards...")
    count = 0

    contexts = [
        "system-design",
        "performance-patterns",
        "research-methodology",
        "memory-system",
        "reinforcement-learning",
    ]
    for ctx in contexts:
        src = KIT_DIR / "context" / "core" / "standards" / f"{ctx}.md"
        dst = OAC_DIR / "context" / "core" / "standards" / f"{ctx}.md"
        if copy_file(src, dst):
            count += 1
            print(f"  {green('✅')} {ctx}.md")

    return count


def install_runtime_tools() -> int:
    """Install runtime tools (bin scripts)."""
    step_header("Installing runtime tools...")
    count = 0

    tools = ["self-heal", "agent-gen", "composer", "memory", "validate", "harness", "orchestrate", "superhuman-health"]

    for tool in tools:
        # Each tool could be .py or (legacy) no-extension bash
        py_src = KIT_DIR / "bin" / f"{tool}.py"
        bare_src = KIT_DIR / "bin" / tool

        # Prefer .py version (our new cross-platform standard)
        if py_src.exists():
            dst = OAC_DIR / "bin" / f"{tool}.py"
            if copy_file(py_src, dst, executable=True):
                count += 1
                print(f"  {green('✅')} {tool}.py")
        elif bare_src.exists():
            dst = OAC_DIR / "bin" / tool
            if copy_file(bare_src, dst, executable=True):
                count += 1
                print(f"  {green('✅')} {tool}")
        else:
            print(f"  {yellow('⚠')} {tool} (skipped — not found)")

    return count


def install_mcp_server() -> int:
    """Install MCP server."""
    step_header("Installing MCP server...")
    count = 0

    mcp_dir = OAC_DIR / "mcp"
    mcp_dir.mkdir(parents=True, exist_ok=True)

    # MCP server
    src = KIT_DIR / "mcp" / "superhuman_server.py"
    dst = mcp_dir / "superhuman_server.py"
    if copy_file(src, dst, executable=True):
        count += 1
        print(f"  {green('✅')} superhuman_server.py")

    # MCP config
    src = KIT_DIR / "mcp" / "superhuman.json"
    dst = mcp_dir / "superhuman.json"
    if copy_file(src, dst):
        count += 1
        print(f"  {green('✅')} superhuman.json")

    # MCP config example
    src = KIT_DIR / "mcp" / "opencode.jsonc.example"
    dst = mcp_dir / "opencode.jsonc.example"
    if copy_file(src, dst):
        count += 1
        print(f"  {green('✅')} opencode.jsonc.example")

    return count


def install_commands() -> int:
    """Install workflow commands."""
    step_header("Installing workflow commands...")
    count = 0

    commands = ["superheal", "upgrade-self", "compose"]
    for cmd in commands:
        src = KIT_DIR / "commands" / f"{cmd}.md"
        dst = OAC_DIR / "command" / f"{cmd}.md"
        if copy_file(src, dst):
            count += 1
            print(f"  {green('✅')} {cmd}")

    return count


# ── Verification ────────────────────────────────────────────────────
def verify_installation() -> int:
    """Verify all installed components exist. Returns count of missing files."""
    step_header("Verifying installation...")
    missing = 0

    checks: list[tuple[str, Path, str]] = [
        # Agents
        ("Subagents", OAC_DIR / "agent/core/openagent.md", "OpenAgent (super-human)"),
        ("Subagents", OAC_DIR / "agent/subagents/core/research-agent.md", "ResearchAgent"),
        ("Subagents", OAC_DIR / "agent/subagents/development/architecture-planner.md", "ArchitecturePlanner"),
        ("Subagents", OAC_DIR / "agent/subagents/development/api-designer.md", "APIDesigner"),
        ("Subagents", OAC_DIR / "agent/subagents/code/performance-auditor.md", "PerformanceAuditor"),
        ("Subagents", OAC_DIR / "agent/subagents/meta/decision-agent.md", "DecisionAgent (meta-orchestrator)"),
        ("Subagents", OAC_DIR / "agent/subagents/meta/self-improvement-agent.md", "SelfImprovementAgent"),
        # Skills
        ("Skills", OAC_DIR / "skills/deep-research/SKILL.md", "deep-research"),
        ("Skills", OAC_DIR / "skills/knowledge-graph/SKILL.md", "knowledge-graph"),
        ("Skills", OAC_DIR / "skills/architecture-design/SKILL.md", "architecture-design"),
        ("Skills", OAC_DIR / "skills/agent-orchestration/SKILL.md", "agent-orchestration"),
        ("Skills", OAC_DIR / "skills/self-improvement/SKILL.md", "self-improvement"),
        # Super-human skills
        ("Super-Human Skills", OAC_DIR / "skills/superhuman-think/SKILL.md", "superhuman-think"),
        ("Super-Human Skills", OAC_DIR / "skills/superhuman-code/SKILL.md", "superhuman-code"),
        ("Super-Human Skills", OAC_DIR / "skills/superhuman-debug/SKILL.md", "superhuman-debug"),
        ("Super-Human Skills", OAC_DIR / "skills/superhuman-architect/SKILL.md", "superhuman-architect"),
        ("Super-Human Skills", OAC_DIR / "skills/superhuman-verify/SKILL.md", "superhuman-verify"),
        # MCP
        ("MCP Runtime", OAC_DIR / "mcp/superhuman_server.py", "MCP server (superhuman)"),
        ("MCP Runtime", OAC_DIR / "mcp/superhuman.json", "MCP config (superhuman)"),
        ("MCP Runtime", OAC_DIR / "mcp/opencode.jsonc.example", "MCP config example"),
        ("MCP Runtime", OAC_DIR / "bin/harness", "harness"),
        ("MCP Runtime", OAC_DIR / "bin/orchestrate", "orchestrate"),
        ("MCP Runtime", OAC_DIR / "bin/superhuman-health", "superhuman-health"),
        # Context
        ("Context", OAC_DIR / "context/core/standards/system-design.md", "system-design"),
        ("Context", OAC_DIR / "context/core/standards/performance-patterns.md", "performance-patterns"),
        ("Context", OAC_DIR / "context/core/standards/research-methodology.md", "research-methodology"),
        ("Context", OAC_DIR / "context/core/standards/memory-system.md", "memory-system"),
        ("Context", OAC_DIR / "context/core/standards/reinforcement-learning.md", "reinforcement-learning"),
        # Runtime tools
        ("Runtime Tools", OAC_DIR / "bin/self-heal", "self-heal"),
        ("Runtime Tools", OAC_DIR / "bin/agent-gen", "agent-gen"),
        ("Runtime Tools", OAC_DIR / "bin/composer", "composer"),
        ("Runtime Tools", OAC_DIR / "bin/memory", "memory"),
        ("Runtime Tools", OAC_DIR / "bin/validate", "validate"),
        ("Runtime Tools", OAC_DIR / "command/superheal.md", "superheal (command)"),
        ("Runtime Tools", OAC_DIR / "command/upgrade-self.md", "upgrade-self (command)"),
        ("Runtime Tools", OAC_DIR / "command/compose.md", "compose (command)"),
    ]

    last_category = ""
    for category, path, label in checks:
        if category != last_category:
            print(f"  {yellow(category)}:")
            last_category = category
        # Also check for .py variants
        if path.exists():
            print(f"  {green('✓')} {label}")
        elif path.with_suffix(".py").exists():
            print(f"  {green('✓')} {label} (Python)")
        else:
            print(f"  {red('✗')} {label} (missing)")
            missing += 1

    return missing


# ── Summary ─────────────────────────────────────────────────────────
def print_header() -> None:
    print(f"{cyan('╔══════════════════════════════════════════════════╗')}")
    print(f"{cyan('║   OpenAgents Super-Human Kit Installer          ║')}")
    print(f"{cyan('╚══════════════════════════════════════════════════╝')}")
    print()


def print_footer(total: int, missing: int) -> None:
    print()
    if missing == 0:
        print(f"{green('╔══════════════════════════════════════════════════╗')}")
        print(f"{green('║   ✅ Installation Complete!                      ║')}")
        print(f"{green(f'║   {total} components installed successfully.          ║')}")
        print(f"{green('╚══════════════════════════════════════════════════╝')}")
        print()
        print("  Next steps:")
        print(f"  1. Update your {cyan('agent-metadata.json')} (see manifest.json)")
        print("  2. Reload your OAC configuration")
        print(f'  3. Try: {cyan('"Research best practices for my stack"')}')
        print()
        print(f"  Need help? Run: {cyan('cat manifest.json')}")
        print()
        print(f"  {yellow('Cross-Platform Notes:')}")
        print(f"  • On Windows, use: python3 {OAC_DIR / 'bin' / 'harness.py'} plan ...")
        print(f"  • MCP server: python3 {OAC_DIR / 'mcp' / 'superhuman_server.py'}")
        print(f"  • See README.md for full cross-platform usage")
    else:
        print(f"  {red(f'⚠  {missing} component(s) missing. Check paths above.')}")
        sys.exit(1)


# ── Main ────────────────────────────────────────────────────────────
def main() -> None:
    print_header()

    # Validate OAC_DIR
    if not OAC_DIR.exists():
        print(f"  {yellow(f'⚠ OAC directory not found at {OAC_DIR}')}")
        print(f"  Set OAC_DIR env var to your .opencode path.")
        print(f"  Usage: OAC_DIR=/path/to/.opencode python3 install.py")
        print(f"  On Windows: OAC_DIR=C:\\Users\\me\\.opencode python3 install.py")
        sys.exit(1)

    print(f"  {green('✓')} OAC detected at: {OAC_DIR}")
    print()

    # Show what will be installed
    print(f"  This will install into: {cyan(str(OAC_DIR))}")
    print(f"    • {cyan('6')} new subagents")
    print(f"    • {cyan('5')} new skills (original)")
    print(f"    • {cyan('5')} new super-human skills")
    print(f"    • {cyan('5')} new context standards")
    print(f"    • {cyan('2')} meta-orchestrators")
    print(f"    • {cyan('1')} MCP server (6 runtime tools)")
    print(f"    • {cyan('2')} runtime harnesses + health dashboard")
    print()
    print(f"    Platform: {cyan(sys.platform)}")
    print()

    # Confirm
    if not confirm(f"{yellow('Continue?')}"):
        print(f"  {red('Aborted.')}")
        sys.exit(0)

    # Execute installation steps
    total = 0
    total += install_openagent_core()
    total += install_subagents()
    total += install_skills()
    total += install_superhuman_skills()
    total += install_context()
    total += install_runtime_tools()
    total += install_mcp_server()
    total += install_commands()

    # Verify
    missing = verify_installation()
    print_footer(total, missing)


if __name__ == "__main__":
    main()
