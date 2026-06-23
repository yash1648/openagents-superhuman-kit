#!/usr/bin/env bash
set -euo pipefail

# ╔══════════════════════════════════════════════════════════════╗
# ║  OpenAgents Super-Human Kit — Installer                      ║
# ║  Merges super-human agents, skills, and context into OAC      ║
# ╚══════════════════════════════════════════════════════════════╝

KIT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OAC_DIR="${OAC_DIR:-${HOME}/.opencode}"

# Colors
RED='\033[0;31m'; GREEN='\033[0;32m'; YELLOW='\033[1;33m'; CYAN='\033[0;36m'; NC='\033[0m'

echo -e "${CYAN}╔══════════════════════════════════════════════════╗${NC}"
echo -e "${CYAN}║   OpenAgents Super-Human Kit Installer          ║${NC}"
echo -e "${CYAN}╚══════════════════════════════════════════════════╝${NC}"
echo ""

# ── Detect OAC ──────────────────────────────────────────────
if [ ! -d "$OAC_DIR" ]; then
    echo -e "${YELLOW}⚠ OAC not found at ${OAC_DIR}${NC}"
    echo -e "  Set OAC_DIR env var to your .opencode path."
    echo -e "  Usage: OAC_DIR=/path/to/.opencode ./install.sh"
    exit 1
fi

echo -e "${GREEN}✓ OAC detected at: ${OAC_DIR}${NC}"
echo ""

# ── Confirm ─────────────────────────────────────────────────
echo -e "This will install into: ${CYAN}${OAC_DIR}${NC}"
echo -e "  • ${CYAN}6${NC} new subagents"
echo -e "  • ${CYAN}5${NC} new skills (original)"
echo -e "  • ${CYAN}5${NC} new super-human skills"
echo -e "  • ${CYAN}5${NC} new context standards"
echo -e "  • ${CYAN}2${NC} meta-orchestrators"
echo -e "  • ${CYAN}1${NC} MCP server (6 runtime tools)"
echo -e "  • ${CYAN}2${NC} runtime harnesses + health dashboard"
echo ""
echo -ne "${YELLOW}Continue? [Y/n]${NC} "
read -r REPLY
if [[ ! "$REPLY" =~ ^[Yy]?$ ]]; then
    echo -e "${RED}Aborted.${NC}"
    exit 0
fi

# ── Copy Files ──────────────────────────────────────────────
echo ""
echo -e "${CYAN}Installing OpenAgent core (super-human enabled)...${NC}"
mkdir -p "$OAC_DIR/agent/core"
cp "$KIT_DIR/agent/core/openagent.md" "$OAC_DIR/agent/core/" && echo -e "  ${GREEN}✅${NC} openagent.md (super-human)" || echo -e "  ${YELLOW}⚠${NC} openagent.md (skipped)"

echo ""
echo -e "${CYAN}Installing subagents...${NC}"

mkdir -p "$OAC_DIR/agent/subagents/core"
cp "$KIT_DIR/agent/subagents/core/research-agent.md" "$OAC_DIR/agent/subagents/core/" 2>/dev/null && echo -e "  ${GREEN}✅${NC} research-agent.md" || echo -e "  ${YELLOW}⚠${NC} research-agent.md (skipped)"

mkdir -p "$OAC_DIR/agent/subagents/development"
cp "$KIT_DIR/agent/subagents/development/architecture-planner.md" "$OAC_DIR/agent/subagents/development/" 2>/dev/null && echo -e "  ${GREEN}✅${NC} architecture-planner.md" || echo -e "  ${YELLOW}⚠${NC} architecture-planner.md (skipped)"
cp "$KIT_DIR/agent/subagents/development/api-designer.md" "$OAC_DIR/agent/subagents/development/" 2>/dev/null && echo -e "  ${GREEN}✅${NC} api-designer.md" || echo -e "  ${YELLOW}⚠${NC} api-designer.md (skipped)"

mkdir -p "$OAC_DIR/agent/subagents/code"
cp "$KIT_DIR/agent/subagents/code/performance-auditor.md" "$OAC_DIR/agent/subagents/code/" 2>/dev/null && echo -e "  ${GREEN}✅${NC} performance-auditor.md" || echo -e "  ${YELLOW}⚠${NC} performance-auditor.md (skipped)"

