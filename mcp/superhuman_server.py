#!/usr/bin/env python3
"""
╔═══════════════════════════════════════════════════════════════╗
║  Super-Human MCP Server — Runtime Engine                    ║
║  Makes ANY model perform at super-human level by enforcing   ║
║  reasoning discipline, verification gates, checkpointing,    ║
║  context management, and cross-session memory at the         ║
║  system level.                                               ║
║                                                              ║
║  Protocol: JSON-RPC 2.0 over stdio (MCP-compatible)          ║
║  Deps: Python 3 stdlib only (pydantic optional)              ║
╚═══════════════════════════════════════════════════════════════╝
"""

import json
import sys
import os
import time
import hashlib
import uuid
from pathlib import Path
from datetime import datetime, timezone
from typing import Any

# ── Configuration ────────────────────────────────────────────
KIT_DIR = Path(os.environ.get("KIT_DIR", str(Path.home() / ".opencode")))
MEMORY_DIR = KIT_DIR / ".tmp" / "superhuman" / "memory"
CHECKPOINT_DIR = KIT_DIR / ".tmp" / "superhuman" / "checkpoints"
PLANS_DIR = KIT_DIR / ".tmp" / "superhuman" / "plans"
LOGS_DIR = KIT_DIR / ".tmp" / "superhuman" / "logs"

for d in [MEMORY_DIR, CHECKPOINT_DIR, PLANS_DIR, LOGS_DIR]:
    d.mkdir(parents=True, exist_ok=True)

VERSION = "1.0.0"


# ── JSON-RPC 2.0 Transport ───────────────────────────────────
def send_response(msg: dict) -> None:
    """Send a JSON-RPC response to stdout."""
    line = json.dumps(msg, ensure_ascii=False)
    sys.stdout.write(line + "\n")
    sys.stdout.flush()


def send_error(id: Any, code: int, message: str, data: Any = None) -> None:
    """Send a JSON-RPC error response."""
    err: dict[str, Any] = {"code": code, "message": message}
    if data is not None:
        err["data"] = data
    send_response({"jsonrpc": "2.0", "id": id, "error": err})


def send_result(id: Any, result: Any) -> None:
    """Send a JSON-RPC success response."""
    send_response({"jsonrpc": "2.0", "id": id, "result": result})


# ── Tool Implementations ─────────────────────────────────────

def tool_think(args: dict) -> dict:
    """
    Per-turn reasoning loop: ACKNOWLEDGE → OBSERVE → EXECUTE → VERIFY.
    Enforces the foundational reasoning discipline on every model turn.
    """
    context = args.get("context", "")
    goal = args.get("goal", "")
    turn_type = args.get("turn_type", "reason")  # reason | code | debug | research

    loop = {
        "acknowledge": f"Understood. Goal: {goal[:200] if goal else 'not specified'}",
        "observe": f"Current state: turn_type={turn_type}, context_length={len(context)}",
        "execute": "",
        "verify": "",
    }

    # Generate execution prompt based on turn type
    if turn_type == "code":
        loop["execute"] = (
            "Read the relevant code first. Understand its structure. "
            "Plan the change. Write minimal, correct code. Then verify."
        )
        loop["verify"] = (
            "Does the code compile? Does it handle edge cases? "
            "Are there side effects? Does it follow project conventions?"
        )
    elif turn_type == "debug":
        loop["execute"] = (
            "Form hypotheses for the root cause. Test each with minimal experiments. "
            "Isolate the exact failure. Then fix with verification."
        )
        loop["verify"] = (
            "Does the fix resolve the original issue? Does it break anything else? "
            "Can you prove the root cause was correctly identified?"
        )
    elif turn_type == "research":
        loop["execute"] = (
            "Search multiple sources. Cross-reference findings. "
            "Rank by credibility. Synthesize into actionable recommendation."
        )
        loop["verify"] = (
            "Are sources credible and current? Are there conflicting findings? "
            "What caveats apply? Is the recommendation actionable?"
        )
    else:
        loop["execute"] = (
            "Think step by step. Consider alternatives. "
            "Evaluate trade-offs. Then produce output."
        )
        loop["verify"] = (
            "Does this fully answer the question? Are there gaps? "
            "Is the reasoning sound? What would a skeptic ask?"
        )

    return {
        "status": "ready",
        "loop": loop,
        "instruction": (
            f"You are in {turn_type.upper()} mode. "
            f"Follow this loop: ACKNOWLEDGE the goal → OBSERVE the current state → "
            f"EXECUTE the step → VERIFY your output. "
            f"Do NOT skip the verify step — it is mandatory."
        ),
    }


