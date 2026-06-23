<!-- Context: standards/reinforcement-learning | Priority: high | Version: 1.0 | Updated: 2026-06-23 -->

# Reinforcement Learning Standards

**Purpose**: Systematic capture and application of user feedback — turning every correction, preference, and redirection into permanent system improvement.

---

## Core Philosophy

**Every correction is a gift.** When a user says "no, do it this way instead," that's training data. The system must capture it, learn from it, and never make the same mistake.

### The Feedback Loop
```
User says "do X" 
  → Agent does Y (wrong approach)
  → User corrects: "do Z instead"
  → Agent captures the correction as a preference
  → Agent applies Z and logs the learning
  → Next similar request → agent does Z (correct)
```

---

## Feedback Capture

### Types of Feedback

| Type | Example | How to Capture |
|------|---------|----------------|
| **Direct correction** | "Use tabs not spaces" | Record as preference |
| **Approach redirection** | "Don't use Redux, use Zustand" | Record as tech decision |
| **Style preference** | "I prefer arrow functions" | Record as style preference |
| **Quality feedback** | "This needs error handling" | Record as pattern gap |
| **Order preference** | "Do the backend first" | Record as workflow preference |

### Immediate Capture Protocol
When a user corrects you:

1. **Acknowledge**: "Understood. I'll use {correct approach} going forward."
2. **Apply**: Implement the correction immediately.
3. **Log**: Write to `.tmp/memory/patterns/user-preferences.md`:

```markdown
## User Preference: {topic}

**Date**: YYYY-MM-DD
**Context**: {what was being done when corrected}
**Correction**: {what the user said}
**Preferred approach**: {the correct way}
**Source**: {session or task reference}
```

---

## Preference Categories

### Technical Preferences
- Language/framework preferences
- Architecture patterns
- Naming conventions
- Code style (functional vs OOP, etc.)
- Testing framework preferences
- Documentation style

### Workflow Preferences
- Task ordering (backend first, tests always)
- Approval requirements
- Communication style (verbose vs concise)
- Validation steps (always lint before commit)
- Tool preferences (npm vs pnpm, etc.)

### Domain Preferences
- Technology stack choices
- Service providers
- Infrastructure preferences
- Security requirements
- Compliance needs

---

## Reinforcement Application

### Before Acting on a Similar Task
Check `.tmp/memory/patterns/user-preferences.md`:

```markdown
## Pre-Task Preference Check

### Current Task
{what we're about to do}

### Relevant Preferences
- {preference 1} — {applies to this task}
- {preference 2} — {applies to this task}

### Applying Preferences
{how each preference affects our approach}
```

### Preference Conflicts
When preferences contradict:

| Conflict | Resolution |
|----------|------------|
| Newer vs older preference | Newer wins |
| Explicit vs inferred | Explicit wins |
| Specific vs general | Specific wins |
| Domain-specific vs universal | Domain-specific wins |

---

## Feedback Quality Check

### Before logging a preference
- [ ] Is this a one-time preference or a permanent pattern?
- [ ] Is the correction clear and specific?
- [ ] Does it apply to future tasks?
- [ ] Could it conflict with existing preferences?

### When NOT to log
- Temporary workarounds
- Context-specific corrections that won't repeat
- User expressing frustration without a specific alternative
- External constraints that won't persist

---

## Feedback Summary Format

```markdown
## Reinforcement Summary: {session or period}

### Preferences Captured
| # | Topic | Preference | Source | Date |
|---|-------|------------|--------|------|
| 1 | {topic} | {preference} | {correction context} | {date} |

### Patterns Discovered
| Pattern | Description | Applied To |
|---------|-------------|------------|
| {name} | {summary} | {context/skill/agent updated} |

### Improvements Generated
| # | Gap | Fix | File |
|---|-----|-----|------|
| 1 | {gap} | {fix} | {path} |
```

---

## Quick Reference

```bash
# Check user preferences
cat .tmp/memory/patterns/user-preferences.md

# Search for specific preference
grep "{topic}" .tmp/memory/patterns/user-preferences.md

# Check improvement history
ls .tmp/memory/improvements/

# View recent feedback patterns
grep -r "User Preference\|Correction" .tmp/memory/
```
