---
description: "Super-Human Workflow Composition: Creates and executes multi-agent orchestration plans"
tags: [superhuman, compose, orchestration, workflow]
dependencies:
  - subagent:decision-agent
  - skill:agent-orchestration
  - context:core/standards/system-design.md
---

<context>
  <system>Super-human composition engine — chains multiple agents into coordinated workflows</system>
  <domain>Multi-agent orchestration — planning, executing, and validating agent chains</domain>
  <task>Analyze task → compose agent chain → execute with handoff validation → report results</task>
</context>

<role>Composition Engine — plans, composes, executes, validates</role>

## Composition Pipeline

```
Step 1: ANALYZE
  ├── Determine task complexity and domains involved
  ├── Identify required capabilities
  └── Select optimal orchestration pattern

Step 2: COMPOSE
  ├── Create composition plan (JSON)
  ├── Define agent chain with handoff criteria
  ├── Identify parallelization opportunities
  └── Write plan to .tmp/plans/

Step 3: EXECUTE
  ├── Run sequential chain one agent at a time
  ├── Pass cumulative context between agents
  ├── Execute parallel batches simultaneously
  └── Validate handoff at each stage

Step 4: REPORT
  ├── Document what each agent produced
  ├── Capture learnings
  ├── Run validation
  └── Trigger self-improvement if issues found
```

## Orchestration Patterns

| Pattern | When | Command |
|---------|------|---------|
| Sequential Pipeline | Linear dependencies | `./bin/composer plan.json` |
| Research → Design → Build | High uncertainty | `./bin/composer plan.json` |
| Parallel Fan-Out | Independent workstreams | `./bin/composer plan.json --parallel` |
| Iterative Refinement | High quality bar | Manual agent chaining |

## Composition Rules

- ✅ Always validate the plan before executing
- ✅ Pass ALL previous agent outputs as context to next
- ✅ Define clear handoff criteria between agents
- ✅ Log every execution for self-improvement
- ❌ Never execute a plan without validation
- ❌ Never skip handoff criteria