mkdir -p "$OAC_DIR/agent/subagents/meta"
cp "$KIT_DIR/agent/subagents/meta/decision-agent.md" "$OAC_DIR/agent/subagents/meta/" 2>/dev/null && echo -e "  ${GREEN}✅${NC} decision-agent.md" || echo -e "  ${YELLOW}⚠${NC} decision-agent.md (skipped)"
cp "$KIT_DIR/agent/subagents/meta/self-improvement-agent.md" "$OAC_DIR/agent/subagents/meta/" 2>/dev/null && echo -e "  ${GREEN}✅${NC} self-improvement-agent.md" || echo -e "  ${YELLOW}⚠${NC} self-improvement-agent.md (skipped)"

echo ""
echo -e "${CYAN}Installing skills...${NC}"

for skill in deep-research knowledge-graph architecture-design agent-orchestration self-improvement; do
    mkdir -p "$OAC_DIR/skills/$skill"
    cp "$KIT_DIR/skills/$skill/SKILL.md" "$OAC_DIR/skills/$skill/" 2>/dev/null && echo -e "  ${GREEN}✅${NC} $skill" || echo -e "  ${YELLOW}⚠${NC} $skill (skipped)"
done

echo ""
echo -e "${CYAN}Installing context standards...${NC}"

for ctx in system-design performance-patterns research-methodology memory-system reinforcement-learning; do
    cp "$KIT_DIR/context/core/standards/${ctx}.md" "$OAC_DIR/context/core/standards/" 2>/dev/null && echo -e "  ${GREEN}✅${NC} ${ctx}.md" || echo -e "  ${YELLOW}⚠${NC} ${ctx}.md (skipped)"
done

echo ""
echo -e "${CYAN}Installing runtime tools...${NC}"

mkdir -p "$OAC_DIR/bin"
for tool in self-heal agent-gen composer memory validate; do
    cp "$KIT_DIR/bin/${tool}" "$OAC_DIR/bin/" && chmod +x "$OAC_DIR/bin/${tool}" && echo -e "  ${GREEN}✅${NC} ${tool}" || echo -e "  ${YELLOW}⚠${NC} ${tool} (skipped)"
done

mkdir -p "$OAC_DIR/command"
for cmd in superheal upgrade-self compose; do
    cp "$KIT_DIR/commands/${cmd}.md" "$OAC_DIR/command/" && echo -e "  ${GREEN}✅${NC} ${cmd}" || echo -e "  ${YELLOW}⚠${NC} ${cmd} (skipped)"
done

echo ""
echo -e "${CYAN}Installing MCP server...${NC}"
mkdir -p "$OAC_DIR/mcp"
cp "$KIT_DIR/mcp/superhuman_server.py" "$OAC_DIR/mcp/" && chmod +x "$OAC_DIR/mcp/superhuman_server.py" && echo -e "  ${GREEN}✅${NC} superhuman_server.py" || echo -e "  ${YELLOW}⚠${NC} superhuman_server.py (skipped)"
cp "$KIT_DIR/mcp/superhuman.json" "$OAC_DIR/mcp/" && echo -e "  ${GREEN}✅${NC} superhuman.json" || echo -e "  ${YELLOW}⚠${NC} superhuman.json (skipped)"

echo ""
echo -e "${CYAN}Installing super-human runtime harnesses...${NC}"
mkdir -p "$OAC_DIR/bin"
for tool in harness orchestrate superhuman-health; do
    cp "$KIT_DIR/bin/${tool}" "$OAC_DIR/bin/" && chmod +x "$OAC_DIR/bin/${tool}" && echo -e "  ${GREEN}✅${NC} ${tool}" || echo -e "  ${YELLOW}⚠${NC} ${tool} (skipped)"
done

echo ""
echo -e "${CYAN}Installing MCP config example...${NC}"
cp "$KIT_DIR/mcp/opencode.jsonc.example" "$OAC_DIR/mcp/" && echo -e "  ${GREEN}✅${NC} opencode.jsonc.example" || echo -e "  ${YELLOW}⚠${NC} opencode.jsonc.example (skipped)"

echo ""
echo -e "${CYAN}Installing super-human reasoning skills...${NC}"
for skill in superhuman-think superhuman-code superhuman-debug superhuman-architect superhuman-verify; do
    mkdir -p "$OAC_DIR/skills/${skill}"
    cp "$KIT_DIR/skills/${skill}/SKILL.md" "$OAC_DIR/skills/${skill}/" && echo -e "  ${GREEN}✅${NC} ${skill}" || echo -e "  ${YELLOW}⚠${NC} ${skill} (skipped)"
done

# ── Verify ──────────────────────────────────────────────────
echo ""
echo -e "${CYAN}Verifying installation...${NC}"
MISSING=0

check() {
    if [ -f "$1" ]; then echo -e "  ${GREEN}✓${NC} $2"; else echo -e "  ${RED}✗${NC} $2 (missing)"; MISSING=$((MISSING+1)); fi
}

