---
name: systematic-debugging
description: A scientific approach to debugging. Use for any technical issue or unexpected behavior to find the root cause before fixing.
---

# Systematic Debugging

## Overview

Random fixes waste time. Quick patches mask underlying issues.
**Core principle:** ALWAYS find root cause before attempting fixes. Symptom fixes are failure.

## The Four Phases

### Phase 1: Root Cause Investigation

**BEFORE attempting ANY fix:**

1. **Read Error Messages:** Read stack traces completely; don't skip warnings.
2. **Reproduce Consistently:** Identify exact steps to trigger the issue reliably.
3. **Check Recent Changes:** Use `git diff` to see what changed recently.
4. **Gather Evidence:** In multi-component systems, log data at every boundary.
5. **Trace Data Flow:** Trace bad values backward to their origin.

### Phase 2: Pattern Analysis

1. **Find Working Examples:** What similar code works?
2. **Compare Requirements:** Read reference implementations or documentation completely.
3. **Identify Differences:** List every difference between working and broken state.

### Phase 3: Hypothesis and Testing

1. **Form Hypothesis:** "I think X is the root cause because Y."
2. **Test Minimally:** Make the smallest possible change to test the theory.
3. **Verify:** If it didn't work, revert and form a new hypothesis. Don't layer fixes.

### Phase 4: Implementation

1. **Create Failing Test Case:** Use the `test-driven-development` skill.
2. **Implement Single Fix:** Address the root cause directly.
3. **Verify Fix:** Ensure the issue is resolved and no regressions exist.

## The Iron Law
>
> [!IMPORTANT]
> **NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST**
> If you haven't completed Phase 1, do not propose a fix.

## Architectural Questioning

If 3+ fixes have failed: **STOP.**

- Is the pattern fundamentally sound?
- Are we fixing symptoms of a broken architecture?
- Discuss with your human partner before attempting Fix #4.
