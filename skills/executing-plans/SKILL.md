---
name: executing-plans
description: Batch execution of pre-defined implementation plans with review checkpoints.
---

# Executing Plans

## Overview

Load a plan, review it critically, and execute tasks in small batches (default: 3 tasks) with checkpoints.

## The Process

### 1. Load and Review

- Read the plan file.
- Identify any gaps or unclear instructions.
- If concerns exist, discuss with your human partner first.

### 2. Execute Batch

For each task in the batch:

- Mark as `in_progress` in `task.md`.
- Follow steps exactly.
- Run verifications.
- Mark as `completed`.

### 3. Report and Checkpoint

After the batch is complete:

- Summarize what was implemented.
- Show verification outputs.
- Wait for feedback/approval before the next batch.

### 4. Completion

After all tasks are verified:

- Use the `finishing-a-development-branch` skill to finalize.

## When to STOP
>
> [!WARNING]
> **STOP immediately if:**
>
> - You hit a blocker (missing dependency, failing test).
> - Plan instructions are unclear.
> - Verification fails repeatedly.

**Don't guess—ask for clarification.**
