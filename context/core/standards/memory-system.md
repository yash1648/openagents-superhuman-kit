<!-- Context: standards/memory-system | Priority: high | Version: 1.0 | Updated: 2026-06-23 -->

# Memory System Standards

**Purpose**: Persistent knowledge retention across sessions — enabling the agent system to learn, remember, and improve over time.

---

## Memory Philosophy

**Don't make the same mistake twice. Don't re-learn what you already know.**

Every interaction produces knowledge. The memory system captures, organizes, and surfaces that knowledge so future sessions are faster, smarter, and more reliable.

---

## Memory Architecture

```
.tmp/memory/
├── execution-logs/          # Every task execution record
│   ├── YYYY-MM-DD-{task}/
│   │   ├── execution.md     # What happened
│   │   ├── agents.md        # Which agents, what they did
│   │   └── outcomes.md      # Results and learnings
│
├── improvements/            # Self-improvement records
│   ├── improvement-001.json
│   └── improvement-002.json
│
├── patterns/                # Reusable solution patterns
│   ├── auth-patterns.md
│   ├── api-patterns.md
│   └── performance-patterns.md
│
├── decisions/               # Key decisions made (ADR-light)
│   ├── architecture-decisions.md
│   └── tech-choices.md
│
└── manifest.json            # Index of all memory entries
```

---

## What to Remember

| Type | What | Where | Retention |
|------|------|-------|-----------|
| **Execution outcomes** | What worked, what failed | `execution-logs/` | 90 days |
| **User preferences** | Corrections, style preferences | `patterns/user-preferences.md` | Permanent |
| **Solution patterns** | Reusable approaches | `patterns/` | Permanent |
| **Technical decisions** | Why we chose X over Y | `decisions/` | Permanent |
| **Improvements** | System evolution history | `improvements/` | Permanent |

---

## Writing Memory

### After Every Task Execution
Write a structured log:

```markdown
# Execution Log: {task-name}

**Date**: YYYY-MM-DD
**Duration**: X minutes
**Success**: Yes | Partial | No

## Task
{what was requested}

## Agents Used
- {Agent A} — {what they did}
- {Agent B} — {what they did}

## Results
{what was produced}

## What Worked Well
- {specific pattern or approach that succeeded}

## What Could Improve
- {specific issue or gap discovered}

## New Patterns Discovered
- {any reusable solution patterns}
```

### When Discovering a Reusable Pattern
Add to `patterns/`:

```markdown
# Pattern: {name}

## Problem
{what problem this solves}

## Solution
{the approach, code, or workflow}

## When to Use
{conditions where this pattern applies}

## When NOT to Use
{conditions where this would be wrong}

## Source
{link to execution log or original context}
```

---

## Reading Memory

### Before a New Task
Check `.tmp/memory/` for relevant past learnings:

```markdown
## Memory Query

### Task Context
{what we're about to do}

### Relevant Past Patterns
- {pattern 1} — {summary}
- {pattern 2} — {summary}

### Previous Related Work
- {execution log link} — {what was done}

### User Preferences
- {preference 1} — {from past corrections}
```

### Pattern Matching
When a task matches a stored pattern:
1. Load the pattern file
2. Adapt it to current context
3. Apply the proven approach
4. Document any deviations

---

## Memory Lifecycle

```
Create (write log)
  ↓
Index (add to manifest.json)
  ↓
Query (surface when relevant)
  ↓
Update (refine based on new learnings)
  ↓
Archive (move old entries to /archive)
```

---

## Memory Quality Standards

- ✅ Every execution generates a log entry
- ✅ Every user correction is captured as a preference
- ✅ Every reusable pattern is documented
- ✅ Manifest.json stays current and queryable
- ✅ Old entries archived, never deleted
- ❌ NO redundant entries (check before writing)
- ❌ NO vague or non-actionable entries
- ❌ NO duplication (update existing, don't create new)

---

## Quick Reference

```bash
# Check if we've done something similar before
ls .tmp/memory/patterns/ | grep {topic}

# Check for user preferences on this topic
grep "{topic}" .tmp/memory/patterns/user-preferences.md

# Find execution logs for similar tasks
ls .tmp/memory/execution-logs/ | grep {topic}

# View manifest
cat .tmp/memory/manifest.json
```
