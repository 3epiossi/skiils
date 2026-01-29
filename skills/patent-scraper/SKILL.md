---
name: patent-scraper
description: Searches for patents on FreePatentsOnline and downloads authentic PDF binaries by bypassing HTML viewers.
---

# Patent Scraper Skill

This skill provides a robust way to download patent PDFs from [FreePatentsOnline](https://www.freepatentsonline.com/). It specifically handles the complexity of "HTML viewers" where `.pdf` URLs serve web pages instead of binary data.

## When to use this skill

- When the user wants to download a range of patents for a specific topic.
- When previous attempts to download from FPO resulted in "unusable" or "corrupted" PDF files.
- When bulk downloading is required (supports pagination).

## How to use it

1. Ensure dependencies are installed:

   ```bash
   python3 -m pip install requests playwright
   python3 -m playwright install chromium
   ```

2. The script is located at `.agent/skills/patent-scraper/scripts/patent_scraper.py`.
3. Provide the following arguments:
   - `--topic`: The search keyword.
   - `--start`: Starting result index (1-based).
   - `--end`: Ending result index (inclusive).
   - `--output`: Directory name to save PDFs.

### Command Example

```bash
python3 .agent/skills/patent-scraper/scripts/patent_scraper.py --topic "solid state battery" --start 1 --end 5 --output ssb_patents
```

## Guidelines & Best Practices

- **Real Binary Extraction**: The script automatically navigates into the PDF viewer and extracts the real S3 source. Always use this approach for sites that wrap PDFs in HTML viewers.
- **Resilient Navigation**: Uses `safe_goto` with **exponential backoff** and **random jitter**. This is critical for handling `ERR_CONNECTION_RESET` and bypassing rate limits/bot detection.
- **Referer Header**: Always include the viewer URL as a referer when downloading from S3 to avoid "Access Denied" errors.
- **Environment Hygiene**: Always use `python3 -m pip install` to verify dependencies for the specific system interpreter.

## Troubleshooting

### Corrupted PDF Files

If the downloaded PDF is actually an HTML file, the scraper may have failed to find the `iframe`. Check the current page structure as FPO occasionally updates its layout.

### Connection Reset (ERR_CONNECTION_RESET)

This usually indicates rate limiting. The script will automatically retry. If it persists, increase the `base_delay` in the `safe_goto` function or run the script with a smaller range.

### Missing Dependencies

Run `python3 -m pip install requests playwright && python3 -m playwright install chromium` if you encounter import errors.

## Checklist

- [ ] Confirm Python 3.10+ is available.
- [ ] Verify `playwright` is initialized with `playwright install chromium`.
- [ ] Ensure the output directory is within the research workspace.
