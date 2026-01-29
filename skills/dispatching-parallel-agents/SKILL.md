---
name: dispatching-parallel-agents
description: Provides a pattern for breaking down large tasks into independent domains and dispatching them to multiple focused subagents in parallel.
---

# Dispatching Parallel Agents

## Overview

When you have multiple independent failures or tasks (different subsystems, unrelated bugs), solve them concurrently using multiple subagents.

## The Pattern

### 1. Identify Independent Domains

Group tasks that do not share state or depend on each other.

- Domain A: UI bug in Header.
- Domain B: API validation logic.
- Domain C: Database migration script.

### 2. Create Focused Tasks

Each subagent needs:

- **Specific Scope:** One component or file.
- **Clear Goal:** e.g., "Make these tests pass."
- **Constraints:** e.g., "Do not modify the API layer."

### 3. Dispatch in Parallel

Use the `browser_subagent` or a `Task` tool to spawn independent agents simultaneously.

### 4. Review and Integrate

- Review the summary from each agent.
- Verify no overlapping file changes.
- Run the full test suite to ensure integration success.

## When NOT to Use

- **Related Failures:** If fixing X might fix Y, do them sequentially or together.
- **Shared State:** If agents need to edit the same file, they will conflict.
- **Exploratory Work:** If you don't know what's broken yet, you can't delegate it effectively.

## Key Benefits

- **Speed:** 3 problems solved in the time of 1.
- **Focus:** Narrower scope means fewer errors by the subagent.