echo -e "  ${YELLOW}Subagents:${NC}"
check "$OAC_DIR/agent/core/openagent.md" "OpenAgent (super-human)"
check "$OAC_DIR/agent/subagents/core/research-agent.md" "ResearchAgent"
check "$OAC_DIR/agent/subagents/development/architecture-planner.md" "ArchitecturePlanner"
check "$OAC_DIR/agent/subagents/development/api-designer.md" "APIDesigner"
check "$OAC_DIR/agent/subagents/code/performance-auditor.md" "PerformanceAuditor"
check "$OAC_DIR/agent/subagents/meta/decision-agent.md" "DecisionAgent (meta-orchestrator)"
check "$OAC_DIR/agent/subagents/meta/self-improvement-agent.md" "SelfImprovementAgent"

echo -e "  ${YELLOW}Skills:${NC}"
check "$OAC_DIR/skills/deep-research/SKILL.md" "deep-research"
check "$OAC_DIR/skills/knowledge-graph/SKILL.md" "knowledge-graph"
check "$OAC_DIR/skills/architecture-design/SKILL.md" "architecture-design"
check "$OAC_DIR/skills/agent-orchestration/SKILL.md" "agent-orchestration"
check "$OAC_DIR/skills/self-improvement/SKILL.md" "self-improvement"

echo -e "  ${YELLOW}Super-Human Skills:${NC}"
check "$OAC_DIR/skills/superhuman-think/SKILL.md" "superhuman-think"
check "$OAC_DIR/skills/superhuman-code/SKILL.md" "superhuman-code"
check "$OAC_DIR/skills/superhuman-debug/SKILL.md" "superhuman-debug"
check "$OAC_DIR/skills/superhuman-architect/SKILL.md" "superhuman-architect"
check "$OAC_DIR/skills/superhuman-verify/SKILL.md" "superhuman-verify"

echo -e "  ${YELLOW}MCP Runtime:${NC}"
check "$OAC_DIR/mcp/superhuman_server.py" "MCP server (superhuman)"
check "$OAC_DIR/mcp/superhuman.json" "MCP config (superhuman)"
check "$OAC_DIR/mcp/opencode.jsonc.example" "MCP config example"
check "$OAC_DIR/bin/harness" "harness (executable)"
check "$OAC_DIR/bin/orchestrate" "orchestrate (executable)"
check "$OAC_DIR/bin/superhuman-health" "superhuman-health (executable)"

echo -e "  ${YELLOW}Context:${NC}"
check "$OAC_DIR/context/core/standards/system-design.md" "system-design"
check "$OAC_DIR/context/core/standards/performance-patterns.md" "performance-patterns"
check "$OAC_DIR/context/core/standards/research-methodology.md" "research-methodology"
check "$OAC_DIR/context/core/standards/memory-system.md" "memory-system"
check "$OAC_DIR/context/core/standards/reinforcement-learning.md" "reinforcement-learning"

echo -e "  ${YELLOW}Runtime Tools:${NC}"
check "$OAC_DIR/bin/self-heal" "self-heal (executable)"
check "$OAC_DIR/bin/agent-gen" "agent-gen (executable)"
check "$OAC_DIR/bin/composer" "composer (executable)"
check "$OAC_DIR/bin/memory" "memory (executable)"
check "$OAC_DIR/bin/validate" "validate (executable)"
check "$OAC_DIR/command/superheal.md" "superheal (command)"
check "$OAC_DIR/command/upgrade-self.md" "upgrade-self (command)"
check "$OAC_DIR/command/compose.md" "compose (command)"

# ── Summary ─────────────────────────────────────────────────
echo ""
if [ $MISSING -eq 0 ]; then
    echo -e "${GREEN}╔══════════════════════════════════════════════════╗${NC}"
    echo -e "${GREEN}║   ✅ Installation Complete!                      ║${NC}"
    echo -e "${GREEN}║   34 components installed successfully.          ║${NC}"
    echo -e "${GREEN}╚══════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "  Next steps:"
    echo -e "  1. Update your ${CYAN}agent-metadata.json${NC} (see manifest.json)"
    echo -e "  2. Reload your OAC configuration"
    echo -e "  3. Try: ${CYAN}\"Research best practices for my stack\"${NC}"
    echo ""
    echo -e "  Need help? Run: ${CYAN}cat manifest.json${NC}"
else
    echo -e "${YELLOW}⚠  ${MISSING} component(s) missing. Check paths above.${NC}"
    exit 1
fi
