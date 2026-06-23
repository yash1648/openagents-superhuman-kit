---
name: agent-orchestration
description: "Multi-agent orchestration workflow for composing multiple specialist agents into coordinated execution plans with shared context and state management"
---
# Skill: Agent Orchestration

## Goal
Execute complex tasks by dynamically composing multiple specialist agents into coordinated workflows — with shared context, dependency management, and state synchronization.

## Use This Skill When
- A task requires 3+ different capabilities (research + design + code + test)
- Multiple independent workstreams can run in parallel
- You need to coordinate agents working on the same goal
- The task spans multiple domains (frontend + backend + infra)
- Quality demands iterative refinement with review gates

## Do Not Use This Skill When
- The task is a single, well-understood operation
- A single agent can handle the entire task
- The overhead of coordination exceeds the benefit

## Inputs
- Task description and objectives
- Available agents and their capabilities
- Constraints (timeline, dependencies, quality requirements)

## Steps

### Step 1: Task Decomposition
Analyze the task into composable units:

```markdown
## Task Decomposition

### Primary Capabilities Needed
- {capability 1} → {best agent}
- {capability 2} → {best agent}
- {capability 3} → {best agent}

### Dependencies Between Capabilities
- {capability 2} depends on output of {capability 1}
- {capability 3} is independent of {1} and {2}

### Parallelization Opportunities
- {capability A} and {capability B} can run in parallel
- {capability C} must wait for both
```

### Step 2: Choose Orchestration Pattern

| Pattern | Composition | Best For |
|---------|-------------|----------|
| **Sequential Pipeline** | A → B → C | Linear dependencies |
| **Parallel Fan-Out** | A → (B,C,D) → E | Independent workstreams |
| **Research → Design → Execute** | R → D → (B,C) → T | High-uncertainty tasks |
| **Collaborative Build** | A+B → review → A+B+ refine | Complex coordinated work |
| **Competitive Evaluation** | (A,B,C) → D selects | Critical decisions |
| **Pipeline with Review Gates** | A → review → B → review → C | High quality bar |

### Step 3: Define Context Protocol

How context flows between agents:

```markdown
## Context Flow

### Shared Session Context
{initial requirements, constraints, preferences}

### Agent-Specific Input

**Agent A** receives:
- Shared context
- Task-specific instructions: {details}

**Agent B** receives:
- Shared context
- Agent A output: {specific deliverable from A}
- Instructions: {how to use A's output}

### Handoff Criteria

| From | To | Criteria | Validation |
|------|----|----------|------------|
| Agent A | Agent B | {what A must produce} | {how to check} |
| Agent B | Agent C | {what B must produce} | {how to check} |
```

### Step 4: Establish Shared State

Create a shared context file that all agents can read/write:

```markdown
# Shared Context: {task-name}

## Objective
{the shared goal}

## Current State
### Completed
- [x] {task} — by {agent} — {timestamp}

### In Progress
- [ ] {task} — {agent}

### Blocked
- [ ] {task} — blocked by {dependency}

## Artifacts
| Artifact | Location | Owner |
|----------|----------|-------|
| {design doc} | {path} | Agent A |
| {contracts} | {path} | Agent B |

## Decisions Made
- {decision} — {rationale}
```

### Step 5: Execute with Coordination

```javascript
// Phase 1: Parallel (if applicable)
const results = await Promise.all([
  task(subagent_type="AgentA", description="Task 1", prompt=contextA),
  task(subagent_type="AgentB", description="Task 2", prompt=contextB)
]);

// Phase 2: Merge and handoff
const mergedContext = merge(results[0], results[1], sharedContext);
const resultC = await task(subagent_type="AgentC", description="Task 3", prompt=mergedContext);

// Phase 3: Quality gate
const review = await task(subagent_type="CodeReviewer", description="Review", prompt=mergedContext);
```

### Step 6: Synchronization & Conflict Resolution

| Conflict Type | Resolution |
|---------------|------------|
| File conflicts | Sequential execution on same files |
| Dependency conflicts | Block until dependency met |
| Design contradictions | Flag for human decision |
| Resource contention | Queue and serialize |

### Step 7: Completion & Handoff

```markdown
## Orchestration Complete

### Agents Involved
- {agent} — {status}
- {agent} — {status}

### Artifacts Produced
- {artifact} — {location}

### Pending Items
- {anything left unfinished}

### Lessons Learned
- {what to repeat}
- {what to avoid}
```

## Output
- Coordinated multi-agent execution plan
- Shared context file for all agents
- Handoff validation at each stage
- Conflict resolution for parallel work
- Completion report with artifacts

## Example: Full Stack Feature

```
Task: "Add user profile page with avatar upload"
Agents: ResearchAgent, APIDesigner, OpenFrontendSpecialist, CoderAgent, TestEngineer

Step 1: ResearchAgent → Research avatar upload patterns
Step 2: APIDesigner → Design upload API contract
Step 3: 
  Parallel:
    - OpenFrontendSpecialist → Design profile UI 
    - CoderAgent → Implement upload API
Step 4: TestEngineer → Test API + UI integration
Step 5: CodeReviewer → Review all code
```
