---
name: superhuman-code
description: "Super-human code writing discipline: Read → Understand → Plan → Write → Verify → Iterate. Makes ANY model write production-quality code with self-verification, matching Fable 5's code output quality."
---

# Super-Human Code

## Goal
Eliminate the #1 failure mode of non-frontier models: writing code that "looks right" but has subtle bugs, missing edge cases, or doesn't compile. Enforces a rigorous code production pipeline at the system level.

## Use This Skill When
- Writing new code files or functions
- Editing existing code
- Refactoring or migrating code
- Fixing bugs (see `superhuman-debug` for diagnosis first)

## Do Not Use This Skill When
- The change is a one-line obvious fix
- You're reviewing code without changing it

## Code Production Pipeline

```
Step 1: READ
  ├── Read the relevant file(s) in full
  ├── Understand the existing patterns and conventions
  └── Identify where the change fits

Step 2: PLAN
  ├── Describe the change in plain language first
  ├── Consider edge cases and failure modes
  └── CALL superhuman-mcp → plan(goal, max_steps)

Step 3: WRITE
  ├── Write minimal, correct code (YAGNI — no extra features)
  ├── Follow project code standards and patterns
  ├── Handle errors gracefully
  └── CALL superhuman-mcp → checkpoint(save) before risky changes

Step 4: VERIFY
  ├── CALL superhuman-mcp → verify(goal, output)
  ├── Check: Does it compile? Are edge cases handled?
  ├── Check: Are there side effects? Is it testable?
  └── If verification fails → return to Step 2

Step 5: ITERATE
  ├── Run tests if applicable
  ├── Review diff for unintended changes
  └── Only declare done when ALL criteria pass
```

## MCP Integration

```
┌─────────────────────────────────────────────────────┐
│  superhuman-think (always open)                     │
│         ↓                                           │
│  superhuman-code pipeline                           │
│         ↓                                           │
│  mcp.plan() → mcp.checkpoint() → mcp.verify()      │
│         ↓                                           │
│  superhuman-verify (always close)                   │
└─────────────────────────────────────────────────────┘
```

## Code Writing Rules

| Rule | Why |
|------|-----|
| Read before writing | Prevents duplicate work and misaligned changes |
| Plan in plain language | Catches logic errors before code exists |
| Write minimal code | Less code = fewer bugs, easier review |
| Handle errors explicitly | Silent failures are the worst bugs |
| Verify against criteria | Don't trust "looks right" — prove it |
| Check for side effects | One change can break unrelated functionality |

## Anti-Patterns

| ❌ Don't | ✅ Do |
|----------|------|
| Write code immediately | Read → Understand → Plan first |
| Skip error handling | Handle every error path |
| Leave TODOs or placeholders | Complete the implementation or don't start |
| Assume it compiles | Verify with build/typecheck |
| Write untested code | Ensure testability, write tests |
