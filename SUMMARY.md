# Project Summary: Learn Claude Code

## Overview

**Learn Claude Code** is a 17-lesson, hands-on harness engineering course that teaches developers how to build effective operational environments (harnesses) around AI agent models like Claude. It is published by [shareAI-lab](https://github.com/shareAI-lab/learn-claude-code) and available in English, Chinese, and Japanese.

---

## Core Philosophy

> **Agent = Model + Harness**

- **Agency** (the ability to perceive, reason, and act) is **trained into the model** — it cannot be coded or engineered by developers.
- What developers *can* build is the **harness**: the tools, context, permissions, and workspace that let the model operate effectively.
- The model is the driver. The harness is the vehicle.

```
Harness = Tools + Knowledge + Observation + Action Interfaces + Permissions
```

---

## Dependencies

From `requirements.txt`:

| Package | Version | Purpose |
|---|---|---|
| `anthropic` | `>=0.25.0` | Anthropic API client for calling Claude |
| `python-dotenv` | `>=1.0.0` | Load environment variables (e.g. `ANTHROPIC_API_KEY`) from `.env` |
| `pyyaml` | `>=6.0` | Parse YAML files (used in skill loading and config) |

---

## The Core Agent Loop

Every lesson is built around this fundamental pattern:

```python
def agent_loop(messages):
    while True:
        response = client.messages.create(model=MODEL, tools=TOOLS, messages=messages)
        messages.append({"role": "assistant", "content": response.content})

        tool_calls = [b for b in response.content if b.type == "tool_use"]
        if not tool_calls:
            return  # agent decided to stop

        results = [{"type": "tool_result", "tool_use_id": b.id,
                    "content": TOOL_HANDLERS[b.name](**b.input)} for b in tool_calls]
        messages.append({"role": "user", "content": results})
```

The loop is constant. Tools, knowledge, and permissions change.

---

## 17 Lessons at a Glance

| # | Topic | Motto |
|---|---|---|
| s01 | Agent Loop | "One loop & Bash is all you need" |
| s02 | Tool Use | "Adding a tool means adding one handler" |
| s03 | Permission System | "Set boundaries first, then grant freedom" |
| s04 | Hook System | "Hook around the loop, never rewrite the loop" |
| s05 | TodoWrite | "An agent without a plan drifts" |
| s06 | Subagent | Give a subtask fresh `messages[]`; return result as one tool result |
| s07 | Skill Loading | "Load knowledge on demand, not upfront" |
| s08 | Context Compact | "Context always fills up — have a way to make room" |
| s09 | Memory System | "Remember what matters, forget what doesn't" |
| s10 | Task System | "Big goals break into small tasks, ordered, persisted to disk" |
| s11 | Background Tasks | "Slow ops go background, agent keeps thinking" |
| s12 | Cron Scheduler | "Fire on schedule, no human kick needed" |
| s13 | Agent Teams | "Too big for one agent — let teammates divide the work" |
| s14 | MCP Plugin | "Not enough capability? Plug in more via MCP" |
| s15 | Integrated Harness | "Many mechanisms, one loop" |
| s16 | Workflow Runtime | "When the orchestration shape is fixed, put it in code" |
| s17 | Goal Loop | "A goal decides when the loop may stop" |

---

## Learning Path

```
Act → Handle complex work → Remember across sessions →
Run long tasks → Collaborate → Extend and assemble → Orchestrate and close goals
```

Phases:
1. **Core** (s01–s04): Agent loop, tools, permissions, hooks
2. **Complex Work** (s05–s08): Planning, subagents, context compaction
3. **Memory** (s09): Persist and recall knowledge across sessions
4. **Long-Running Tasks** (s10–s12): Task graphs, background threads, cron
5. **Multi-Agent** (s13): Teams, atomic claims, task-bound worktrees
6. **Integration** (s14–s15): MCP plugins, integrated harness
7. **Orchestration** (s16–s17): Workflow runtime, goal-controlled loops

---

## Quick Start

```sh
git clone https://github.com/shareAI-lab/learn-claude-code
cd learn-claude-code
pip install -r requirements.txt
cp .env.example .env   # add your ANTHROPIC_API_KEY

python s01_agent_loop/code.py   # start here
python s17_goal_loop/code.py    # endpoint
```

---

## Repository Structure

```
learn-claude-code/
  s01_agent_loop/ ... s17_goal_loop/   # 17 canonical lesson folders
  agents/                              # legacy 12-lesson track
  skills/                              # skill files for s07
  docs/                                # legacy docs (kept during migration)
  web/                                 # companion web platform
  tests/                               # test suite (21 test files)
  requirements.txt                     # Python dependencies
```

---

## License

MIT
