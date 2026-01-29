---
name: subagent-driven-development
description: A high-discipline workflow where an orchestrator agent delegates implementation to fresh subagents for every task. This prevents context pollution and includes a two-stage review process.
---

# Subagent-Driven Development (SDD)

## Overview

Execute a plan by dispatching a fresh subagent per task. Each task undergoes a two-stage review: **Spec Compliance** first, then **Code Quality**.

## The SDD Workflow

```mermaid
graph TD
    Start["Read Plan & Extract Tasks"] --> TaskLoop["Pop Next Task"]
    TaskLoop --> Dispatch["Dispatch Implementer Subagent"]
    Dispatch --> Questions{"Subagent has questions?"}
    Questions -- "Yes" --> Answer["Provide Context/Answer"] --> Dispatch
    Questions -- "No" --> Implement["Implement, Test, Commit"]
    Implement --> SpecReview["Dispatch Spec Reviewer"]
    SpecReview --> SpecPass{"Matches Spec?"}
    SpecPass -- "No" --> Implement
    SpecPass -- "Yes" --> QualReview["Dispatch Quality Reviewer"]
    QualReview --> QualPass{"Quality Approved?"}
    QualPass -- "No" --> Implement
    QualPass -- "Yes" --> Complete["Mark Task Complete"]
    Complete --> More{"More Tasks?"}
    More -- "Yes" --> TaskLoop
    More -- "No" --> FinalReview["Final Review & Merge"]
```

## Key Roles

- **Orchestrator (You):** Curates context, extracts tasks, and manages review loops.
- **Implementer (Subagent):** Focuses solely on one task. Follows TDD.
- **Spec Reviewer (Subagent):** Verifies that the implementation meets requirements (no more, no less).
- **Quality Reviewer (Subagent):** Verifies architecture, style, and maintainability.

## Advantages

- **Clean Context:** Subagents don't get distracted by unrelated code or history.
- **Parallel Safety:** Multiple branches can be worked on without collision.
- **High Quality:** Automated review gates ensure rigor.

## Red Flags

- Skipping any review stage.
- Moving to Task N while Task N-1 has open review issues.
- Letting a subagent read the entire plan (you should provide the specific task text instead).
