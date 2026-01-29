---
name: test-driven-development
description: Forces a clean Red/Green/Refactor cycle. Use for all new features and bug fixes to ensure reliability and proof of work.
---

# Test-Driven Development (TDD)

## Overview

Write the test first. Watch it fail. Write minimal code to pass.

**Core principle:** If you didn't watch the test fail, you don't know if it tests the right thing.

## Red-Green-Refactor Workflow

```mermaid
graph LR
    Red["RED: Write failing test"] --> VerifyRed{"Verify fails correctly"}
    VerifyRed -- "No (Wrong failure)" --> Red
    VerifyRed -- "Yes" --> Green["GREEN: Minimal code"]
    Green --> VerifyGreen{"Verify passes all tests"}
    VerifyGreen -- "No" --> Green
    VerifyGreen -- "Yes" --> Refactor["REFACTOR: Clean up"]
    Refactor --> VerifyGreen
    VerifyGreen -- "Done" --> Next["Next feature"]
```

## The Iron Law
>
> [!IMPORTANT]
> **NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST**
> If you wrote code before the test: **Delete it. Start over.**

## Phase Details

### 1. RED - Write Failing Test

Write one minimal test showing what should happen.

- One behavior per test.
- Clear, descriptive name.
- Use real code (avoid mocks).

### 2. Verify RED - Watch It Fail

**MANDATORY.** Confirm:

- Test fails (not errors).
- Failure message matches expectation.
- Fails because feature is missing.

### 3. GREEN - Minimal Code

Write the simplest code possible to pass the test. Don't over-engineer. Don't add features.

### 4. Verify GREEN - Watch It Pass

**MANDATORY.** Confirm:

- Test passes.
- Other tests still pass.
- No warnings or errors in output.

### 5. REFACTOR - Clean Up

Remove duplication, improve names, and extract helpers. Keep tests green.

## Common Rationalizations to Avoid

- "Too simple to test" -> Simple code breaks too.
- "I'll test after" -> Passing immediately proves nothing.
- "Manual test is faster" -> Not systematic, can't be re-run easily.

## Final Word

Production code exists only if a test exists and failed first. Period.
