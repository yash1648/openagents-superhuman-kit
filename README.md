# 🧠 OpenAgents Super-Human Kit

**Turn your OpenAgents Control into a self-evolving, multi-agent orchestration system.**

This kit adds **16 components** that layer onto OpenAgents Control (OAC), transforming it from a single-agent task executor into a dynamic multi-agent system that researches, designs, implements, tests, optimizes, and **improves itself over time**.

---

## 🏗️ Architecture

```
                    ┌──────────────────────┐
                    │     Your Request      │
                    └──────────┬───────────┘
                               │
                    ┌──────────▼───────────┐
                    │    OpenAgent 🧠      │
                    │ (Routes decisions)   │
                    └──────────┬───────────┘
                               │
          ┌────────────────────┼────────────────────┐
          │                    │                     │
  ┌───────▼───────┐   ┌───────▼───────┐    ┌───────▼──────────┐
  │  Simple Task  │   │ Complex Task  │    │ System Evolution │
  │ (direct exec) │   │   ║           │    │                  │
  └───────┬───────┘   │   ║           │    │ SelfImprovement  │
          │           │   ▼           │    │ Agent 🔄         │
          │           │ DecisionAgent │    │ (learns from     │
          │           │ (composes)    │    │  every output)   │
          │           └───────┬───────┘    └──────────────────┘
          │                   │
          │    ┌──────────────┼──────────────┐
          │    │              │              │
          ▼    ▼              ▼              ▼
    ┌─────────┐  ┌────────────┐  ┌──────────────────┐
    │Research │  │Architecture│  │   Performance    │
    │ Agent   │──│  Planner   │──│   Auditor        │
    └─────────┘  └────────────┘  └──────────────────┘
                      │
               ┌──────▼──────┐
               │ APIDesigner │
               └──────┬──────┘
                      │
    ┌─────────────────┼─────────────────┐
    │                 │                  │
    ▼                 ▼                  ▼
┌──────────┐   ┌──────────┐   ┌────────────────┐
│ Coder    │   │ Frontend │   │ Other Specialist│
│ Agent    │   │ Specialist│   │ Agents         │
└────┬─────┘   └──────────┘   └────────────────┘
     │
┌────▼─────┐   ┌───────────────┐
│TestEngineer│  │  BuildAgent   │
└────────────┘  └───────────────┘
```

---

## 🎯 What's Included

### ⚡ Runtime Tools (5 executable scripts)

| Tool | Command | Super-Power |
|------|---------|-------------|
| **self-heal** | `./bin/self-heal --watch` | Continuously monitors executions, detects failures, auto-fixes agents/skills/context |
| **agent-gen** | `./bin/agent-gen <name> <category>` | Dynamically generates new specialist agents from templates |
| **composer** | `./bin/composer plan.json` | Reads composition plans and chains agents programmatically |
| **memory** | `./bin/memory query <term>` | Cross-session persistent knowledge store with search |
| **validate** | `./bin/validate` | Validates ALL agent/skill/context files for correctness |

### 🧠 Commands (3 workflow commands)

| Command | Description |
|---------|-------------|
| `superheal` | Triggers self-healing pipeline (scan → detect → fix → verify → log) |
| `upgrade-self` | Triggers evolution pipeline (analyze → generate → validate → integrate) |
| `compose` | Creates and executes multi-agent orchestration plans |

### Meta-Orchestrators (2)

| Agent | What It Does | Super-Power |
|-------|-------------|-------------|
| **DecisionAgent** 🧠 | Analyzes task requirements and dynamically composes the optimal multi-agent workflow | Automatically chains ResearchAgent → ArchitecturePlanner → APIDesigner → CoderAgent → TestEngineer for complex features |
| **SelfImprovementAgent** 🔄 | Reviews every execution, detects failure patterns, and improves context/skills/agents | System gets smarter with every task — never makes the same mistake twice |

### Specialist Agents (4)

| Agent | What It Does | Best For |
|-------|-------------|----------|
| **ResearchAgent** 🔍 | Multi-source deep research — web + docs + codebase + external libraries → synthesized recommendation | Unfamiliar technologies, evaluating alternatives, troubleshooting |
| **ArchitecturePlanner** 📐 | System architecture design with ADR documentation, trade-off analysis, domain modeling | New systems, major refactors, technology migrations |
| **APIDesigner** 🔌 | Schema-first API contract design — OpenAPI, GraphQL, or protobuf with complete error contracts | New endpoints, service integrations, API documentation |
| **PerformanceAuditor** ⚡ | Bottleneck isolation, N+1 detection, caching strategy, profiling, regression prevention | Slow endpoints, load testing, optimization |

