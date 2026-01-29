---
name: writing-skills
description: Applying TDD to the creation and refinement of automated workflows (skills).
---

# Writing Skills

## Overview

Writing skills is **Test-Driven Development (TDD) applied to process documentation**.

## The RED-GREEN-REFACTOR Cycle for Skills

### 1. RED: Write Failing Test (Baseline)

Run a pressure scenario with a subagent **WITHOUT** the skill.

- Document the subagent's natural failures.
- Capture the verbatim rationalizations they use (e.g., "Skipping tests for speed").
- **Goal:** Prove the subagent fails without guidance.

### 2. GREEN: Write Minimal Skill

Write a `SKILL.md` that addresses those specific violations.

- Don't add hypothetical content.
- Run the same scenario **WITH** the skill.
- **Goal:** Verify the subagent now complies.

### 3. REFACTOR: Close Loopholes

If the subagent finds a new way to rationalize around the skill, plug that hole.

- Update the skill with explicit counters to those rationalizations.
- Re-test until the workflow is bulletproof.

## Key Principles

- **Required Background:** You must understand `test-driven-development` basics.
- **Spirit vs. Letter:** Address both explicit rules and the underlying "spirit" to prevent clever evasion.
- **Token Efficiency:** Keep skills concise to save token space for task context.

## When to Create a Skill

- The technique is not intuitively obvious.
- You expect to use this pattern across multiple projects.
- The pattern provides shared value beyond a single session.
