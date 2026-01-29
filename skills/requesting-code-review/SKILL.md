---
name: requesting-code-review
description: Outlines how to proactively ask for a review, including providing technical context, relevant SHAs, and specific areas of concern.
---

# Requesting Code Review

## Overview

Dispatch a reviewer subagent to catch issues before they cascade into the main codebase.

## When to Request Review

- **Mandatory:** After each task in SDD or after a major feature is finished.
- **Recommended:** Before merging to the main branch.

## How to Request

1. **Identify the Delta:** Get the git SHAs for the changes.

   ```bash
   git rev-parse HEAD~1 # Base
   git rev-parse HEAD   # Head
   ```

2. **Contextualize:** Briefly explain what you built and what the requirements were.
3. **Dispatch Reviewer:** Use a subagent with a "Critic" or "Reviewer" persona.

## Feedback Handling

- **Critical/Important:** Fix immediately before proceeding.
- **Minor:** Note for later or fix if simple.
- **Push Back:** If the reviewer is incorrect, provide technical reasoning and evidence.

## Red Flags

- Skipping review because the task was "simple."
- Ignoring reviewer concerns without technical justification.
- Proceeding to a new branch while the current one is unreviewed.
