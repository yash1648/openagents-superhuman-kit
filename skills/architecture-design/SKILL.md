---
name: architecture-design
description: "System architecture design methodology with trade-off analysis, pattern selection, and design documentation"
---
# Skill: Architecture Design

## Goal
Design scalable, maintainable system architectures using proven patterns, systematic trade-off analysis, and clear documentation.

## Use This Skill When
- Designing a new system or major subsystem
- Evaluating architectural alternatives (monolith vs microservices, etc.)
- Choosing between libraries, databases, or infrastructure approaches
- Documenting architectural decisions for team alignment
- Reviewing proposed architectures for quality

## Do Not Use This Skill When
- Making simple implementation choices (function vs class, etc.)
- The architecture is already finalized
- You need a quick tactical decision with minimal impact

## Inputs
- System requirements (functional + non-functional)
- Constraints (team size, budget, timeline, compliance)
- Current architecture (if evolving existing system)
- Key trade-offs to evaluate

## Steps

### Step 1: Requirements Clarification
Document what the system must do:

```
## Requirements

### Functional
- {capability 1}
- {capability 2}

### Non-Functional
- Latency: p95 < 200ms
- Throughput: 10K req/s
- Availability: 99.9%
- Durability: no data loss
- Consistency: {strong/eventual}

### Constraints
- Team: {size}, {experience areas}
- Timeline: {deadline}
- Budget: {infrastructure $}
- Compliance: {SOC2, HIPAA, GDPR, etc.}
```

### Step 2: Domain Modeling
Identify core domain entities and boundaries:

1. **Identify bounded contexts** — where do domain boundaries naturally fall?
2. **Map entities and relationships** — what data exists and how it connects?
3. **Define ubiquitous language** — what terms does the domain use?
4. **Identify aggregates** — consistency boundaries

### Step 3: Evaluate Architectural Styles

| Style | Best For | Avoid When |
|-------|----------|------------|
| **Modular Monolith** | Small teams, rapid iteration | Multiple deploy cadences |
| **Microservices** | Large teams, independent scaling | Simple CRUD apps |
| **Event-Driven** | Async workflows, decoupling | Strong consistency needed |
| **CQRS** | Complex reads, different read/write shapes | Simple CRUD |
| **Hexagonal** | Business logic isolation | Simple scripts |
| **Serverless** | Variable load, low ops overhead | Long-running processes |
| **Edge Computing** | Low latency, Geo-distribution | Stateful workloads |

### Step 4: Architecture Decision Records (ADRs)
Document EACH significant decision:

```markdown
# ADR-{NNN}: {Title}

## Status
{Proposed | Accepted | Deprecated | Superseded}

## Context
{What problem are we solving? What factors influence this decision?}

## Decision
{What are we doing? Be specific.}

## Rationale
{Why this option over alternatives?}

## Consequences
{What trade-offs are we accepting?}

## Compliance
{How will we verify this decision is followed?}

## Alternatives Considered
| Option | Pros | Cons | Why Not Chosen |
|--------|------|------|----------------|
| A | ... | ... | ... |
| B | ... | ... | ... |
```

### Step 5: Interface Contracts
Define how components communicate BEFORE implementation:

```typescript
// API Contract (OpenAPI 3.x example)
interface CheckoutService {
  POST /checkout
    Request: { cartId, paymentMethod, shippingAddress }
    Response: { orderId, status, totalAmount }
    Errors: 400 (invalid cart), 402 (payment failed), 409 (inventory conflict)
}
```

**Contract rules**:
- Define schemas first (OpenAPI, GraphQL, protobuf)
- Include error types and status codes
- Specify pagination patterns
- Document idempotency guarantees
- Include rate limiting and auth requirements

### Step 6: Trade-off Analysis Matrix

| Decision | Option A | Option B | Winner | Rationale |
|----------|----------|----------|--------|-----------|
| Database | PostgreSQL | MongoDB | PostgreSQL | Team expertise + consistency needs |
| Cache | Redis | Memcached | Redis | Data structures + persistence |
| Queue | RabbitMQ | Kafka | RabbitMQ | Lower complexity, sufficient throughput |
| Deploy | Docker + VMs | Serverless | Serverless | Variable load, lower ops |

### Step 7: Design Review
Run the design through this checklist:

- [ ] All requirements traceable to architecture decisions
- [ ] Non-functional requirements explicitly addressed
- [ ] Trade-offs documented (not hidden)
- [ ] ADRs written for significant decisions
- [ ] Interface contracts defined
- [ ] Failure modes identified (circuit breakers, retries, fallbacks)
- [ ] Scalability limits understood and documented
- [ ] Security considerations addressed
- [ ] Observability plan (metrics, traces, logs)
- [ ] Deployment and rollback strategy
- [ ] Cost estimate for infrastructure
- [ ] Migration path from current architecture (if applicable)

## Output
- System architecture diagram (ASCII or textual)
- ADR documents for key decisions
- Interface contracts (API, events, data)
- Trade-off analysis matrix
- Design review with findings and recommendations
- Implementation recommendations (order of execution)

## Quality Gates
- Every significant decision has an ADR
- Every interface has a contract definition
- Every trade-off is explicitly documented
- Requirements trace to decisions
- Failure modes are identified
- Migration path exists for evolving systems
