#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════╗
║  Super-Human Cross-Session Memory Store                         ║
║                                                                  ║
║  Stores, queries, and manages persistent learnings.             ║
║  Cross-platform: works on Linux, macOS, Windows.                ║
║                                                                  ║
║  Usage: python3 bin/memory.py <command> [args...]                ║
║                                                                  ║
║  Commands:                                                       ║
║    store <key> <value>    Store a key-value learning            ║
║    get <key>              Retrieve a value by key               ║
║    query <term>           Search memory for term                ║
║    log <file>             Store an execution log                ║
║    pattern <name> <desc>  Save a reusable pattern              ║
║    recent [N]             Show N most recent memories           ║
║    stats                  Show memory statistics                ║
║    search <term>          Full-text search across all memory    ║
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
PATTERNS_DIR = MEMORY_DIR / "patterns"
DECISIONS_DIR = MEMORY_DIR / "decisions"
EXEC_LOGS_DIR = MEMORY_DIR / "execution-logs"
IMPROVEMENTS_DIR = MEMORY_DIR / "improvements"

# Ensure directories exist
for d in (MEMORY_DIR, PATTERNS_DIR, DECISIONS_DIR, EXEC_LOGS_DIR, IMPROVEMENTS_DIR):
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


def print_help() -> None:
    print(f"Usage: python3 {sys.argv[0]} <command> [args]")
    print()
    print("Commands:")
    print("  store <key> <value>     Store a key-value learning")
    print("  get <key>               Retrieve a value by key")
    print("  query <term>            Search memory for term")
    print("  log <file>              Store an execution log")
    print("  pattern <name> <desc>   Save a reusable pattern")
    print("  recent [N]              Show N most recent memories (default 10)")
    print("  stats                   Show memory statistics")
    print("  search <term>           Full-text search across all memory")


# ── Commands ───────────────────────────────────────────────────────

