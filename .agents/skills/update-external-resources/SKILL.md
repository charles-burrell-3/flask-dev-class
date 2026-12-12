---
name: update-external-resources
description: >-
  Audits all course Markdown files under `modules/` for newly added external URLs,
  libraries, tools, or services missing from `modules/appendices/appendix-e-external-resources.md`,
  categorizes them taxonomically into the appendix, reformats its tables, and verifies
  complete coverage. Use when new lessons, modules, or external links/tools are added,
  or when the user asks to refresh or update the external resources appendix.
---

# Update External Resources Appendix

Keeps `courses/<course>/modules/appendices/appendix-e-external-resources.md` (*Appendix E: External Resources Reference*) up to date whenever new external links, libraries, tools, CDNs, or services are added anywhere in a course.

## Procedure

1. **Audit the course for untracked external resources:**

   ```bash
   # Audit all courses under courses/*/
   .venv/bin/python3 .agents/skills/update-external-resources/scripts/audit_external_resources.py

   # Or audit a specific course
   .venv/bin/python3 .agents/skills/update-external-resources/scripts/audit_external_resources.py --course modern-web-dev
   ```

   Helper script: [audit_external_resources.py](./scripts/audit_external_resources.py)

   The script scans all Markdown files under `modules/` (ignoring `localhost`, `127.0.0.1`, `example.com`, `*.example`, and placeholder URLs) and reports:
   - Any external `http://` or `https://` URLs not yet listed in Appendix E, along with the module/file where they appear.
   - Any tools or Python packages installed via `uv add`, `brew install`, or `choco install` not yet referenced in Appendix E.

2. **Also scan any newly added or edited lessons** for notable external tools, services, or specifications mentioned by name (even if no explicit URL or install command appears in the lesson text).

3. **Add missing entries taxonomically to `modules/appendices/appendix-e-external-resources.md`:**
   - Place each new resource under the best-fitting existing section:
     - `## Course Community & Support`
     - `## Package Managers & Developer Environment`
     - `## Version Control & Collaboration`
     - `## Web Framework & Core Python Libraries`
     - `## Frontend, UI & Diagramming`
     - `## Databases, ORMs & Migrations`
     - `## Authentication & Web Security`
     - `## Testing, Coverage & Code Quality`
     - `## Containers, Infrastructure & Deployment`
   - Create a new `## <Category>` section only if a resource genuinely does not fit any existing category.
   - Follow the standard 4-column table format:
     ```markdown
     | Resource | Link | Used in | Notes |
     ```
   - For tools/packages discovered from install commands without an explicit URL, link to their official documentation or PyPI/package homepage.
   - If an already-listed resource is now used in additional modules, update its `Used in` cell as appropriate.

4. **Format the appendix and refresh the main TOC** using the `format-appendices` skill script:

   ```bash
   .venv/bin/python3 .agents/skills/format-appendices/scripts/format_appendices.py courses/<course>/modules/appendices/appendix-e-external-resources.md
   ```

5. **Verify complete coverage and formatting:**

   ```bash
   .venv/bin/python3 .agents/skills/update-external-resources/scripts/audit_external_resources.py --check
   .venv/bin/python3 .agents/skills/format-appendices/scripts/format_appendices.py --check
   ```

   Confirm both commands exit with `0`.
