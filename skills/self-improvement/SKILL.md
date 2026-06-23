---
name: self-improvement
description: "System self-evolution workflow for analyzing execution outcomes, identifying improvement opportunities, and autonomously evolving agent capabilities"
---
# Skill: Self Improvement

## Goal
Continuously evolve the agent ecosystem by systematically analyzing execution logs, detecting failure patterns, and generating targeted improvements to context, skills, and agent prompts.

## Use This Skill When
- An agent execution failed or produced suboptimal results
- A user corrected agent behavior
- The same issue has occurred multiple times
- You want to proactively strengthen the system
- A new task type lacks adequate coverage

## Do Not Use This Skill When
- The issue was a confirmed external failure (network, API outage)
- The system is already being actively debugged
- Making changes could interfere with an active task

## Inputs
- Execution logs from `.tmp/memory/execution-logs/`
- User corrections or feedback from sessions
- Pattern analysis (repeated issues across sessions)
- Agent capability map

## Steps

### Step 1: Gather Improvement Signals
Check these sources:

```bash
# Recent execution logs
ls -t .tmp/memory/execution-logs/ | head -10

# User preferences/corrections
grep -r "correction\|prefer\|instead\|actually" .tmp/memory/patterns/user-preferences.md

# Repeated failures
grep -r "failed\|error\|issue" .tmp/memory/execution-logs/
```

### Step 2: Classify the Issue

| Category | Example | Best Fix |
|----------|---------|----------|
| **Knowledge Gap** | Agent didn't know a pattern | Add context file |
| **Missing Instruction** | Agent skipped a required step | Add rule to agent |
| **Wrong Tool** | Agent couldn't access needed tool | Update permissions |
| **Incomplete Workflow** | Skill skipped a necessary step | Update skill |
| **Missing Capability** | No agent handles this | Create new agent |
| **Miscommunication** | Agent misunderstood task | Clarify prompt template |

### Step 3: Determine Fix

Use the **minimum effective change** principle:

```
Ask: "What is the SMALLEST change that prevents this from happening again?"

Options (in priority order):
1. Add a sentence to a context file ← USUALLY BEST
2. Add a rule/instruction to agent prompt
3. Add a step to a skill workflow
4. Add a tool permission to an agent
5. Create a new context file
6. Create a new skill
7. Create a new agent ← USUALLY LAST
```

### Step 4: Apply and Verify

1. Apply the change
2. Write the improvement record to `.tmp/memory/improvements/`
3. Create a test scenario that would have triggered the failure
4. Verify the fix prevents the failure

### Step 5: Log the Improvement

```json
{
  "id": "improvement-003",
  "timestamp": "2026-06-23T...",
  "trigger": "N+1 query detected in production",
  "source": ".tmp/memory/execution-logs/2026-06-23-slow-api.md",
  "root_cause": "PerformanceAuditor context missing N+1 detection patterns",
  "fix": {
    "type": "context_update",
    "file": ".opencode/context/core/standards/performance-patterns.md",
    "change": "Added N+1 query detection section with grep patterns"
  },
  "verification": "PerformanceAuditor now includes N+1 check in every analysis",
  "affected_agents": ["PerformanceAuditor", "CoderAgent"],
  "verified": false
}
```

## Output
- Improvement record written to `.tmp/memory/improvements/`
- Fix applied to context/skill/agent
- Verification test defined
- Manifest updated

## Principles
- **Data-driven** — improvements come from evidence, not intuition
- **Smallest effective fix** — one line of context can prevent 100 failures
- **Context is the best lever** — shared knowledge beats agent-specific rules
- **Verify everything** — if you can't test the fix, you can't trust it
- **One improvement at a time** — isolate changes to measure impact
