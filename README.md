# 🧠 OpenAgents Super-Human Kit

**Make ANY model outperform Claude Fable 5 in OpenAgents Control.**

This kit adds **35+ components** that transform OpenAgents Control from a single-agent task executor into a super-human multi-agent system. The secret: we don't rely on model intelligence — we enforce super-human discipline at the **system level** through a runtime MCP server, verified reasoning skills, and a planner→executor→reflector harness that any model can use.

## Cross-Platform Support

| Platform | Status | Notes |
|----------|--------|-------|
| 🐧 **Linux** | ✅ **Full support** | All scripts native |
| 🍎 **macOS** | ✅ **Full support** | All scripts native |
| 🪟 **Windows (native)** | ✅ **Full support** | Python scripts + `.bat` wrappers |
| 🪟 **Windows (WSL)** | ✅ **Full support** | Same as Linux |

All core scripts are **pure Python 3** (stdlib only) and work on any platform with Python 3.9+.

## The Strategy: System Over Model

Fable 5 is a $10/$50-per-million-token model that reasons well on its own.
Our system makes *any* model (Haiku, Sonnet, Llama, Opus, whatever) outperform Fable 5 through:

| Advantage | Fable 5 | Our System |
|-----------|---------|------------|
| Per-turn discipline | Optional good habits | **Enforced** via MCP `think()` tool |
| Self-verification | Does it voluntarily | **Mandated** via MCP `verify()` gate |
| Checkpointing | None | `checkpoint()` — crash = pause |
| Context management | Raw context window | `digest()` — compress, never lose the plan |
| Cross-session memory | None | `learn()` — persistent knowledge |
| Planner→Executor→Reflector | Model does it implicitly | `harness` CLI — explicit, verifiable loop |
| Architecture | Single model | Multi-agent collective with MCP tools |

---

## 🏗️ Architecture

```
                    ┌──────────────────────┐
                    │     Your Request      │
                    └──────────┬───────────┘
                               │
                    ┌──────────▼───────────┐
                    │    ANY Model 🧠      │
                    │ (weak or strong)     │
                    └──────────┬───────────┘
                               │
                    ┌──────────▼───────────┐
                    │  Super-Human Runtime │
                    │  ┌─────────────────┐ │
                    │  │   MCP Server    │ │
                    │  │ think/plan/     │ │
                    │  │ checkpoint/     │ │
                    │  │ digest/verify/  │ │
                    │  │ learn           │ │
                    │  └────────┬────────┘ │
                    │           │          │
                    │  ┌────────▼────────┐ │
                    │  │   Agent Harness │ │
                    │  │ Planner→Exec→   │ │
                    │  │ →Reflector      │ │
                    │  │ (crash=resume)  │ │
                    │  └─────────────────┘ │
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

### 🔥 Super-Human Runtime (The Fable 5 Killer)

**MCP Server** — The core innovation. A JSON-RPC 2.0 server that runs as an OpenAgents Control MCP plugin and provides 6 tools that enforce super-human discipline on ANY model:

| Tool | What It Enforces | Why It Beats Fable 5 |
|------|-----------------|---------------------|
| **think** | ACKNOWLEDGE → OBSERVE → EXECUTE → VERIFY per turn | Fable 5 does this voluntarily; our system *forces* it |
| **plan** | Decompose goal into ordered, checkpointed steps | Fable 5 plans implicitly; we make it explicit and resumable |
| **checkpoint** | Save/restore state at every step | Fable 5 has none — crash = total loss |
| **digest** | Compress history, preserve plan + decisions | Fable 5's context grows unbounded |
| **verify** | 5-phrase verification gate before "done" | Fable 5 verifies sometimes; we require it every time |
| **learn** | Cross-session persistent memory | Fable 5 has zero memory between sessions |

**Agent Harness** — Planner→Executor→Reflector loop with full checkpointing:

| Command | What It Does |
|---------|-------------|
| `plan "goal" --type code` | Decompose goal into verified steps |
| `execute --plan-id X` | Get next step with action + verify criteria |
| `complete --plan-id X --step N` | Mark step done, auto-advance to next |
| `resume <plan-id>` | Recover from crash — picks up where you left off |
| `verify <plan-id>` | Run completion checks against all criteria |
| `reflect <plan-id>` | Generate learnings from completed steps |
| `status [plan-id]` | Show plan progress or list all plans |

### 🧠 5 Super-Human Reasoning Skills

| Skill | Fable 5 Equivalent | What It Makes Any Model Do |
|-------|-------------------|---------------------------|
| `superhuman-think` | fable-think | ACKNOWLEDGE → OBSERVE → EXECUTE → VERIFY on every turn |
| `superhuman-code` | fable-code | Read → Understand → Plan → Write → Verify → Iterate |
| `superhuman-debug` | fable-debug | OBSERVE → INVESTIGATE → HYPOTHESIZE → ROOT CAUSE → FIX → VERIFY |
| `superhuman-architect` | fable-architect | UNDERSTAND → DESIGN → VERTICAL SLICE → VERIFY → ITERATE |
| `superhuman-verify` | fable-verify | should be · to verify · to ensure · to confirm · to make sure |

### ⚡ Runtime Tools (8 executable scripts)

| Tool | Linux/macOS | Windows | Super-Power |
|------|-------------|---------|-------------|
| **harness** | `bin/harness` | `bin\\harness.bat` | Planner→Executor→Reflector loop with checkpoint/resume |
| **orchestrate** | `bin/orchestrate` | `bin\\orchestrate.bat` | Quick wrapper — plan + execute in one command |
| **self-heal** | `bin/self-heal` | `bin\\self-heal.bat` | Monitors executions, detects failures, auto-fixes |
| **agent-gen** | `bin/agent-gen` | `bin\\agent-gen.bat` | Generates new specialist agents from templates |
| **composer** | `bin/composer` | `bin\\composer.bat` | Reads composition plans and chains agents |
| **memory** | `bin/memory` | `bin\\memory.bat` | Cross-session persistent knowledge store |
| **validate** | `bin/validate` | `bin\\validate.bat` | Validates ALL agent/skill/context files |
| **superhuman-health** | `bin/superhuman-health` | `bin\\superhuman-health.bat` | Health dashboard with scoring |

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

## 🚀 Installation

### Prerequisites

- **OpenAgents Control** installed (any version)
- **Python 3.9+** (for MCP server, agent harness, and all runtime tools)
- **Git** (for version control)

### Quick Install (Cross-Platform)

```bash
# Clone the kit
git clone https://github.com/YOUR_USER/openagents-superhuman-kit.git
cd openagents-superhuman-kit