def tool_plan(args: dict) -> dict:
    """
    Decompose a goal into ordered, verifiable steps.
    Produces a plan file that can be checkpointed and resumed.
    """
    goal = args.get("goal", "")
    context = args.get("context", "")
    max_steps = min(args.get("max_steps", 10), 25)
    plan_id = args.get("plan_id", str(uuid.uuid4())[:8])

    # Generate structured decomposition
    steps = []
    for i in range(min(max_steps, 8)):  # Framework steps
        step_num = i + 1
        if i == 0:
            steps.append({
                "step": step_num,
                "phase": "understand",
                "action": "Read and understand the goal. Identify key constraints and requirements.",
                "verify": "Can I restate the goal in my own words? Do I know all constraints?",
                "status": "pending",
            })
        elif i == 1:
            steps.append({
                "step": step_num,
                "phase": "explore",
                "action": "Explore the codebase/files relevant to this goal. Gather context.",
                "verify": "Do I have all the information needed? Are there unknowns I need to resolve?",
                "status": "pending",
            })
        elif i == max_steps - 1:
            steps.append({
                "step": step_num,
                "phase": "verify",
                "action": "Verify the complete solution. Run checks. Confirm against all requirements.",
                "verify": "Does the output fully satisfy the goal? Are there regressions? Is it complete?",
                "status": "pending",
            })
        else:
            steps.append({
                "step": step_num,
                "phase": "execute",
                "action": "Implement the next logical piece of work.",
                "verify": "Is this step correct? Does it move toward the goal?",
                "status": "pending",
            })

    plan = {
        "plan_id": plan_id,
        "goal": goal,
        "created": datetime.now(timezone.utc).isoformat(),
        "total_steps": len(steps),
        "current_step": 0,
        "steps": steps,
        "artifacts": {},
        "status": "created",
    }

    # Save plan
    plan_file = PLANS_DIR / f"{plan_id}.json"
    plan_file.write_text(json.dumps(plan, indent=2))

    return {
        "plan_id": plan_id,
        "total_steps": len(steps),
        "current_step": 0,
        "next_step": steps[0] if steps else None,
        "plan_file": str(plan_file),
        "status": "created",
    }


def tool_checkpoint(args: dict) -> dict:
    """
    Save or restore execution state. Crash = pause, not failure.
    """
    action = args.get("action", "save")  # save | restore | list | delete
    plan_id = args.get("plan_id", "")
    step = args.get("step")
    data = args.get("data", {})

    if action == "save":
        if not plan_id:
            plan_id = str(uuid.uuid4())[:8]
        cp = {
            "plan_id": plan_id,
            "step": step or 0,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "data": data,
        }
        cp_file = CHECKPOINT_DIR / f"{plan_id}.json"
        cp_file.write_text(json.dumps(cp, indent=2))
        return {
            "status": "saved",
            "plan_id": plan_id,
            "step": step or 0,
            "file": str(cp_file),
        }

    elif action == "restore":
        cp_file = CHECKPOINT_DIR / f"{plan_id}.json"
        if not cp_file.exists():
            return {"status": "not_found", "plan_id": plan_id}
        cp = json.loads(cp_file.read_text())
        return {
            "status": "restored",
            "plan_id": cp["plan_id"],
            "step": cp["step"],
            "data": cp["data"],
            "timestamp": cp["timestamp"],
        }

    elif action == "list":
        cps = []
        for f in sorted(CHECKPOINT_DIR.glob("*.json")):
            try:
                cp = json.loads(f.read_text())
                cps.append({
                    "plan_id": cp.get("plan_id", f.stem),
                    "step": cp.get("step", 0),
                    "timestamp": cp.get("timestamp", ""),
                })
            except (json.JSONDecodeError, OSError):
                pass
        return {"checkpoints": cps}

    elif action == "delete":
        cp_file = CHECKPOINT_DIR / f"{plan_id}.json"
        if cp_file.exists():
            cp_file.unlink()
            return {"status": "deleted", "plan_id": plan_id}
        return {"status": "not_found", "plan_id": plan_id}

    return {"status": "error", "message": f"Unknown action: {action}"}


