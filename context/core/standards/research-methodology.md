<!-- Context: standards/research-methodology | Priority: high | Version: 1.0 | Updated: 2026-06-23 -->

# Research Methodology Standards

**Purpose**: Systematic approach to multi-source research that produces accurate, verifiable, and actionable results.

---

## Research Philosophy

**Trust but verify.** Never rely on a single source. Cross-reference, triangulate, and validate.

### Core Principles
1. **Primary sources over secondary** — official docs > blog posts > AI summaries
2. **Temporal awareness** — technology changes fast; check dates always
3. **Context matters** — solutions depend on specific version, stack, and constraints
4. **Triangulate** — three independent sources agreeing = high confidence
5. **Cite sources** — return to the original when needed

---

## Research Workflow

### Phase 1: Clarify & Scope

Before any search, define:
```
What: {specific question or problem}
Stack: {language, framework, version}
Constraints: {performance, security, compatibility}
Already known: {what we've tried or ruled out}
Deadline: {how soon this is needed}
```

**Good scope**: "How to implement JWT refresh tokens in Next.js 15 App Router with Drizzle PostgreSQL"

**Bad scope**: "How to do auth" (too vague — need stack and specifics)

### Phase 2: Source Selection

| Source Type | Priority | Examples |
|-------------|----------|----------|
| Official documentation | 1st | docs.python.org, react.dev, nextjs.org |
| Package/library docs | 1st | npm/github README, package docs |
| Well-maintained tutorials | 2nd | DigitalOcean, MDN, official guides |
| Stack Overflow (high-vote) | 3rd | Verified solutions with explanations |
| Blog posts (recent) | 3rd | Engineering blogs, dev.to (check date) |
| AI/LLM knowledge | Last resort | Use for initial direction only — always verify |

### Phase 3: Multi-Source Search Strategy

**ALWAYS search multiple sources in parallel:**

1. **ExternalScout** (Context7) — for library/framework docs
   ```
   task(ExternalScout, "Fetch Drizzle docs for auth patterns with PostgreSQL")
   ```

2. **Web Search** — for general queries and current best practices
   ```
   websearch(query="Next.js 15 JWT refresh token implementation 2026")
   ```

3. **Official Docs** — fetch directly for canonical reference
   ```
   webfetch("https://nextjs.org/docs/app/building-your-application/authentication")
   ```

4. **Codebase Search** — for existing patterns in project
   ```
   grep("jwt|refreshToken", include="*.ts")
   ```

### Phase 4: Analyze & Synthesize

**Compare findings from all sources:**

```markdown
## Research Synthesis

### Question: {original question}

### Source Findings
| Source | Key Finding | Confidence | Notes |
|--------|-------------|------------|-------|
| ExternalScout (Next.js docs) | ... | High | Official pattern |
| Web Search | ... | Medium | Multiple devs confirm |
| Codebase | ... | High | Existing pattern |

### Recommended Approach
{synthesized recommendation with rationale}

### Caveats
- {edge cases or version-specific notes}
- {things that might have changed}
- {alternative approaches considered}
```

### Phase 5: Validate & Document

- **Test the approach** in the actual project context
- **Document any deviations** from source recommendations
- **Note version-specific behavior** for future reference

---

## Source Credibility Assessment

| Signal | High Credibility | Low Credibility |
|--------|-----------------|-----------------|
| Date | < 6 months old | > 2 years old |
| Author | Official team/recognized expert | Unknown/untraceable |
| Comments/Peer review | Active discussion, corrections | No engagement |
| Code examples | Runable, documented | Untested snippets |
| Consistency | Matches other sources | Only source claiming this |

**Rule of thumb**: If something sounds wrong, it probably is. Check 3 independent sources before acting on unusual advice.

---

## External Library Research Pattern

When researching an external library integration:

1. **Check project context first** — does this already exist in our codebase?
   ```
   grep("library-name", include="package.json")
   grep("import.*library-name", include="*.ts")
   ```

2. **Fetch current docs** — always, never rely on training data
   ```
   task(ExternalScout, description="Fetch Library docs", prompt="Current installation, setup, and API for library-name at version X")
   ```

3. **Check for breaking changes** — search for migration guides
   ```
   websearch("library-name v2 to v3 migration breaking changes")
   ```

4. **Search for common issues** — avoid known pitfalls
   ```
   websearch("library-name common mistakes error handling")
   ```

5. **Find integration examples** — real usage in similar stack
   ```
   websearch("library-name integration with [our-stack] example")
   ```

---

## Documentation Research Pattern

When researching how to document something:

1. **Check project docs standards** — load from context
2. **Find similar docs in project** — study existing patterns
3. **Check official docs for the tool/framework** — recommended docs structure
4. **Search for developer docs examples** — what good docs look like

---

## Code Review Research Pattern

When reviewing code that uses unfamiliar patterns:

1. **Load code quality standards** — from context
2. **Research the pattern/library** — ExternalScout + web search
3. **Check for security implications** — known vulnerabilities
4. **Compare against alternatives** — is this the best approach?
5. **Document findings in review** — include source references

---

## Research Quality Checklist

- [ ] Question clearly scoped (What, Stack, Constraints, Already-known)
- [ ] Multiple sources consulted (min 2, prefer 3+)
- [ ] Dates checked (all sources < 6 months old for tech topics)
- [ ] Official docs given priority weight
- [ ] Primary sources preferred over secondary
- [ ] Findings cross-referenced and consistent
- [ ] Contradictions documented and analyzed
- [ ] Version-specific information noted
- [ ] Recommendation includes rationale and caveats
- [ ] Sources citable (can return to original if needed)
