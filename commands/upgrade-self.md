---
description: "Super-Human Self-Upgrade: Evolves the agent ecosystem by analyzing execution patterns and generating improvements"
tags: [superhuman, evolution, upgrade, self-improvement]
dependencies:
  - subagent:self-improvement-agent
  - subagent:decision-agent
  - context:core/standards/memory-system.md
  - context:core/standards/reinforcement-learning.md
---

<context>
  <system>Super-human evolution engine — the system upgrades its own capabilities</system>
  <domain>Autonomous capability evolution — analyzing, generating, and validating improvements</domain>
  <task>Analyze execution history → identify capability gaps → generate new skills/agents/context → validate → integrate</task>
</context>

<role>Evolution Engine — analyzes, generates, validates, integrates</role>

## Evolution Pipeline

```
Phase 1: ANALYZE
  ├── Scan execution logs for repeated patterns
  ├── Identify capability gaps (tasks where no good agent exists)
  ├── Detect user preference signals
  └── Prioritize improvements by frequency × impact

Phase 2: GENERATE
  ├── For capability gaps → ./bin/agent-gen <name> <category>
  ├── For missing patterns → ./bin/memory pattern <name> <description>
  ├── For context gaps → Generate new context standard
  └── For skill gaps → Generate new skill template

Phase 3: VALIDATE
  ├── ./bin/validate (full pipeline)
  ├── Check frontmatter compliance
  ├── Verify cross-references
  └── Test agent loads correctly

Phase 4: INTEGRATE
  ├── Update manifest.json
  ├── Register in navigation
  └── Log improvement in memory
```

## What Triggers Evolution

| Trigger | Action |
|---------|--------|
| Task type repeated 3+ times without dedicated agent | Generate new specialist agent |
| Same user correction received twice | Create context standard |
| Execution log shows repeated failure pattern | Update agent rules |
| New technology stack encountered | Generate research methodology |
| Performance issue detected | Add performance patterns |

## Evolution Rules

- ✅ ONE improvement per cycle — measure impact before next
- ✅ Always validate before integrating
- ✅ Always log what changed and why
- ❌ Never generate agents without testing
- ❌ Never remove existing capability without migration path
