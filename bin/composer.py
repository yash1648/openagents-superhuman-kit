#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════╗
║  Super-Human Workflow Composer                                  ║
║                                                                  ║
║  Reads composition plans and chains agents programmatically.    ║
║  Cross-platform: works on Linux, macOS, Windows.                ║
║                                                                  ║
║  Usage: python3 bin/composer.py <plan-file> [--dry-run]          ║
║         python3 bin/composer.py <plan-file> [--validate]         ║
║         python3 bin/composer.py --status                          ║
╚══════════════════════════════════════════════════════════════════╝
"""

import json
import os
import re
import sys
from pathlib import Path
from datetime import datetime, timezone

KIT_DIR = Path(__file__).resolve().parent.parent
MEMORY_DIR = KIT_DIR / ".tmp" / "memory"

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


# ── Plan validation ────────────────────────────────────────────────
def validate_plan(plan: dict, plan_path: Path) -> bool:
    """Validate a composition plan structure. Returns True if valid."""
    print(f"{cyan('🔍 Validating composition plan...')}")
    errors = 0

    if "task" not in plan:
        print(f"  {red('✗')} Missing 'task' field")
        errors += 1

    has_chain = "chain" in plan
    has_parallel = "parallel" in plan

    if has_chain:
        print(f"  {green('✓')} Sequential chain defined")
    if has_parallel:
        print(f"  {green('✓')} Parallel execution defined")
    if not has_chain and not has_parallel:
        print(f"  {red('✗')} Plan must have 'chain' or 'parallel' array")
        errors += 1

    # Check agent references
    if has_chain:
        for i, step in enumerate(plan["chain"]):
            agent_name = step.get("agent", "")
            if agent_name:
                # Search in OAC_DIR and KIT_DIR
                found = False
                for base in (
                    Path(os.environ.get("OAC_DIR", str(Path.home() / ".opencode"))),
                    KIT_DIR,
                ):
                    agent_path = base / "agent"
                    for match in agent_path.rglob(f"{agent_name}.md"):
                        if match.exists():
                            print(f"  {green('✓')} Agent {agent_name!r} found at {match}")
                            found = True
                            break
                    if found:
                        break
                if not found:
                    print(f"  {yellow('⚠')} Agent {agent_name!r} not found locally (will try runtime discovery)")

    if errors > 0:
        print(f"{red(f'⚠  {errors} validation error(s)')}")
        return False

    print(f"{green('✅ Plan valid')}")
    return True


# ── Dry run ────────────────────────────────────────────────────────
def dry_run(plan: dict) -> None:
    """Display the composition plan without executing."""
    print(f"{cyan('📋 Composition Plan:')}")
    print()
    print(f"  Task: {yellow(plan.get('task', 'Unknown task'))}")
    print()

    if "chain" in plan:
        print(f"  {cyan('Sequential Chain:')}")
        for i, step in enumerate(plan["chain"], 1):
            agent = step.get("agent", "Unknown")
            desc = step.get("description", "Execute step")
            print(f"    {i}. {green(agent)}: {desc}")
        print()

    if "parallel" in plan:
        print(f"  {cyan('Parallel Batches:')}")
        for batch in plan["parallel"]:
            agents = batch.get("agents", [])
            print(f"    ║ {green(str(agents))}")
        print()


# ── Execute plan ──────────────────────────────────────────────────
def execute_plan(plan: dict) -> None:
    """Log and dispatch the composition plan."""
    task = plan.get("task", "Unknown")
    print(f"{cyan(f'🚀 Executing composition: {task}')}")
    print()

    compositions_dir = MEMORY_DIR / "compositions"
    compositions_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    log_file = compositions_dir / f"{timestamp}-composition.md"

    with open(log_file, "w", encoding="utf-8") as f:
        f.write("# Composition Execution Log\n")
        f.write(f"**Task**: {task}\n")
        f.write(f"**Started**: {datetime.now(timezone.utc).isoformat()}\n")
        f.write("\n## Chain\n")

    chain = plan.get("chain", [])
    if chain:
        for i, step in enumerate(chain, 1):
            agent = step.get("agent", "Unknown")
            desc = step.get("description", f"Step {i}")
            print(f"  {cyan(f'[{i}/{len(chain)}]')} {green(agent)}: {desc}")

            with open(log_file, "a", encoding="utf-8") as f:
                f.write(f"\n### Step {i}: {agent}\n")
                f.write(f"- **Description**: {desc}\n")
                f.write(f"- **Started**: {datetime.now(timezone.utc).isoformat()}\n")
                f.write("- **Status**: delegated\n")
    else:
        print(f"  {yellow('No sequential chain to execute.')}")

    if "parallel" in plan:
        print()
        print(f"  {cyan('⚡ Parallel batch detected (not yet automated — delegate manually)')}")
        with open(log_file, "a", encoding="utf-8") as f:
            f.write("\n## Parallel Batch (manual)\n")
            json.dump(plan["parallel"], f, indent=2)
            f.write("\n")

    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"\n**Completed**: {datetime.now(timezone.utc).isoformat()}\n")
        f.write("**Status**: in_progress\n")

    print()
    print(f"{green('✅ Composition plan dispatched')}")
    print(f"   Log: {log_file}")
    print()
    print(f"{cyan('📋 To execute next step, delegate to each agent with context:')}")
    print("   task(subagent_type=\"{Agent}\", ...)")


# ── Status ─────────────────────────────────────────────────────────
def show_status() -> None:
    """Show previous compositions."""
    compositions_dir = MEMORY_DIR / "compositions"
    if compositions_dir.exists():
        print(f"{cyan('📋 Previous compositions:')}")
        for f in sorted(compositions_dir.glob("*.md"), reverse=True):
            print(f"  {f.stem}")
    else:
        print(f"{yellow('No previous compositions')}")


# ── Main ───────────────────────────────────────────────────────────
def main() -> None:
    if len(sys.argv) < 2:
        print(f"Usage: python3 {sys.argv[0]} <plan-file> [options]")
        print()
        print("Options:")
        print("  --dry-run    Show what would execute without running")
        print("  --validate   Only validate the plan structure")
        print("  --status     Show status of previous compositions")
        print()
        print("Plan format (JSON):")
        print('  {"task": "...", "chain": [{"agent": "A", "description": "..."}], "parallel": [...]}')
        sys.exit(1)

    arg = sys.argv[1]

    if arg == "--status":
        show_status()
        return

    plan_path = Path(arg)
    if not plan_path.exists():
        print(f"{red(f'Plan file not found: {plan_path}')}")
        sys.exit(1)

    try:
        plan = json.loads(plan_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"{red(f'Invalid JSON in plan file: {e}')}")
        sys.exit(1)

    option = sys.argv[2] if len(sys.argv) > 2 else ""

    if option == "--validate":
        valid = validate_plan(plan, plan_path)
        sys.exit(0 if valid else 1)
    elif option == "--dry-run":
        validate_plan(plan, plan_path)
        print()
        dry_run(plan)
    else:
        valid = validate_plan(plan, plan_path)
        print()
        dry_run(plan)
        print()
        try:
            reply = input(f"{yellow('Execute this plan? [y/N]')} ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            reply = "n"
        if reply in ("y", "yes"):
            execute_plan(plan)
        else:
            print(f"{yellow('Plan execution skipped')}")


if __name__ == "__main__":
    main()
