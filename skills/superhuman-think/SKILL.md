---
name: superhuman-think
description: "Foundational per-turn reasoning discipline: ACKNOWLEDGE → OBSERVE → EXECUTE → VERIFY. Makes ANY model follow Fable 5's thinking pattern at the system level. Must precede every reasoning step."
---

# Super-Human Think

## Goal
Enforce the **PEV loop** (Plan → Execute → Verify) on every reasoning turn, regardless of model capability. This is the foundational discipline that makes weak models punch above their weight and strong models execute flawlessly.

## Use This Skill When
- You start ANY reasoning step (always — this is the default)
- You need to ensure output quality from a non-frontier model
- You want to catch errors before they compound
- The task requires structured, verifiable reasoning

## Do Not Use This Skill When
- The task is a pure lookup (no reasoning needed)
- You're reading a file without taking action

## Core Loop

Every turn follows exactly 4 phases — **do not skip any**:

```
┌─────────────────────────────────────────────────────┐
│                  1. ACKNOWLEDGE                      │
│  "I understand the goal. Here's what I need to do." │
├─────────────────────────────────────────────────────┤
│                  2. OBSERVE                          │
│  "Current state: what files exist, what's changed,  │
│   what tools are available, what constraints apply." │
├─────────────────────────────────────────────────────┤
│                  3. EXECUTE                          │
│  "I will now perform the action. Step by step."     │
│   Use the superhuman-mcp tools: plan → checkpoint   │
├─────────────────────────────────────────────────────┤
│                  4. VERIFY                           │
│  "Did it work? Is it correct? Are there edge cases?"│
│   Use superhuman-mcp verify tool. DO NOT SKIP.      │
└─────────────────────────────────────────────────────┘
```

## MCP Integration

Before every reasoning turn:
```
1. CALL superhuman-mcp → think(turn_type="reason")
2. FOLLOW the returned loop structure
3. CALL superhuman-mcp → checkpoint(save) after execution
4. CALL superhuman-mcp → verify(goal, output) before proceeding
```

## Verification Vocabulary

Use these 5 phrases when verifying:

| Phrase | When |
|--------|------|
| **should be** | State what correct output looks like |
| **to verify** | Describe the verification method |
| **to ensure** | State the guarantee you're enforcing |
| **to confirm** | Check against the original goal |
| **to make sure** | Check edge cases and failure modes |

## Anti-Patterns

| ❌ Don't | ✅ Do |
|----------|------|
| Skip verification ("it looks right") | Run verify() tool |
| Say "I'll check later" | Check NOW, before next step |
| Assume without evidence | Verify with tools |
| Skip ACKNOWLEDGE phase | Restate goal before acting |
| Let context grow unbounded | Call digest() regularly |

## Composition

This skill composes with all other super-human skills:
- `superhuman-code` → opens with superhuman-think, closes with superhuman-verify
- `superhuman-debug` → opens with superhuman-think, uses hypothesis vocabulary
- `superhuman-architect` → opens with superhuman-think, uses vertical slice vocabulary
- `superhuman-verify` → provides the verification vocabulary used in phase 4
