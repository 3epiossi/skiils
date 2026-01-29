---
name: finishing-a-development-branch
description: Guides the completion of tasks by verifying tests and presenting options for merging, PRs, or cleanup.
---

# Finishing a Development Branch

## Overview

Ensure code quality and handle the final integration of a feature or bug fix.

## Workflow

```mermaid
graph TD
    Start["Verify Tests"] --> Results{"Do tests pass?"}
    Results -- "No" --> Fix["Fix Failures"] --> Start
    Results -- "Yes" --> Options["Present 4 Options"]
    Options --> Choice{"User Choice"}
    Choice -- "1. Merge Locally" --> Merge["Checkout Base & Merge"]
    Choice -- "2. Pull Request" --> PR["Push & gh pr create"]
    Choice -- "3. Keep As-Is" --> Keep["Preserve Branch"]
    Choice -- "4. Discard" --> Discard["Confirm & Delete"]
    Merge --> Cleanup["Cleanup Worktree"]
    PR --> Cleanup
    Discard --> Cleanup
```

## The Options

1. **Merge Locally:** Merge to main/master and delete the feature branch.
2. **Pull Request:** Push to origin and create a PR using `gh`.
3. **Keep As-Is:** Save the branch for later work.
4. **Discard:** Permanently delete the branch and worktree (requires confirmation).

## The Iron Law
>
> [!IMPORTANT]
> **NEVER** proceed with integration if tests are failing.
> Always verify tests on the merged result before deleting branches.
