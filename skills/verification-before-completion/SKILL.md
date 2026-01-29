---
name: verification-before-completion
description: Mandates evidence-based verification before claiming any task is done. The "Iron Law" of Antigravity.
---

# Verification Before Completion

## Overview

Claiming work is complete without verification is dishonesty.
**Core principle:** Evidence before claims, always.

## The Iron Law
>
> [!IMPORTANT]
> **NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE**
> If you haven't run the verification command for this specific status update, you cannot claim it passes.

## The Gate Function

Before claiming success or satisfaction:

1. **IDENTIFY:** What command proves this claim?
2. **RUN:** Execute the FULL command (fresh, complete).
3. **READ:** Check exit codes, logs, and failure counts.
4. **VERIFY:** Does the output confirm the claim?
5. **REPORT:** State the claim *with* the evidence.

## Common Failures to Avoid

- Relying on "it should work."
- Using previous run results instead of a fresh check.
- Trusting partial checks (e.g., linter passed but build didn't run).
- Expressing satisfaction ("Done!", "Fixed!") before running the test.

## Rationalization Prevention

- "Just this once" -> No exceptions.
- "I'm confident" -> Confidence is not evidence.
- "It's a simple change" -> Simple changes cause regressions too.

## The Bottom Line

Run the command. Read the output. THEN claim the result. This is non-negotiable.
