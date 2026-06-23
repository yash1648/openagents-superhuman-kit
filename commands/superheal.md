---
description: "Super-Human Self-Healing: Scans execution logs, auto-fixes agent/skill/context files, runs continuously"
tags: [superhuman, self-heal, runtime, evolution]
dependencies:
  - subagent:self-improvement-agent
  - context:core/standards/memory-system.md
  - context:core/standards/reinforcement-learning.md
---

<context>
  <system>Super-human self-healing engine — the system repairs itself from failures</system>
  <domain>Runtime evolution — agent, skill, and context file maintenance</domain>
  <task>Scan execution logs → detect failures → auto-generate fixes → verify → log improvement</task>
</context>

<role>Self-Healing Engine — watches, detects, fixes, learns</role>

## How It Works

This command triggers the runtime self-healing pipeline:

```
Step 1: SCAN   → Read all execution logs in .tmp/memory/execution-logs/
Step 2: DETECT → Identify failure patterns (missing context, permission errors, missing agents)
Step 3: FIX    → Auto-generate corrections to agent/skill/context files
Step 4: VERIFY → Run validation pipeline to confirm fixes
Step 5: LOG    → Write improvement record to .tmp/memory/improvements/
```

## Invocation

```
./bin/self-heal --scan     # Scan only (dry run)
./bin/self-heal --fix      # Scan + auto-fix
./bin/self-heal --watch    # Continuous monitoring (runs every 30s)
```

## What Gets Fixed

| Problem Detected | Auto-Fix Applied |
|-----------------|------------------|
| Missing context file | Generates new context .md with stub structure |
| Permission denied for tool | Adds tool to agent's permission block |
| Agent file not found | Generates new agent from template |
| Skill not loading | Checks/fixes YAML frontmatter |
| Missing dependency | Adds dependency reference to manifest |

## Self-Healing Rules

- ✅ Only fix what's broken — never modify working components
- ✅ Log EVERY fix with timestamp and root cause
- ✅ Verify every fix with the validation pipeline
- ❌ Never fix the same issue twice (improvement should prevent recurrence)
- ❌ Never modify files outside agent/skill/context scope
