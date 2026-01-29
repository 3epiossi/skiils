---
name: writing-plans
description: Creating comprehensive implementation plans for multi-step tasks before touching any code.
---

# Writing Plans

## Overview

Generate a step-by-step implementation plan. Assume the developer has logic but zero codebase context. Each task should be bite-sized (2-5 minutes).

## Plan Structure

### Header Template

```markdown
# [Feature Name] Implementation Plan

> **For Agent:** REQUIRED SUB-SKILL: Use `executing-plans` to implement this plan task-by-task.

**Goal:** [Summary of objective]
**Architecture:** [Brief description of approach]
**Tech Stack:** [Tools/Libraries]
```

### Task Format

For each task, include:

- **Identifier:** e.g., Task 1: [Component]
- **Files:** Create/Modify paths.
- **Steps:**
    1. Write failing test (include code).
    2. Run test to verify RED.
    3. Write minimal implementation (include code).
    4. Run test to verify GREEN.
    5. Commit change.

## Key Principles

- **TDD:** Plan must follow the Red/Green/Refactor cycle.
- **DRY/YAGNI:** Keep it simple and don't repeat yourself.
- **Exact Paths:** Always use absolute or project-relative exact paths.
- **Frequent Commits:** Every task should end with a commit.

## Execution Handoff

After saving the plan, offer the choice of execution mode:

1. **Subagent-Driven:** Fresh subagent per task (fast, clean context).
2. **Sequential Batch:** Manual/Batch execution (simpler for small tasks).