def cmd_store(key: str, value: str) -> None:
    """Store a key-value pair."""
    kv_file = MEMORY_DIR / "kv-store.jsonl"
    entry = json.dumps({
        "key": key,
        "value": value,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    })
    with open(kv_file, "a", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(f"{green('✅')} Stored: {key} = {value}")


def cmd_get(key: str) -> None:
    """Retrieve a value by key."""
    kv_file = MEMORY_DIR / "kv-store.jsonl"
    if not kv_file.exists():
        print(f"{yellow('No memory store found')}")
        return

    with open(kv_file, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                entry = json.loads(line)
                if entry.get("key") == key:
                    print(entry.get("value", ""))
                    return
            except json.JSONDecodeError:
                continue

    print(f"{yellow(f'Key not found: {key}')}")


def cmd_query(term: str) -> None:
    """Search memory for a term."""
    found = 0

    # Search kv-store
    kv_file = MEMORY_DIR / "kv-store.jsonl"
    if kv_file.exists():
        with open(kv_file, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    entry = json.loads(line)
                    if term.lower() in entry.get("key", "").lower() or \
                       term.lower() in entry.get("value", "").lower():
                        print(f"  {green('📌')} {entry['key']}: {entry['value'][:100]}")
                        found += 1
                except json.JSONDecodeError:
                    continue

    # Search execution logs
    if EXEC_LOGS_DIR.exists():
        for log_file in EXEC_LOGS_DIR.glob("*.md"):
            try:
                content = log_file.read_text(encoding="utf-8")
                if term.lower() in content.lower():
                    print(f"  {cyan('📋')} Execution log: {log_file.stem}")
                    found += 1
            except OSError:
                continue

    # Search patterns
    if PATTERNS_DIR.exists():
        for pf in PATTERNS_DIR.glob("*.md"):
            try:
                content = pf.read_text(encoding="utf-8")
                if term.lower() in content.lower():
                    print(f"  {yellow('🔧')} Pattern: {pf.stem}")
                    found += 1
            except OSError:
                continue

    if found == 0:
        print(f"{yellow(f'No results for: {term}')}")
    else:
        print(f"{green(f'Found {found} result(s)')}")


def cmd_log(file_path: str) -> None:
    """Store an execution log."""
    src = Path(file_path)
    if not src.exists():
        print(f"{red(f'File not found: {file_path}')}")
        sys.exit(1)

    dst = EXEC_LOGS_DIR / src.name
    try:
        import shutil
        shutil.copy2(src, dst)
        print(f"{green('✅')} Log stored: {dst}")
    except OSError as e:
        print(f"{red(f'Error: {e}')}")
        sys.exit(1)


def cmd_pattern(name: str, description: str) -> None:
    """Save a reusable pattern."""
    pf = PATTERNS_DIR / f"{name}.md"
    if pf.exists():
        try:
            reply = input(f"{yellow(f'⚠ Pattern {name!r} already exists. Overwrite? [y/N]')} ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            reply = "n"
        if reply not in ("y", "yes"):
            print("  Skipped")
            return

    content = f"""# Pattern: {name}

**Created**: {datetime.now().strftime("%Y-%m-%d")}
**Description**: {description}

## Problem
{{What problem does this solve?}}

## Solution
{{The approach that works.}}

## When to Use
- {{Conditions}}

## When NOT to Use
- {{Anti-conditions}}
"""
    pf.write_text(content, encoding="utf-8")
    print(f"{green('✅')} Pattern saved: {pf}")


def cmd_recent(n: int = 10) -> None:
    """Show N most recent memories."""
    print(f"{cyan(f'📋 Recent {n} memories:')}")
    print()

    # Recent patterns
    if PATTERNS_DIR.exists():
        print(f"{yellow('Patterns:')}")
        pattern_files = sorted(PATTERNS_DIR.glob("*.md"), key=lambda p: p.stat().st_mtime, reverse=True)[:n]
        for pf in pattern_files:
            mtime = datetime.fromtimestamp(pf.stat().st_mtime).strftime("%Y-%m-%d")
            print(f"  {pf.stem} ({mtime})")
        print()

    # Recent execution logs
    if EXEC_LOGS_DIR.exists():
        print(f"{yellow('Execution Logs:')}")
        log_files = sorted(EXEC_LOGS_DIR.glob("*.md"), key=lambda p: p.stat().st_mtime, reverse=True)[:n]
        for lf in log_files:
            print(f"  {lf.stem}")
        print()

    # Recent improvements
    if IMPROVEMENTS_DIR.exists():
        print(f"{yellow('Improvements:')}")
        imp_files = sorted(IMPROVEMENTS_DIR.glob("*.json"), key=lambda p: p.stat().st_mtime, reverse=True)[:n]
        for imp in imp_files:
            print(f"  {imp.stem}")


def cmd_stats() -> None:
    """Show memory statistics."""
    print(f"{cyan('📊 Memory Statistics')}")
    print()

    kv_count = 0
    kv_file = MEMORY_DIR / "kv-store.jsonl"
    if kv_file.exists():
        with open(kv_file) as f:
            kv_count = sum(1 for line in f if line.strip())

    log_count = len(list(EXEC_LOGS_DIR.glob("*.md"))) if EXEC_LOGS_DIR.exists() else 0
    pattern_count = len(list(PATTERNS_DIR.glob("*.md"))) if PATTERNS_DIR.exists() else 0
    imp_count = len(list(IMPROVEMENTS_DIR.glob("*.json"))) if IMPROVEMENTS_DIR.exists() else 0

    print(f"  Key-value stores: {kv_count}")
    print(f"  Execution logs: {log_count}")
    print(f"  Patterns: {pattern_count}")
    print(f"  Improvements: {imp_count}")
    total = kv_count + log_count + pattern_count + imp_count
    print(f"  {cyan(f'Total memories: {total}')}")


def cmd_search(term: str) -> None:
    """Full-text search across all memory."""
    print(f"{cyan(f'🔍 Full-text search for: {term}')}")
    print()

    results: list[tuple[int, str]] = []

    for f in MEMORY_DIR.rglob("*"):
        if not f.is_file():
            continue
        try:
            content = f.read_text(encoding="utf-8", errors="ignore")
            count = content.lower().count(term.lower())
            if count > 0:
                rel = f.relative_to(MEMORY_DIR)
                results.append((count, str(rel)))
        except OSError:
            continue

    results.sort(key=lambda x: x[0], reverse=True)
    for count, rel in results[:20]:
        print(f"  {green(f'{count}x')} {rel}")


# ── Main ───────────────────────────────────────────────────────────
def main() -> None:
    if len(sys.argv) < 2:
        print_help()
        sys.exit(1)

    command = sys.argv[1]
    args = sys.argv[2:]

    if command == "store":
        if len(args) < 2:
            print("Usage: python3 memory.py store <key> <value>")
            sys.exit(1)
        cmd_store(args[0], " ".join(args[1:]))
    elif command == "get":
        if len(args) < 1:
            print("Usage: python3 memory.py get <key>")
            sys.exit(1)
        cmd_get(args[0])
    elif command == "query":
        if len(args) < 1:
            print("Usage: python3 memory.py query <term>")
            sys.exit(1)
        cmd_query(args[0])
    elif command == "log":
        if len(args) < 1:
            print("Usage: python3 memory.py log <file>")
            sys.exit(1)
        cmd_log(args[0])
    elif command == "pattern":
        if len(args) < 2:
            print("Usage: python3 memory.py pattern <name> <description>")
            sys.exit(1)
        cmd_pattern(args[0], " ".join(args[1:]))
    elif command == "recent":
        n = int(args[0]) if args else 10
        cmd_recent(n)
    elif command == "stats":
        cmd_stats()
    elif command == "search":
        if len(args) < 1:
            print("Usage: python3 memory.py search <term>")
            sys.exit(1)
        cmd_search(args[0])
    else:
        print(f"{red(f'Unknown command: {command}')}")
        print()
        print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
