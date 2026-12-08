---
name: format-appendices
description: >-
  Formats appendix files under `modules/appendices/` by adding single-row navigation
  tables pointing back to the main course overview (`../0-course-overview-sheet.md`)
  at the top and bottom of each appendix, reformatting all Markdown tables in the
  appendices, and refreshing the main course overview TOC in
  `modules/0-course-overview-sheet.md`. Use when new appendices are added or when
  the user asks to format or update links for appendices.
---

# Format Course Appendices

Applies consistent back-navigation links, Markdown table formatting, and main TOC synchronization to appendix files under `modules/appendices/`.

## What This Skill Applies

1. **Appendix Navigation Tables (`modules/appendices/*.md`)**
   - Adds or updates a single-row GFM table at both the **top** and **bottom** of each appendix linking back to the main course overview:
     ```markdown
     | [← Course Overview](../0-course-overview-sheet.md) |
     |:--------------------------------------------------:|
     ```
2. **Reformat Tables (target appendix files)**
   - Aligns all column pipes and separator rows across every Markdown table in the appendix (matching PyCharm's `Reformat Table` style), skipping fenced code blocks and respecting escaped pipes (`\|`).
3. **Main Course Overview TOC (`modules/0-course-overview-sheet.md`)**
   - Regenerates `## Table of Contents` so any newly added appendix appears under **Appendices** with its title and relative link.

## Procedure

1. **Run the formatting script** on all appendices (or pass one or more specific appendix filenames/paths):

   ```bash
   # Format all appendices
   .venv/bin/python3 .agents/skills/format-appendices/scripts/format_appendices.py

   # Or format specific newly added appendix file(s)
   .venv/bin/python3 .agents/skills/format-appendices/scripts/format_appendices.py modules/appendices/appendix-d-troubleshooting.md
   ```

   Helper script: [format_appendices.py](./scripts/format_appendices.py)

2. **Verify everything passes all checks:**

   ```bash
   .venv/bin/python3 .agents/skills/format-appendices/scripts/format_appendices.py --check
   ```

   Confirm it exits with `0` and reports `OK: <N> appendix file(s) and main overview TOC passed all checks.`

## Notes

- The script is **idempotent**: running it repeatedly updates navigation tables and the main TOC in place without duplication.
- Every appendix file must contain a top-level Markdown heading (e.g., `# Appendix D: Troubleshooting Guide`) so its title can be added to the main overview TOC.
