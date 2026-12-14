---
name: format-module
description: >-
  Formats a specified course module directory under `modules/` by generating or updating
  the lesson TOC table in the module overview file, adding single-row navigation tables
  at the top and bottom of every lesson file, generating or updating the `Written review`
  template (from all lesson `Check yourself` questions) in `*-review.md` for
  `docs/module-<N>-review.txt`, reformatting all Markdown tables in the module, verifying
  that any lesson creating a Git tag updates and pushes `CHANGELOG.md` with an annotated
  tag summary, and refreshing the main course overview TOC in
  `modules/0-course-overview-sheet.md`. Use when the user asks to format, update
  navigation, generate a TOC, or reformat tables for a specific module.
---

# Format Course Module

Applies consistent navigation, table-of-contents links, and Markdown table formatting to a single course module directory (e.g., `courses/modern-web-dev/modules/10-docker`).

## What This Skill Applies

1. **Overview TOC (`00-overview.md` or `00-setup.md`)**
   - Generates or updates the `## The lessons` table (`| Lesson | Topic | You'll install |`) with relative links to every existing lesson file in the module.
   - Preserves existing custom topic wording, `You'll install` entries, and unlinked placeholder rows for planned lessons whose files do not exist yet.
2. **Lesson Navigation Tables (all `[0-9][0-9]-*.md` lessons except `00-*`)**
   - Adds or updates a single-row GFM table at both the **top** and **bottom** of each lesson containing:
     - Link to previous lesson in the module (`[← Previous: Lesson X.Y](...)`, omitted on the first lesson)
     - Link to the module overview (`[Module Overview](00-overview.md)` or `00-setup.md`)
     - Link to the main course overview (`[Course Overview](../0-course-overview-sheet.md)`)
     - Link to next lesson in the module (`[Next: Lesson X.Z →](...)`, omitted on the last lesson)
3. **Reformat Tables (all `.md` files in the module)**
   - Aligns all column pipes and separator rows across every Markdown table in the module (matching PyCharm's `Reformat Table` style), skipping fenced code blocks and respecting escaped pipes (`\|`).
4. **Main Course Overview TOC (`modules/0-course-overview-sheet.md`)**
   - Regenerates the `## Table of Contents` section linking every module overview, every lesson in each module, and every appendix under `courses/<course>/appendices/`.
5. **Tag & `CHANGELOG.md` Compliance (any lesson that creates a Git tag)**
   - Verifies that every lesson running `git tag <tag>` also:
     - Instructs the learner to review commits since the previous tag (`git log <prev-tag>..HEAD --oneline`), add a `## [<tag>]` summary section to `CHANGELOG.md`, and commit & push `CHANGELOG.md` (on their feature branch before merging a PR to `main`).
     - Creates an annotated tag with a summary message (`git tag -a <tag> -m "<summary>"`) and pushes it (`git push origin <tag>`).
6. **Written Review Template (`*-review.md`)**
   - Automatically extracts every bullet question from the `Check yourself` section of all non-review lessons in the module and generates (or updates in place) a `Written review` section in `*-review.md`.
   - Includes a copyable template for `docs/module-<N>-review.txt`, Git commit/push commands, and instructions to send the GitHub link (`https://github.com/<your-username>/tasktrail/blob/main/docs/module-<N>-review.txt`) to the instructor.
   - Verifies that the review lesson's own `Check yourself` / `Check yourself and finish` section does **not** repeat Q&A questions already present in `Written review` (keep completion checkboxes `- [ ] ...` and only genuinely new wrap-up questions).
7. **Live Demo Tasks (`*-review.md`, Modules 2+)**
   - Verifies that every Module 2+ review lesson includes a `## Live demo` (or `### Live demo`) section with 3–5 concrete, module-specific live walkthrough tasks for demonstrating the module's deliverables to the instructor.

## Procedure

1. **Run the formatting script** on the target module (accepts `courses/<course>/modules/<dir>` or `<dir>` when unique):

   ```bash
   .venv/bin/python3 .agents/skills/format-module/scripts/format_module.py courses/<course>/modules/<module_dir>
   ```

   Helper script: [format_module.py](./scripts/format_module.py)

2. **Check `You'll install` for newly added TOC rows:**
   - If the script prints a `NOTE:` that new lesson rows were added to `## The lessons`, inspect those lesson files for any installed tools or packages (e.g., `uv add`, `brew install`, `choco install`, Docker Desktop) and update the `You'll install` column accordingly.
   - If you edited the overview file, re-run the script so the overview table stays reformatted.

3. **Resolve any tag/changelog warnings for lessons that create Git tags:**
   - If the script reports an error for a lesson creating a tag without updating `CHANGELOG.md`, without using `git tag -a <tag> -m "<summary>"`, or without `git push origin <tag>`, update that lesson to include:
     - Reviewing commits since the previous tag (`git log <prev-tag>..HEAD --oneline`)
     - Adding a `## [<tag>]` summary section to `CHANGELOG.md`, committing, and pushing it (before merging the PR when tagging `main`)
     - Creating and pushing an annotated tag (`git tag -a <tag> -m "<summary>"` and `git push origin <tag>`)

4. **Add `Live demo` tasks and deduplicate `Check yourself` on review lessons:**
   - If the script reports a missing `Live demo` section on a Module 2+ `*-review.md` file, add a `## Live demo` (or `### Live demo` matching the file's section heading level) right before `Written review` with 3–5 concrete, module-specific walkthrough tasks (running the app/tools, demonstrating key features/edge cases, and explaining 1–2 core concepts).
   - If the script flags any redundant Q&A questions (or an `"And you should be able to answer these..."` recap block) in the review lesson's `Check yourself` section that are already in `Written review`, remove the duplicates while keeping the `- [ ]` completion checklist.

5. **Verify the module passes all checks:**

   ```bash
   .venv/bin/python3 .agents/skills/format-module/scripts/format_module.py <module_dir> --check
   ```

   Confirm it exits with `0` and reports `OK: <module> (...) and main overview TOC passed all checks.`

## Notes

- The script is **idempotent**: running it repeatedly on an already-formatted module updates links in place without duplicating navigation tables or TOC rows.
- If a table cell contains a literal pipe character (including inside inline code spans), escape it as `\|` so the table formatter and GitHub Markdown do not split the cell.
