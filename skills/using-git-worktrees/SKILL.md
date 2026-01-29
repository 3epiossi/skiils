---
name: using-git-worktrees
description: Details the use of Git worktrees to isolate different tasks or subagent contexts without affecting the main working directory.
---

# Using Git Worktrees

## Overview

Git worktrees allow you to have multiple isolated workspaces sharing the same repository. This is essential for preventing context pollution when working on multiple features or subagent tasks simultaneously.

## Setup Process

### 1. Identify Task and Path

- **Project Name:** `project=$(basename "$(git rev-parse --show-toplevel)")`
- **Location:** Prefer a `.worktrees/` directory within the project or a global workspace at `~/.config/antigravity/worktrees/`.

### 2. Create the Worktree

```bash
# Example: Adding a worktree for a feature branch
git worktree add ../worktrees/feature-name -b feature-name
cd ../worktrees/feature-name
```

### 3. Run Project Setup

Auto-detect and run setup based on the project type:

- **Node:** `npm install`
- **Python:** `pip install -r requirements.txt` or `poetry install`
- **Rust:** `cargo build`
- **Go:** `go mod download`

### 4. Verify Baseline

Run the test suite to ensure the worktree starts in a clean, passing state.

## Key Principles
>
> [!IMPORTANT]
> **Safety First:** Ensure that the worktree directory is ignored by the main project's `.gitignore` or created outside the repository root.
> **Clean Baseline:** Never start work in a worktree that is already failing tests.

## Cleanup

Once the work is merged or discarded, clean up the worktree:

```bash
git worktree remove <path>
```
