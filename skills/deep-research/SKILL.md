---
name: deep-research
description: "Multi-source deep research workflow for comprehensive technical investigation across web, docs, and codebase sources"
---
# Skill: Deep Research

## Goal
Conduct thorough multi-source technical research that synthesizes findings from official documentation, web searches, codebase analysis, and external libraries into actionable recommendations.

## Use This Skill When
- You need to understand an unfamiliar technology, library, or pattern
- A problem requires consulting multiple sources (docs, web, codebase)
- You need to evaluate different approaches and recommend the best one
- You need to verify if training data is current and accurate
- Research involves external packages or frameworks requiring current API docs

## Do Not Use This Skill When
- The answer is trivially available from a single source
- The question is purely opinion-based ("best framework?")
- You're looking for simple facts (language syntax, basic commands)

## Inputs
- Research question or problem statement
- Technology stack and version context
- Any constraints (security, performance, compatibility)
- What you've already tried or ruled out

## Steps

### Phase 1: Scope & Plan
1. Define the research question with specificity:
   ```
   Research: {specific question}
   Stack: {language, framework, versions}
   Constraints: {critical requirements}
   Already known: {prior knowledge or ruled-out approaches}
   ```
2. Identify which sources to consult (docs, web, codebase, external)
3. Determine priority order based on source reliability (official > blog > AI)

### Phase 2: Parallel Source Collection
Execute these searches in parallel:

```javascript
// 1. External library docs (if external packages involved)
task(ExternalScout, description="Fetch {library} docs", prompt="Current docs for {library} version {X}: {specific question}")

// 2. Web search for current practices
// Use websearch tool
websearch(query="{specific query with year and version context}")

// 3. Codebase search for existing patterns
grep(pattern="{relevant terms}", include="*.{ext}")

// 4. Official docs fetch if known URL
webfetch(url="https://official-docs-url.com/relevant-page")
```

### Phase 3: Evaluate & Rank
Compare findings from ALL sources:

| Source | Key Finding | Credibility | Date |
|--------|-------------|-------------|------|
| ExternalScout | ... | High (official) | Current |
| Web search result | ... | Medium | {date} |
| Codebase pattern | ... | High (ours) | N/A |

**Credibility rules**:
- Official docs = High (always prioritize)
- Well-maintained community = Medium-High
- Single blog post = Low-Medium
- AI/training knowledge = Low (verify always)

### Phase 4: Synthesize
```markdown
## Research Results

### Question
{original question as scoped}

### Recommended Approach
{synthesized from cross-referencing all sources}

### Implementation Notes
- {version-specific details}
- {setup/configuration steps}
- {common pitfalls from research}

### Source References
- {source 1}: {link} — {what it contributed}
- {source 2}: {link} — {what it contributed}

### Confidence Rating
{High/Medium/Low — based on source count, recency, and agreement}
```

### Phase 5: Validate
- Check if the recommended approach works with your specific stack versions
- Verify any version-specific API changes
- Test the approach if possible
- Document any deviations from source recommendations

## Output
- Synthesized research with clear recommendation
- Source references (citable, verifiable)
- Confidence rating
- Implementation notes and caveats
- "Next steps" for validation

## Example
```
Research: "Implement refresh token rotation in Next.js 15 App Router"
Stack: Next.js 15, Drizzle ORM, PostgreSQL, next-auth v5
Constraints: Must handle token theft detection

Results:
1. ExternalScout: next-auth v5 doesn't natively support refresh token rotation
2. Web search: Community pattern using custom JWT callback with rotation logic
3. Codebase: Existing auth middleware at src/middleware.ts

Recommendation: Custom JWT callback approach (3 verified sources)
Implementation: Store token family in DB, rotate on each refresh
Confidence: High
```
