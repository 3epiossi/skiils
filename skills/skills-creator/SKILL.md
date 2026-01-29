---
name: skills-creator
description: Interactive workflow for creating and scaffolding new Antigravity skills based on official best practices.
user-invocable: true
---

# Skills Creator

## Overview

Use this skill to create new skills for Antigravity. It standardizes the folder structure, `SKILL.md` formatting, and metadata requirements, ensuring all new skills are high-quality and consistent.

## The Process

### 1. Scoping the Skill

Before creating files, clarify the following with the user (or infer from context but confirm):

1. **Name**: Short, kebab-case (e.g., `git-bisect-helper`).
2. **Description**: A 1-sentence summary of what the skill does.
3. **Goal**: What problem does this skill solve?
4. **Components**: Will it need helper scripts? Special resource files?

### 2. Creating the Structure

1. Create the directory: `.agent/skills/<skill-name>/`.
2. (Optional) Create subdirectories if complex: `scripts/`, `resources/`.

### 3. Drafting SKILL.md

Create `.agent/skills/<skill-name>/SKILL.md` with the following template. **This is mandatory.**

```markdown
---
name: <skill-name>
description: <description>
---

# <Human Readable Title>

## Overview
<Detailed explanation of the skill's purpose.>

## Instructions
<Step-by-step functionality. Use numbered lists for sequential actions.>

## Examples
<Provide at least one concrete example of how to use this skill.>
```

### 4. Refining Content

- **Instructions**: Should be directives for the AGENT, not the user. E.g., "Run this command..." rather than "You should run...".
- **Scripts**: If the skill relies on complex logic, write a script in `scripts/` and have the skill instruction say "Execute scripts/logic.py".

### 5. Verification

- Read the newly created `SKILL.md` to ensure frontmatter is valid YAML.
- Confirm with the user that the skill structure looks correct.
