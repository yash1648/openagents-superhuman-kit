---
name: knowledge-graph
description: "Build and query project knowledge graphs to discover relationships, impact analysis, and hidden dependencies across codebases"
---
# Skill: Knowledge Graph

## Goal
Map project structure, relationships, and dependencies into a navigable knowledge graph for impact analysis, codebase understanding, and discovery of hidden connections.

## Use This Skill When
- You need to understand how components relate across the codebase
- You need to assess the impact of a change before making it
- You're new to a project and need to understand architecture
- You need to find duplicated functionality or orphaned code
- You need to trace dependencies through the system

## Do Not Use This Skill When
- You're working on a single file in isolation
- The codebase is trivial (<10 files)
- You need simple file search (use Glob/Grep instead)

## Inputs
- Project root path
- Key entry points or components to analyze
- Depth of analysis needed (module-level, file-level, function-level)

## Steps

### Step 1: Discover Entry Points
Identify the main structure:

```bash
# Project structure
ls {project-root}/src

# Configuration files
glob "{project-root}/**/package.json"
glob "{project-root}/**/*.config.*"

# Framework entry points
glob "{project-root}/**/main.*"
glob "{project-root}/**/index.*"
glob "{project-root}/**/app.*"
```

### Step 2: Map Module Dependencies
For each key module, trace imports and exports:

```
grep("import.*from", include="*.ts")     # JS/TS imports
grep("require\(|import\(", include="*.py")  # Python imports
grep("use |mod ", include="*.rs")        # Rust mod declarations
```

Build a dependency map:
```
src/
├── auth/
│   ├── service.ts ← used by: middleware, api/users, api/admin
│   └── middleware.ts ← protects: api/*, pages/dashboard
├── billing/
│   ├── service.ts ← used by: api/checkout, webhooks/stripe
│   └── types.ts ← used by: service, api, webhooks
└── shared/
    ├── db.ts ← used by: ALL modules
    └── utils.ts ← used by: auth/service, billing/service
```

### Step 3: Identify Relationships

**Types of relationships to map:**

| Relationship | How to Detect | Why It Matters |
|---|---|---|
| **Imports/Dependencies** | import/require/include statements | Change impact propagation |
| **Inheritance/Implements** | extends/implements/interface | Brittle coupling |
| **Event/Subscription** | emit/on/publish/subscribe | Async coupling |
| **Data Flow** | shared types, DB tables | Schema change impact |
| **API Contracts** | HTTP endpoints, RPC calls | Service boundary coupling |
| **Configuration** | shared config/env vars | Deployment coupling |

### Step 4: Build the Knowledge Graph
Create a structured map:

```markdown
## Knowledge Graph: {project-name}

### Module: auth
**Public API**: login(), logout(), refreshToken()
**Dependencies**: shared/db, shared/utils
**Dependents**: api/users, api/admin, middleware
**Data**: users table, sessions table
**Config**: JWT_SECRET, SESSION_TTL
```

### Step 5: Impact Analysis
For a proposed change to `{module}`:

```markdown
## Impact Analysis

### Change: {description of change}

### Directly Affected
- {module/file} — {how it's affected}

### Indirectly Affected (transitive)
- {module/file} — {chain of dependency}

### Requires Testing
- {module/file} — {what to test}
- {module/file} — {what to test}

### Risk Level
{Low/Medium/High — based on number and criticality of dependents}
```

### Step 6: Detect Patterns & Anti-Patterns

| Pattern | How to detect | Action |
|---------|--------------|--------|
| Circular dependency | A imports B, B imports A | Extract shared module |
| God module | One module imported by >70% of others | Split into focused modules |
| Deep dependency chain | A → B → C → D → E | Consider DI or events |
| Orphaned code | Module with no imports | Remove or document |
| Duplicate functionality | Similar patterns across modules | Extract to shared |
| Leaky abstraction | Internal types used by external consumers | Add facade/adapter |

## Output
- Dependency map (textual or hierarchical)
- Impact analysis with risk assessment
- Identified patterns and anti-patterns
- Visualizable relationship structure

## Integration with Task Planning
When TaskManager uses this skill:
1. Knowledge graph identifies dependencies → task ordering
2. Impact analysis reveals parallelization opportunities
3. Risk assessment guides acceptance criteria

## Example
```
Knowledge Graph: ecommerce-platform

Module: checkout
Depends on: cart, inventory, payment, shared/db, shared/utils
Dependents: api (next.js), webhooks, admin-dashboard
Data: orders table, payments table

Impact Analysis: Changing checkout/payment.ts
Direct: payment-service.ts, order-service.ts
Indirect: webhooks/stripe.ts, api/checkout.ts
Risk: HIGH — payment processing, 5 dependents
```
