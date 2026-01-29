---
name: ansi-scraper
description: Scrapes the ANSI Standards Action Archive and downloads PDFs in bulk. Use when the user needs to download multiple PDF documents or ranges of standards from the ANSI website.
---

# ANSI Scraper Skill

This skill provides automated bulk downloading of PDF documents from the [ANSI Standards Action Archive](https://www.ansi.org/resource-center/standards-action/standards-action-archive) using a Playwright-powered Python script.

## When to use this skill

- When the user asks to download a specific number of recent standards (e.g., "download first 100").
- When the user requests a specific range of standards (e.g., "download from 201 to 300").
- When the user wants the downloads saved to a specific named folder.

## How to use it

1. Use the `run_command` tool to execute the scraper script.
2. The script is located at `.agent/skills/ansi-scraper/scripts/scrape_ansi.py`.
3. Provide the following arguments as needed:
    - `--start`: Starting index (1-based).
    - `--end`: Ending index.
    - `--output`: Target directory name.

### Command Example

```bash
python3 .agent/skills/ansi-scraper/scripts/scrape_ansi.py --start 1 --end 100 --output my_standards
```

## Guidelines

- **Pagination**: The script handles pagination automatically using URL fragments.
- **Dependencies**: Ensure `playwright`, `requests`, and Chromium are installed. If missing, run `.agent/skills/ansi-scraper/scripts/install.sh`.
- **Feedback**: Monitor the script output to report the number of successfully downloaded files to the user.

## Checklist

- [ ] Confirm Python 3 is available.
- [ ] Verify `playwright` dependencies are met.
- [ ] Ensure the target output path is within the user's workspace.
