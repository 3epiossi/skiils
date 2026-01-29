---
name: notebooklm
description: Interact with Google NotebookLM to retrieve insights from uploaded documents.
user-invocable: true
---

# NotebookLM

## Overview

Use this skill to leverage Google's NotebookLM for analyzing complex documents, summarizing papers, or answering questions based on specific sources.

## Instructions

1. **Identify the Notebook**: Check if the user provided a specific NotebookLM URL (e.g., `https://notebooklm.google.com/notebook/...`).
2. **Open the Notebook**:
    - Execute the helper script: `python3 .agent/skills/notebooklm/scripts/query_notebook.py <URL>`
    - If no URL is provided, ask the user for one or open the main landing page: `https://notebooklm.google.com/`
3. **Interact (Manual)**:
    - Since NotebookLM does not have a public API, you must guide the user to perform the query in the opened browser window.
    - Ask the user to copy-paste the answer back if needed, or use the `browser_subagent` if you have access to it and need to scrape the result (currently limited for this skill).

## Examples

### Example 1: Opening a specific research notebook

User: "Check the EV notebook for battery stats."
Agent:

```bash
python3 .agent/skills/notebooklm/scripts/query_notebook.py https://notebooklm.google.com/notebook/78bf52c5-65e9-46c3-b047-679d1e1860d0
```

### Example 2: General access

User: "I want to use NotebookLM."
Agent:

```bash
python3 .agent/skills/notebooklm/scripts/query_notebook.py https://notebooklm.google.com/
```
