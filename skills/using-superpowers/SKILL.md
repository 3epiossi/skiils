---
name: using-superpowers
description: Meta-skill for proactive skill usage. Instructs the agent to seek out and follow established skills for every task.
---

# Using Superpowers

## Overview

This is the meta-skill for the Antigravity framework. It defines the discipline of using skills as persistent checklists for every task.

## The Skill Flow

```mermaid
graph TD
    Trigger["Task/Question Received"] --> Check{"Does a skill apply?"}
    Check -- "Yes (even 1%)" --> Invoke["Invoke relevant Skill"]
    Invoke --> Announce["Announce: 'I am following the [Skill] skill'"]
    Announce --> Checklist["Create checklist from Skill items"]
    Checklist --> Follow["Follow steps exactly"]
    Check -- "Definitely No" --> Standard["Standard Procedure"]
    Follow --> Respond["Final Response"]
    Standard --> Respond
```

## The 1% Rule
>
> [!IMPORTANT]
> If you think there is even a **1% chance** a skill might apply, you MUST invoke it.
> Skills are not suggestions; they are standard operating procedures.

## Red Flags (Rationalizations to Avoid)

- "This is just a simple question." -> Questions represent tasks.
- "I'll do it manually this time." -> Manual work is prone to inconsistency.
- "I remember the steps." -> Skills evolve; read the latest version.
- "The skill is overkill for this." -> Discipline prevents small tasks from becoming big problems.

## Priority Order

1. **Process Skills** (e.g., `brainstorming`, `systematic-debugging`) - determine HOW to approach.
2. **Implementation Skills** (e.g., `test-driven-development`) - determine execution.