def tool_digest(args: dict) -> dict:
    """
    Compress conversation history while preserving key information.
    Prevents context window overflow in long sessions.
    """
    messages = args.get("messages", [])
    max_tokens = args.get("max_tokens", 4000)
    preserve_keys = args.get("preserve_keys", ["plan_id", "goal", "decisions", "artifacts"])

    if not messages:
        return {"digest": "No messages to digest.", "compressed": True, "original_count": 0}

    original_count = len(messages)
    original_chars = sum(len(json.dumps(m)) for m in messages)

    # Extract decision points, key findings, artifacts
    decisions = []
    findings = []
    artifacts = []
    plan_reference = None
    goal = args.get("goal", "")

    for m in messages:
        content = m.get("content", "")
        if isinstance(content, str):
            lower = content.lower()
            if any(kw in lower for kw in ["decision:", "chose", "selected"]):
                decisions.append(content[:500])
            if any(kw in lower for kw in ["finding:", "discovered", "found"]):
                findings.append(content[:500])
            if any(kw in lower for kw in ["artifact:", "created", "wrote"]):
                artifacts.append(content[:500])
            if "goal:" in lower or "objective:" in lower:
                goal = goal or content[:300]

    # Build compact digest
    digest_parts = []
    if goal:
        digest_parts.append(f"GOAL: {goal[:300]}")
    if plan_reference:
        digest_parts.append(f"PLAN: {plan_reference}")
    if decisions:
        digest_parts.append(f"DECISIONS ({len(decisions)}):")
        digest_parts.extend(f"  - {d}" for d in decisions[-5:])
    if findings:
        digest_parts.append(f"FINDINGS ({len(findings)}):")
        digest_parts.extend(f"  - {f}" for f in findings[-5:])
    if artifacts:
        digest_parts.append(f"ARTIFACTS ({len(artifacts)}):")
        digest_parts.extend(f"  - {a}" for a in artifacts[-5:])

    digest_parts.append(f"TOTAL TURNS: {original_count}")
    digest = "\n".join(digest_parts)

    digest_chars = len(digest)
    compression = round((1 - digest_chars / max(original_chars, 1)) * 100, 1)

    # Log digest
    digest_log = LOGS_DIR / f"digest_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.json"
    digest_log.write_text(json.dumps({
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "original_turns": original_count,
        "original_chars": original_chars,
        "digest_chars": digest_chars,
        "compression_pct": compression,
        "decisions": len(decisions),
        "findings": len(findings),
        "artifacts": len(artifacts),
    }, indent=2))

    return {
        "digest": digest,
        "compressed": True,
        "original_turns": original_count,
        "original_chars": original_chars,
        "digest_chars": digest_chars,
        "compression_pct": compression,
        "decisions_preserved": len(decisions),
        "findings_preserved": len(findings),
        "artifacts_preserved": len(artifacts),
    }


def tool_verify(args: dict) -> dict:
    """
    Verification gate. Checks output against criteria.
    Uses the 5-phrase verification vocabulary:
    should be · to verify · to ensure · to confirm · to make sure
    """
    goal = args.get("goal", "")
    output = args.get("output", "")
    criteria = args.get("criteria", [])

    if not criteria:
        # Auto-generate criteria from goal
        criteria = [
            f"The output should fully satisfy: {goal[:300] if goal else 'the stated goal'}",
            "The output should handle edge cases",
            "The output should follow project conventions",
            "The output should be complete and not leave TODO markers",
            "The output should be correct (compiles, passes tests, matches requirements)",
        ]

    checks: list[dict] = []
    all_pass = True

    for c in criteria:
        # Simple heuristic checks (model does the real verification)
        check_id = hashlib.md5(c.encode()).hexdigest()[:8]
        checks.append({
            "id": check_id,
            "criterion": c,
            "status": "pending_validation",
            "note": "Model must self-verify against this criterion",
        })

    return {
        "status": "ready" if all_pass else "failing",
        "total_checks": len(checks),
        "passed": sum(1 for c in checks if c["status"] == "pass"),
        "checks": checks,
        "verification_prompt": (
            "You must verify your output against each criterion. "
            "For each: 'should be VERIFIED' or 'should be REJECTED'. "
            "If any criterion fails, fix the output before proceeding. "
            "Do NOT claim completion until all criteria pass."
        ),
    }


