<!-- Context: standards/system-design | Priority: high | Version: 1.0 | Updated: 2026-06-23 -->

# System Design Standards

**Purpose**: Universal patterns for designing scalable, maintainable, and evolvable systems.

---

## Core Design Philosophy

**Design for change** — systems must evolve. Every architectural decision is a trade-off.

### First Principles
1. **Latency is a feature** — every abstraction, layer, and indirection has a cost
2. **Complexity must be justified** — the simplest design that meets requirements wins
3. **Coupling is the root of all evil** — loose coupling, high cohesion always
4. **Data is more stable than behavior** — model data correctly, behavior follows
5. **Observability is a requirement** — if you can't measure it, you can't manage it

---

## Architecture Decision Framework

When making ANY architectural decision, evaluate these dimensions:

| Dimension | Question | Weight |
|-----------|----------|--------|
| **Complexity** | Does this add accidental complexity? | Critical |
| **Flexibility** | How hard to change this decision later? | High |
| **Performance** | What's the latency/throughput impact? | High |
| **Cost** | Infrastructure, maintenance, cognitive load? | Medium |
| **Team** | Does the team have experience with this? | Medium |
| **Ecosystem** | Is this a well-supported pattern? | Low |

**Golden Ratio**: Favor designs that are **simple to implement** AND **simple to change**. If you must compromise, optimize for changeability.

---

## Modern Architecture Patterns

### 1. Modular Monolith (default)
**Prefer this OVER microservices** until proven otherwise.

```
┌──────────────────────────────┐
│         API Gateway           │
├──────────────────────────────┤
│  ┌─────────┐  ┌─────────┐   │
│  │ Module A│  │ Module B│   │
│  │ (auth)  │  │ (billing)│   │
│  └────┬────┘  └────┬────┘   │
│       │            │         │
│  ┌────┴────────────┴────┐   │
│  │     Shared Kernel    │   │
│  └──────────────────────┘   │
└──────────────────────────────┘
```

**When to modular monolith**:
- Team < 15 people
- Domain is reasonably bounded
- Startup/MVP phase
- Deployment complexity would slow iteration

**Migration path**: Well-defined module boundaries make extraction to microservices straightforward. Start monolithic, extract when proven.

### 2. Event-Driven Architecture
**Use when**: Decoupling services, async workflows, or multi-team coordination.

```
Publisher → Event Bus → Subscriber(s)
                    ↘ Dead Letter Queue
```

**Patterns**:
- **Event Notification** — fire-and-forget signals
- **Event-Carried State Transfer** — include data in event
- **Event Sourcing** — event is source of truth
- **CQRS** — separate read/write models (add complexity — justify!)

### 3. Layered Architecture (traditional)
```
Presentation → Application → Domain → Infrastructure
```
**Warning**: This creates rigid coupling. Better alternatives exist for most cases.

### 4. Hexagonal (Ports & Adapters)
**Prefer this** for business-critical domains:
```
         ┌──────────────┐
         │   Adapter    │
         │ (HTTP/CLI)   │
         └──────┬───────┘
                │ Port
         ┌──────┴───────┐
         │   Domain     │
         │  (Pure Code) │
         └──────┬───────┘
                │ Port
         ┌──────┴───────┐
         │   Adapter    │
         │   (DB/API)   │
         └──────────────┘
```

---

## Design Process

### Step 1: Clarify Requirements
- **Functional** — what must the system DO?
- **Non-functional** — latency, throughput, availability, durability, consistency
- **Constraints** — budget, timeline, team size, compliance

### Step 2: Identify Core Entities & Boundaries
- Map domain concepts (DDD: entities, value objects, aggregates)
- Define bounded contexts
- Establish contract interfaces between contexts

### Step 3: Evaluate Trade-offs
For each decision, document:
```markdown
## Decision: {choice}

**Context**: {what problem are we solving}
**Options**:
- Option A: {description} → {pros/cons}
- Option B: {description} → {pros/cons}

**Chosen**: Option A

**Rationale**: {why this won}
**Trade-offs accepted**: {what we're giving up}
```

### Step 4: Design Interfaces First
- Define API contracts BEFORE implementation
- Use schema-first approach (OpenAPI, GraphQL schema, protobuf)
- Contracts are the "source of truth" — implementation follows

### Step 5: Iterate on Feedback
- Design review with team
- Prototype critical paths
- Validate against non-functional requirements

---

## Common Anti-Patterns

| Anti-Pattern | Symptom | Better Approach |
|---|---|---|
| **Premature Distribution** | "We need microservices" before understanding domain | Start modular monolith |
| **Over-abstraction** | Unnecessary interfaces, factories, patterns | YAGNI — remove what isn't needed |
| **Leaky Abstractions** | Internal details visible in public API | Hexagonal architecture |
| **God Object** | One class/module knows everything | Split by domain concern |
| **Fragile Base Class** | Deep inheritance hierarchies | Composition over inheritance |
| **Distributed Monolith** | Microservices that must all deploy together | Merge back into monolith |
| **Starvation of Analysis** | "Too busy coding to design" | Design is coding — invest upfront |

---

## Design Review Checklist

- [ ] Requirements documented and understood
- [ ] Non-functional requirements captured (latency, throughput, availability)
- [ ] Trade-offs explicitly documented
- [ ] Bounded contexts defined
- [ ] Interface contracts designed before implementation
- [ ] Data model normalized (or denormalization justified)
- [ ] Failure modes identified and handled
- [ ] Observability plan (logs, metrics, traces)
- [ ] Security considerations addressed
- [ ] Deployment and rollback strategy defined
- [ ] Scaling limits understood and documented
- [ ] Duplicate effort identified (reuse existing components)