### Skills (5)

| Skill | Purpose |
|-------|---------|
| `deep-research` | Multi-source research workflow with parallel collection and credibility ranking |
| `knowledge-graph` | Project dependency mapping and impact analysis |
| `architecture-design` | Architecture methodology with ADRs and trade-off matrices |
| `agent-orchestration` | Multi-agent collaboration with shared context and state management |
| `self-improvement` | System evolution from execution analysis |

### Context Standards (5)

| Standard | Purpose |
|----------|---------|
| `system-design.md` | Architecture patterns, trade-off framework, design review checklist |
| `performance-patterns.md` | Bottleneck diagnosis, caching strategies, optimization workflow |
| `research-methodology.md` | Multi-source verification, source credibility, external library research |
| `memory-system.md` | Cross-session knowledge persistence — never forgets past learnings |
| `reinforcement-learning.md` | User feedback capture — learns from every correction |

---

## 📦 Installation

### Prerequisites
- OpenAgents Control (OAC) installed
- Your `.opencode/` directory at `~/.opencode/` (default)

### Install

```bash
# Clone the kit
git clone https://github.com/YOUR_USER/openagents-superhuman-kit.git
cd openagents-superhuman-kit

# Run installer
chmod +x install.sh
./install.sh

# Or specify custom OAC path:
OAC_DIR=/path/to/.opencode ./install.sh
```

### Manual Install
Copy the files into your `.opencode/` directory:

```bash
cp -r agent/*    ~/.opencode/agent/
cp -r skills/*   ~/.opencode/skills/
cp -r context/*  ~/.opencode/context/
```

Then register the new agents in `.opencode/config/agent-metadata.json` (see `manifest.json`).

---

## 🚀 Usage Examples

### Example 1: Research + Build
```
"Implement a secure file upload system with virus scanning"
```

**What happens**: DecisionAgent analyzes the task → chains:
1. **ResearchAgent** 🔍 — researches file upload patterns, virus scanning APIs
2. **ArchitecturePlanner** 📐 — designs the upload architecture
3. **APIDesigner** 🔌 — designs the upload API contract
4. **CoderAgent** 💻 — implements the backend + frontend
5. **TestEngineer** 🧪 — writes upload + security tests
6. **PerformanceAuditor** ⚡ — validates upload performance
7. **SelfImprovementAgent** 🔄 — logs lessons learned

### Example 2: Performance Fix
```
"The checkout endpoint is slow, p95 is 2 seconds"
```

1. **PerformanceAuditor** ⚡ — profiles, finds N+1 query
2. **CoderAgent** 💻 — implements batching fix
3. **PerformanceAuditor** ⚡ — re-verifies (p95 now 150ms)
4. **SelfImprovementAgent** 🔄 — adds N+1 detection pattern

### Example 3: API Design
```
"Create a REST API for our billing system"
```

1. **ArchitecturePlanner** 📐 — designs billing context boundaries
2. **APIDesigner** 🔌 — creates OpenAPI spec with error contracts
3. **CodeReviewer** — reviews contract for consistency
4. **SelfImprovementAgent** 🔄 — saves API patterns for future

---

## 🔬 Composition Patterns

The DecisionAgent supports these orchestration patterns:

| Pattern | Agents | Best For |
|---------|--------|----------|
| **Sequential Pipeline** | A → B → C | Linear dependencies |
| **Parallel Fan-Out** | A → (B,C) → D | Independent workstreams |
| **Research → Design → Build** | R → D → (B,F) → T | High-uncertainty features |
| **Collaborative Build** | A+B → review → refine | Complex coordinated work |
| **Competitive Evaluation** | (A,B,C) → D selects | Critical decisions |
| **Review Gates** | A → review → B → review → C | High quality bar |

---

## 🔧 Extending

### Add a new specialist agent
1. Create `agent/subagents/{category}/{name}.md`
2. Update `manifest.json` inventory
3. DecisionAgent will auto-discover it

### Add a new skill
1. Create `skills/{name}/SKILL.md`
2. Add to `manifest.json`
3. Reference from agent prompts

---

## 📋 Requirements

- OpenAgents Control v1.0.0+
- Bash (for installer)
- Git (for version control)

---

## 📄 License

MIT — Free to use, modify, and distribute.
