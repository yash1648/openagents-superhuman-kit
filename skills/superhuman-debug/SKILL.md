---
name: superhuman-debug
description: "Hypothesis-driven debugging discipline: OBSERVE → INVESTIGATE → HYPOTHESIZE → ROOT CAUSE → FIX → VERIFY. Makes ANY model debug like Fable 5 — systematically, not by guessing."
---

# Super-Human Debug

## Goal
Eliminate guess-driven debugging. Enforce hypothesis-driven root cause analysis on every bug, regardless of model capability. The cheapest useful check first, then isolate, then fix, then verify.

## Use This Skill When
- Investigating a test failure or error
- Debugging unexpected behavior
- Root causing a regression
- Performance issue investigation

## Do Not Use This Skill When
- The error message clearly states the problem and fix
- Making a planned change (see `superhuman-code`)

## Debug Pipeline

```
Step 1: OBSERVE
  ├── What is the exact error/behavior?
  ├── What are the inputs, expected output, actual output?
  ├── When did it start? What changed?
  └── What is the environment?

Step 2: INVESTIGATE
  ├── Read the relevant code (don't guess)
  ├── Check logs, stack traces, error messages
  ├── Run minimal reproduction
  └── CHECKPOINT: Save reproduction case

Step 3: HYPOTHESIZE
  ├── Form 2-3 hypotheses for root cause
  ├── Rank by probability (cheapest test first)
  ├── For each: "If X is true, then Y should happen"
  └── Test the cheapest hypothesis FIRST

Step 4: ROOT CAUSE
  ├── Isolate the exact root cause
  ├── Prove it with a minimal reproduction
  ├── "The bug is caused by X, not Y or Z"
  └── Document the root cause

Step 5: FIX
  ├── Plan the minimal fix (no scope creep)
  ├── CALL superhuman-mcp → checkpoint(save)
  ├── Apply the fix
  └── CALL superhuman-mcp → verify(goal)

Step 6: VERIFY
  ├── Run the reproduction case — is it fixed?
  ├── Run existing tests — any regressions?
  ├── Check for similar patterns elsewhere
  └── CALL superhuman-mcp → learn(store) to prevent recurrence
```

## Debug Vocabulary

| Phrase | Use |
|--------|-----|
| "I observe that..." | State facts, not interpretations |
| "My hypothesis is..." | State what you think is happening |
| "To test this, I will..." | State the minimal experiment |
| "The root cause is..." | State the proven cause |
| "The fix is..." | State the minimal change |
| "To verify..." | State how you confirm it's fixed |

## Cost-Effective Investigation Order

```
1. Read the error message (cheapest)
2. Check recent changes/logs
3. Read the relevant code
4. Add debug logging/print
5. Write a minimal reproduction test
6. Use a debugger
7. Check upstream dependencies
```

Always do the cheapest useful check first. Don't jump to complex debugging tools before reading the error.

## Anti-Patterns

| ❌ Don't | ✅ Do |
|----------|------|
| Guess the cause without investigation | OBSERVE first, then HYPOTHESIZE |
| Fix symptoms, not root cause | Isolate root cause before fixing |
| Change unrelated code during debug | Fix ONE thing at a time |
| Skip reproduction | Reproduce before hypothesizing |
| "It must be X" without evidence | Test each hypothesis |