# Install with Python (all platforms)
python3 install.py

# Or use the platform-specific launcher:
# Linux/macOS:
./install.sh
# Windows:
install.bat
```

### Custom Install Path

```bash
# Linux/macOS:
OAC_DIR=/path/to/.opencode python3 install.py

# Windows (PowerShell):
$env:OAC_DIR="C:\Users\me\.opencode"
python install.py

# Windows (CMD):
set OAC_DIR=C:\Users\me\.opencode
python install.py
```

### Pip Install (Developer)

```bash
# Editable install for development:
pip install -e ".[dev]"

# Or directly from the project:
pip install .
```

### Post-Install: Register the MCP Server

Create or update `~/.config/opencode/opencode.jsonc` (Linux/macOS) or `%APPDATA%\opencode\opencode.jsonc` (Windows):

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "mcpServers": {
    "superhuman": {
      "command": "python3",
      "args": ["/home/YOUR_USER/.opencode/mcp/superhuman_server.py"],
      "env": { "KIT_DIR": "/home/YOUR_USER/.opencode" },
      "tools": [
        { "name": "think", "description": "Forces per-turn reasoning: ACKNOWLEDGE → OBSERVE → EXECUTE → VERIFY" },
        { "name": "plan", "description": "Decomposes goals into ordered, checkpointed steps" },
        { "name": "checkpoint", "description": "Saves/restores execution state. Crash = pause." },
        { "name": "digest", "description": "Compresses conversation history, preserves the plan" },
        { "name": "verify", "description": "Mandatory verification gate before declaring done" },
        { "name": "learn", "description": "Cross-session persistent memory" }
      ]
    }
  }
}
```

On **Windows**, the path would use the appropriate user directory:
```jsonc
"args": ["C:\\Users\\YOUR_USER\\.opencode\\mcp\\superhuman_server.py"]
```

### Verify Installation

```bash
# Run the health dashboard
python3 bin/superhuman-health
# On Windows: python bin\superhuman-health

# Or use the platform launcher:
# Linux/macOS:
./bin/superhuman-health
# Windows:
bin\superhuman-health.bat

# Expected output:
# 🧠 SUPER-HUMAN HEALTH DASHBOARD
# 🟢 SUPER-HUMAN (100.0%)
# 100/100 points
```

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

Or use the agent generator:
```bash
# Linux/macOS:
python3 bin/agent_gen.py SecurityAuditor code
# Windows:
python bin\agent_gen.py SecurityAuditor code
```

### Add a new skill
1. Create `skills/{name}/SKILL.md`
2. Add to `manifest.json`
3. Reference from agent prompts

---

## 📋 Requirements

- OpenAgents Control v1.0.0+
- Python 3.9+ (all platforms)
- Git (for version control)

**No external Python dependencies** — all scripts use Python stdlib only.

---

## 📊 Fable 5 Comparison

| Capability | Fable 5 (model) | Our System (any model + runtime) |
|------------|-----------------|----------------------------------|
| Per-turn reasoning | Optional (model-dependent) | **Enforced** via MCP `think()` tool |
| Self-verification | Does it voluntarily | **Mandated** via MCP `verify()` gate |
| Crash recovery | None | `checkpoint()` — resume from last save |
| Context management | Raw window (bounded) | `digest()` — plan stays visible, history compresses |
| Cross-session memory | Zero | `learn()` — every session builds on past |
| Execution plan | Implicit in model's head | `plan()` — explicit, written, verifiable |
| Cost | $10/$50 per Mtok | Whatever your model costs |
| Evolution | Static model | Self-improving system |
| Transparency | Black box reasoning | Every step logged and verifiable |

---

## 🤝 Contributing

1. Fork the repository
2. Install development dependencies: `pip install -e ".[dev]"`
3. Run tests: `python -m pytest`
4. Run linting: `ruff check .`
5. Submit a pull request

All code must be cross-platform (Linux, macOS, Windows). Python stdlib preferred.

---

## 📄 License

MIT — Free to use, modify, and distribute.
