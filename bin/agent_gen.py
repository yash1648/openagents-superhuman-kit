#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════╗
║  Super-Human Agent Generator                                    ║
║                                                                  ║
║  Dynamically generates specialist agents from templates.        ║
║  Cross-platform: works on Linux, macOS, Windows.                ║
║                                                                  ║
║  Usage: python3 bin/agent_gen.py <name> <category> [--force]     ║
║                                                                  ║
║  Categories: core, code, development, meta                       ║
║  Example: python3 bin/agent_gen.py SecurityAuditor code          ║
╚══════════════════════════════════════════════════════════════════╝
"""

import json
import os
import re
import sys
from pathlib import Path
from datetime import datetime

KIT_DIR = Path(__file__).resolve().parent.parent
OAC_DIR = Path(os.environ.get("OAC_DIR", str(Path.home() / ".opencode")))

VALID_CATEGORIES = ("core", "code", "development", "meta")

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


def to_kebab(name: str) -> str:
    """Convert PascalCase to kebab-case."""
    s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1-\2", name)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", s1).lower()


AGENT_TEMPLATE = """---
name: {name}
description: "Auto-generated specialist agent: {name} for {category} tasks"
mode: subagent
temperature: 0.1
permission:
  bash:
    "*": "deny"
  edit:
    "**/*": "deny"
  write:
    "**/*": "deny"
  task:
    "*": "deny"
    contextscout: "allow"
    externalscout: "allow"
  skill:
    "*": "deny"
---

# {name}

> **Mission**: Auto-generated specialist agent for {category} operations.

<critical_rules priority="absolute" enforcement="strict">
  <rule id="context_first">
    ALWAYS call ContextScout BEFORE executing. Load project standards first.
  </rule>
  <rule id="read_only">
    Read-only by default. Report findings — do not modify without approval.
  </rule>
</critical_rules>

## Workflow

### Phase 1: Context Loading
1. Call ContextScout to discover relevant standards
2. Load context files from recommendations
3. Understand project conventions

### Phase 2: Analysis
{{Define what this agent analyzes}}

### Phase 3: Execution
{{Define what this agent does}}

### Phase 4: Reporting
Report findings with clear actionable output.

## Output Format

```markdown
## {name} Report

**Task**: {{what was analyzed}}
**Findings**: {{key discoveries}}
**Recommendations**: {{actionable next steps}}
```

## Principles

- Context first, execution second
- Read-only by default
- Clear, actionable output
- No assumptions — verify everything
"""

MANIFEST_STUB = """{{
  "id": "{kebab}",
  "name": "{name}",
  "category": "subagents/{category}",
  "type": "subagent",
  "version": "1.0.0",
  "author": "generated",
  "tags": ["{category}", "generated"],
  "dependencies": []
}}
"""


def main() -> None:
    if len(sys.argv) < 3:
        print(f"Usage: python3 {sys.argv[0]} <agent-name> <category> [--force]")
        print()
        print("Categories: core, code, development, meta")
        print("Example: python3 agent_gen.py SecurityAuditor code")
        sys.exit(1)

    agent_name = sys.argv[1]
    category = sys.argv[2]
    force = "--force" in sys.argv

    # Validate category
    if category not in VALID_CATEGORIES:
        print(f"{red(f'Invalid category: {category}')}. Use: {', '.join(VALID_CATEGORIES)}")
        sys.exit(1)

    # Determine output path
    if OAC_DIR.exists():
        output_dir = OAC_DIR / "agent" / "subagents" / category
    else:
        output_dir = KIT_DIR / "agent" / "subagents" / category

    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / f"{agent_name}.md"

    # Check if already exists
    if output_file.exists() and not force:
        print(f"{yellow(f'⚠ Agent {agent_name!r} already exists at {output_file}')}")
        print("  Use --force to overwrite")
        sys.exit(1)

    # Generate agent file
    content = AGENT_TEMPLATE.format(name=agent_name, category=category)
    output_file.write_text(content, encoding="utf-8")

    print(f"{green('✅')} Generated agent: {agent_name}")
    print(f"   Location: {output_file}")
    print(f"   Category: {category}")

    # Generate manifest stub
    kebab = to_kebab(agent_name)
    stub_dir = KIT_DIR / ".tmp"
    stub_dir.mkdir(parents=True, exist_ok=True)
    stub_file = stub_dir / "generated-manifest-stub.json"

    stub_content = MANIFEST_STUB.format(name=agent_name, category=category, kebab=kebab)
    stub_file.write_text(stub_content, encoding="utf-8")

    print(f"   Manifest stub: {stub_file}")
    print()
    print(f"{cyan('📋 Next steps:')}")
    print(f"  1. Edit {output_file} to add specific rules and workflow")
    print("  2. Register in manifest.json")
    print("  3. Run python3 bin/validate.py to verify")


if __name__ == "__main__":
    main()