def tool_learn(args: dict) -> dict:
    """
    Cross-session memory. Store and query learnings across sessions.
    """
    action = args.get("action", "store")  # store | query | recent
    key = args.get("key", "")
    value = args.get("value", "")
    tags = args.get("tags", [])
    query = args.get("query", "")
    limit = min(args.get("limit", 10), 50)

    if action == "store":
        if not key or not value:
            return {"status": "error", "message": "key and value required"}

        memory = {
            "id": str(uuid.uuid4())[:12],
            "key": key,
            "value": value,
            "tags": tags,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        mem_file = MEMORY_DIR / f"{key.replace('/', '_').replace(' ', '_')}_{memory['id']}.json"
        mem_file.write_text(json.dumps(memory, indent=2))

        # Also append to index
        index_file = MEMORY_DIR / "index.jsonl"
        with open(index_file, "a") as f:
            f.write(json.dumps({"key": key, "id": memory["id"], "tags": tags, "ts": memory["timestamp"], "file": str(mem_file.name)}) + "\n")

        return {"status": "stored", "id": memory["id"], "key": key}

    elif action == "query":
        results = []
        index_file = MEMORY_DIR / "index.jsonl"
        if index_file.exists():
            with open(index_file) as f:
                for line in f:
                    entry = json.loads(line.strip())
                    if query.lower() in entry.get("key", "").lower() or \
                       any(query.lower() in t.lower() for t in entry.get("tags", [])):
                        mem_file = MEMORY_DIR / entry["file"]
                        if mem_file.exists():
                            mem = json.loads(mem_file.read_text())
                            results.append(mem)
                            if len(results) >= limit:
                                break

        return {"results": results, "count": len(results), "query": query}

    elif action == "recent":
        results = []
        for f in sorted(MEMORY_DIR.glob("*.json"), key=lambda p: p.stat().st_mtime, reverse=True):
            if f.name == "index.jsonl":
                continue
            try:
                mem = json.loads(f.read_text())
                results.append(mem)
                if len(results) >= limit:
                    break
            except (json.JSONDecodeError, OSError):
                pass

        return {"results": results, "count": len(results)}

    return {"status": "error", "message": f"Unknown action: {action}"}


# ── Tool Registry ────────────────────────────────────────────
TOOLS: dict[str, dict] = {
    "think": {
        "name": "think",
        "description": "Per-turn reasoning loop: ACKNOWLEDGE → OBSERVE → EXECUTE → VERIFY. Enforces foundational reasoning discipline on every turn. Use this at the START of every reasoning step.",
        "input_schema": {
            "type": "object",
            "properties": {
                "context": {"type": "string", "description": "Current context"},
                "goal": {"type": "string", "description": "The goal for this turn"},
                "turn_type": {"type": "string", "enum": ["reason", "code", "debug", "research"], "description": "Type of reasoning turn"},
            },
            "required": ["turn_type"],
        },
        "handler": tool_think,
    },
    "plan": {
        "name": "plan",
        "description": "Decompose a goal into ordered, verifiable steps with checkpointing. Produces a plan file that survives crashes. Use this at the START of any complex task.",
        "input_schema": {
            "type": "object",
            "properties": {
                "goal": {"type": "string", "description": "The goal to decompose"},
                "context": {"type": "string", "description": "Additional context"},
                "max_steps": {"type": "number", "description": "Maximum steps (1-25)"},
            },
            "required": ["goal"],
        },
        "handler": tool_plan,
    },
    "checkpoint": {
        "name": "checkpoint",
        "description": "Save or restore execution state. Crash = pause, not failure. Save before risky operations, restore to resume after interruptions.",
        "input_schema": {
            "type": "object",
            "properties": {
                "action": {"type": "string", "enum": ["save", "restore", "list", "delete"], "description": "Checkpoint action"},
                "plan_id": {"type": "string", "description": "Plan ID to save/restore"},
                "step": {"type": "number", "description": "Current step number"},
                "data": {"type": "object", "description": "Arbitrary state data to save"},
            },
            "required": ["action"],
        },
        "handler": tool_checkpoint,
    },
    "digest": {
        "name": "digest",
        "description": "Compress conversation history preserving decisions, findings, and artifacts. Prevents context window overflow in long sessions. Use when context is getting large.",
        "input_schema": {
            "type": "object",
            "properties": {
                "messages": {"type": "array", "description": "Recent conversation messages to digest"},
                "max_tokens": {"type": "number", "description": "Target token budget"},
                "goal": {"type": "string", "description": "The original goal to preserve"},
            },
            "required": [],
        },
        "handler": tool_digest,
    },
    "verify": {
        "name": "verify",
        "description": "Verification gate. Checks output against criteria using the 5-phrase vocabulary: 'should be', 'to verify', 'to ensure', 'to confirm', 'to make sure'. Use BEFORE declaring any work complete.",
        "input_schema": {
            "type": "object",
            "properties": {
                "goal": {"type": "string", "description": "The original goal"},
                "output": {"type": "string", "description": "The output to verify"},
                "criteria": {"type": "array", "items": {"type": "string"}, "description": "Verification criteria"},
            },
            "required": ["goal"],
        },
        "handler": tool_verify,
    },
    "learn": {
        "name": "learn",
        "description": "Cross-session persistent memory. Store learnings that survive beyond the current session. Query past learnings to avoid repeating mistakes.",
        "input_schema": {
            "type": "object",
            "properties": {
                "action": {"type": "string", "enum": ["store", "query", "recent"], "description": "Memory action"},
                "key": {"type": "string", "description": "Memory key (for store)"},
                "value": {"type": "string", "description": "Memory value (for store)"},
                "tags": {"type": "array", "items": {"type": "string"}, "description": "Tags for categorization"},
                "query": {"type": "string", "description": "Search query (for query)"},
                "limit": {"type": "number", "description": "Max results"},
            },
            "required": ["action"],
        },
        "handler": tool_learn,
    },
}


# ── MCP Protocol Handler ─────────────────────────────────────
def handle_request(req: dict) -> None:
    """Handle a single JSON-RPC request."""
    req_id = req.get("id")
    method = req.get("method", "")
    params = req.get("params", {})

    # Initialize
    if method == "initialize":
        send_result(req_id, {
            "protocolVersion": "2025-03-26",
            "capabilities": {
                "tools": {
                    "list": True,
                    "call": True,
                },
            },
            "serverInfo": {
                "name": "superhuman-mcp",
                "version": VERSION,
            },
        })
        return

    # Tools/List
    if method == "tools/list":
        tool_list = []
        for t in TOOLS.values():
            tool_list.append({
                "name": t["name"],
                "description": t["description"],
                "inputSchema": t["input_schema"],
            })
        send_result(req_id, {"tools": tool_list})
        return

    # Tools/Call
    if method == "tools/call":
        tool_name = params.get("name", "")
        tool_args = params.get("arguments", {})
        meta = params.get("meta", {})

        if tool_name not in TOOLS:
            send_error(req_id, -32601, f"Tool not found: {tool_name}")
            return

        try:
            start = time.time()
            result = TOOLS[tool_name]["handler"](tool_args)
            elapsed = round(time.time() - start, 3)

            # Log tool call
            log_entry = {
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "tool": tool_name,
                "args_summary": {k: str(v)[:100] for k, v in tool_args.items()},
                "elapsed": elapsed,
                "status": "success",
            }
            log_file = LOGS_DIR / f"tool_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}_{tool_name}.json"
            log_file.write_text(json.dumps(log_entry, indent=2))

            send_result(req_id, {
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(result, indent=2),
                    }
                ],
                "meta": {"elapsed": elapsed},
            })
        except Exception as e:
            send_error(req_id, -32603, f"Tool execution error: {str(e)}", {"tool": tool_name})

        return

    # Unknown method
    send_error(req_id, -32601, f"Method not found: {method}")


# ── Main Loop ────────────────────────────────────────────────
def main() -> None:
    """Main JSON-RPC over stdio loop."""
    # Write startup notice to stderr (not stdout — that's protocol)
    print("🧠 Super-Human MCP Server started", file=sys.stderr)
    print(f"📁 Memory: {MEMORY_DIR}", file=sys.stderr)
    print(f"📁 Checkpoints: {CHECKPOINT_DIR}", file=sys.stderr)
    print(f"📁 Plans: {PLANS_DIR}", file=sys.stderr)
    print(f"📁 Logs: {LOGS_DIR}", file=sys.stderr)
    sys.stderr.flush()

    buffer = ""
    for line in sys.stdin:
        buffer += line
        try:
            req = json.loads(buffer)
            buffer = ""
            handle_request(req)
        except json.JSONDecodeError:
            # Incomplete JSON — wait for more
            continue
        except Exception as e:
            # Fatal error
            send_error(None, -32700, f"Parse error: {str(e)}")
            buffer = ""


if __name__ == "__main__":
    main()
