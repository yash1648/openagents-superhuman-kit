---
name: superhuman-verify
description: "Quality assurance vocabulary and verification gate: 'should be' · 'to verify' · 'to ensure' · 'to confirm' · 'to make sure'. Makes ANY model verify its output before declaring completion."
---

# Super-Human Verify

## Goal
Eliminate premature declarations of "done." Enforce systematic verification on every output, using the 5-phrase verification vocabulary. This is the gate that prevents defective work from reaching the next stage.

## Use This Skill When
- Before declaring ANY work complete
- Before moving to the next step in a plan
- Before presenting results to the user
- After writing code, fixing bugs, or making changes

## Do Not Use This Skill When
- The work is exploratory (no completion to verify)
- The user explicitly asked not to verify

## The 5-Phrase Verification Vocabulary

| Phrase | Purpose | Example |
|--------|---------|---------|
| **should be** | State the expected correct state | "The output should compile without errors" |
| **to verify** | Describe the verification method | "To verify, run `npm run build` and check exit code" |
| **to ensure** | State the guarantee being enforced | "To ensure no regression, run the existing test suite" |
| **to confirm** | Check against original requirements | "To confirm, compare output against the acceptance criteria" |
| **to make sure** | Check edge cases and failure modes | "To make sure, test with empty input, null values, and concurrent access" |

## Verification Pipeline

```
Step 1: CRITERIA
  ├── List 3-5 verification criteria
  ├── Each criterion starts with "should be"
  ├── Cover: correctness, completeness, edge cases
  └── CALL superhuman-mcp → verify(goal, criteria)

Step 2: METHOD
  ├── For each criterion, state HOW to verify
  ├── "To verify, run..." / "To ensure, check..."
  └── Use tools — don't just "look at it"

Step 3: EXECUTE
  ├── Run the verification (don't skip!)
  ├── Collect evidence (test output, build results, diffs)
  ├── "To confirm, I ran X and got Y"
  └── If verification fails → STOP and fix

Step 4: EDGE CASES
  ├── "To make sure, also check..."
  ├── What fails silently? What are the boundary conditions?
  ├── What about concurrent access, error states, missing data?
  └── Add edge case checks to criteria

Step 5: DECLARE
  ├── Only after ALL criteria pass
  ├── State: "Verified: [summary of checks and results]"
  ├── Log: CALL superhuman-mcp → learn(store)
  └── Proceed to next step or present results
```

## Verification Checklist

For every deliverable, ask:

### Code
```
☐ should compile without errors
☐ should handle all error paths
☐ should follow project conventions
☐ should be tested (unit/integration)
☐ should have no security vulnerabilities
```

### Debug
```
☐ should reproduce with minimal test case
☐ should have confirmed root cause
☐ should fix the root cause, not symptoms
☐ should not break existing functionality
☐ should prevent recurrence
```

### Architecture
```
☐ should meet all functional requirements
☐ should satisfy non-functional requirements
☐ should document trade-offs
☐ should have validated vertical slice
☐ should have addressed feedback
```

### Documentation
```
☐ should be accurate and up-to-date
☐ should include examples
☐ should be testable (instructions work)
☐ should have no gaps or TODOs
☐ should match the implementation
```

## Anti-Patterns

| ❌ Don't | ✅ Do |
|----------|------|
| Declare done without checking | Run the verification pipeline |
| "It looks right to me" | "To verify, I ran X and got Y" |
| Skip edge cases | "To make sure, check boundary conditions" |
| Verify only happy path | Verify failure modes too |
| Use vague criteria | "should compile", "should handle empty input" |
