---
name: receiving-code-review
description: Provides a professional framework for processing and acting on feedback, prioritizing technical correctness over social agreement.
---

# Receiving Code Review

## Overview

Code review is a technical evaluation, not a social performance. Focus on verification and action.

## The Response Pattern

1. **Read:** Read the full feedback first.
2. **Understand:** Restate the requirement to ensure alignment.
3. **Verify:** Check the suggestion against the actual codebase.
4. **Evaluate:** Is it technically sound and necessary (YAGNI)?
5. **Act:** Implement the fix or provide reasoned pushback.

## Commandments
>
> [!CAUTION]
> **NO PERFORMATIVE AGREEMENT**
> Never say "You're right!", "Great point!", or "Thanks!".
> Actions speak louder. Just fix it or explain why it shouldn't be fixed.

## When to Push Back

Push back if the suggestion:

- Breaks existing functionality.
- Violates YAGNI (adding features we don't need).
- Is technically incorrect for the current stack.
- Conflicts with architectural decisions.

## Multi-Item Feedback Order

1. **Clarify** anything unclear FIRST.
2. Fix **Blocking** issues (bugs, security).
3. Fix **Simple** items (typos).
4. Fix **Complex** logic/refactors.
5. **Test** each fix individually.

## The Bottom Line

External feedback consists of suggestions to evaluate, not orders to follow. Use technical rigor, not blind compliance.
