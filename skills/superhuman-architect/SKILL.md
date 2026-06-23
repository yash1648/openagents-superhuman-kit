---
name: superhuman-architect
description: "System design via vertical slices and trade-off analysis: UNDERSTAND → DESIGN → VERTICAL SLICE → VERIFY → ITERATE. Makes ANY model produce Fable 5-quality architecture decisions."
---

# Super-Human Architect

## Goal
Eliminate hand-wavy architecture decisions. Enforce structured system design with explicit trade-off analysis, vertical slice validation, and iterative refinement — regardless of model capability.

## Use This Skill When
- Designing a new system or component
- Making architecture decisions
- Choosing between technology options
- Planning a migration or refactor

## Do Not Use This Skill When
- Making a simple implementation choice (one obvious option)
- Writing code within an established pattern

## Architecture Pipeline

```
Step 1: UNDERSTAND
  ├── What are the functional requirements?
  ├── What are the non-functional requirements?
  │   (performance, scalability, maintainability, security)
  ├── What are the constraints?
  │   (team size, budget, timeline, existing infrastructure)
  └── Who are the stakeholders and consumers?

Step 2: DESIGN
  ├── Generate 2-3 architectural options
  ├── For each option:
  │   ├── Component diagram
  │   ├── Data flow
  │   ├── API surface
  │   └── Trade-off analysis
  ├── CALL superhuman-mcp → plan(goal)
  └── Write ADR (Architecture Decision Record)

Step 3: VERTICAL SLICE
  ├── Implement the THINNEST end-to-end slice
  ├── Proves the architecture works in practice
  ├── Reveals unknown unknowns
  └── CALL superhuman-mcp → checkpoint(save)

Step 4: VERIFY
  ├── Does it meet the requirements?
  ├── Does it handle the constraints?
  ├── CALL superhuman-mcp → verify(goal)
  └── What did the vertical slice reveal?

Step 5: ITERATE
  ├── Refine based on vertical slice learnings
  ├── Add detail to the design
  ├── Proceed with implementation
  └── Repeat Step 3-4 for each major component
```

## Trade-off Analysis Framework

For every architecture decision, evaluate:

| Dimension | Questions |
|-----------|-----------|
| **Complexity** | Is this simpler than alternatives? What's the cognitive load? |
| **Maintainability** | Can a new team member understand this? |
| **Performance** | What's the latency/throughput impact? |
| **Scalability** | Does this scale horizontally? What's the bottleneck? |
| **Security** | What's the attack surface? Data exposure? |
| **Cost** | Infrastructure cost? Development cost? Migration cost? |
| **Flexibility** | Does this lock us in? Can we change later? |

## ADR Format

```
# ADR-NNN: Title

## Status
[Proposed | Accepted | Deprecated | Superseded]

## Context
What's the problem? What are the forces at play?

## Decision
What did we decide? Why this option over others?

## Consequences
What becomes easier? What becomes harder?

## Options Considered
1. Option A — pros/cons
2. Option B — pros/cons
```

## Anti-Patterns

| ❌ Don't | ✅ Do |
|----------|------|
| Pick the first option that works | Generate and evaluate alternatives |
| Design everything upfront | Prove with vertical slices |
| Ignore non-functional requirements | Document trade-offs explicitly |
| Skip the vertical slice | Validate before committing |
| Over-abstract for "flexibility" | YAGNI — design for what you know |
