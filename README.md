# Courses

[![Discord](https://img.shields.io/badge/Discord-Join%20Course%20Community-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.gg/3H8EXZNKn)
![Platforms](https://img.shields.io/badge/Platforms-macOS%20%7C%20Windows-lightgrey?style=for-the-badge)

Self-paced, hands-on software engineering courses built around real projects you design, test, package, and deployment from scratch.

## Available Courses

| Course                                                                                  | Description                                                                                                                                                                           | Start Here                                                                                 |
|-----------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| [Modern Web Application and Deployment](courses/modern-web-dev/README.md)               | Build, test, containerize, and deploy **TaskTrail**, a multi-user Flask + PostgreSQL web application (Modules 0–11 available, plus Appendices A–F and Checkpoint Quizzes).            | [Course Overview & TOC](courses/modern-web-dev/modules/0-course-overview-sheet.md)         |
| [Distributed Design: API Development with Go](courses/distributed-design-api/README.md) | Design, implement, test, and deploy a distributed **Go** API application using GitHub and AWS, working from implementation briefs and supplied test suites (Modules 01–05 available). | [Course Overview & TOC](courses/distributed-design-api/modules/0-course-overview-sheet.md) |

## Repository Layout

```text
.
├── README.md                          # Course catalog & PDF export guide (this file)
├── Makefile                           # PDF conversion targets (course, module, lesson)
├── scripts/
│   └── md_to_pdf.py                   # Markdown-to-PDF conversion helper
├── shared/
│   └── images/                        # Assets shared across courses
├── courses/
│   ├── modern-web-dev/                # Modern Web Application and Deployment (Python / Flask)
│   │   ├── README.md
│   │   ├── modules/                   # Course overview + Modules 0–12
│   │   ├── appendices/                # Appendices A–H
│   │   ├── quizzes/                   # Checkpoint quizzes and answer keys
│   │   └── images/                    # Course-specific diagrams
│   └── distributed-design-api/        # Distributed Design: API Development with Go
│       ├── README.md
│       ├── modules/                   # Course overview + Modules 01–05
│       └── appendices/                # Appendix A (External Resources Reference)
└── .agents/                           # Shared course authoring skills and hooks
```

## Converting Course Markdown Files to PDF

Any course, module, or individual lesson `.md` file can be exported to PDF using **Pandoc** and a lightweight PDF engine such as **Typst** (recommended) or **WeasyPrint**.

### Prerequisites

Install `pandoc` and `typst` using your package manager:

**macOS (Terminal):**

```bash
brew install pandoc typst
```

**Windows (PowerShell, Administrator):**

```powershell
choco install pandoc typst -y
```

*(Other Pandoc PDF engines such as `weasyprint`, `xelatex`, `pdflatex`, or `wkhtmltopdf` are also detected automatically, or you can pick one explicitly with `PDF_ENGINE=<engine>`.)*

### Makefile Targets

Run these commands from the repository root. Generated PDFs are written under `dist/pdfs/` (ignored by Git) with GitHub navigation bars stripped automatically:

| Target       | Required Variables           | Optional Variables                    | Description                                                                        |
|--------------|------------------------------|---------------------------------------|------------------------------------------------------------------------------------|
| `pdf-course` | `COURSE=<course-slug>`       | `COMBINED=1`, `OUT_DIR`, `PDF_ENGINE` | Convert an entire course (overview, all modules, appendices, and quizzes) to PDFs. |
| `pdf-module` | `COURSE=<slug> MODULE=<dir>` | `COMBINED=1`, `OUT_DIR`, `PDF_ENGINE` | Convert all `.md` files in a single module to PDFs (or one combined module PDF).   |
| `pdf-lesson` | `FILE=<path/to/lesson.md>`   | `OUT_DIR`, `PDF_ENGINE`               | Convert a single lesson, appendix, or quiz `.md` file to PDF.                      |
| `pdf-clean`  | None                         | `OUT_DIR`                             | Delete generated PDFs in `dist/pdfs/`.                                             |
| `help`       | None                         | None                                  | Show available targets and usage examples.                                         |

**Examples:**

```bash
# Convert an entire course into individual PDFs under dist/pdfs/modern-web-dev/
make pdf-course COURSE=modern-web-dev

# Convert an entire course into a single combined PDF (dist/pdfs/modern-web-dev.pdf)
make pdf-course COURSE=modern-web-dev COMBINED=1

# Convert a single module into individual PDFs
make pdf-module COURSE=modern-web-dev MODULE=1-git

# Convert a single module into one combined PDF (dist/pdfs/modern-web-dev/1-git.pdf)
make pdf-module COURSE=modern-web-dev MODULE=1-git COMBINED=1

# Convert a single lesson file to PDF
make pdf-lesson FILE=courses/modern-web-dev/modules/1-git/01-git-your-projects-time-machine.md

# Preview planned conversions without generating files
make pdf-module COURSE=modern-web-dev MODULE=1-git DRY_RUN=1

# Remove all generated PDFs
make pdf-clean
```

### Converting a File Directly with `pandoc`

If you prefer to convert a single `.md` file without `make`:

```bash
pandoc courses/modern-web-dev/modules/1-git/01-git-your-projects-time-machine.md \
  --from=gfm \
  --pdf-engine=typst \
  -V geometry:margin=0.85in \
  -o 01-git-basics.pdf
```

## Instructor & Contact Information

<img src="shared/images/cafe_dumonde.jpeg" alt="Charles Burrell" width="240" />

**Charles Burrell** is a US Navy veteran with a degree in Informatics from the University of Washington. Over 20 years he has worked at more than half a dozen companies, and he built these courses to share what he has learned along the way.

- **Email:** [deltafront@gmail.com](mailto:deltafront@gmail.com)
- **Discord:** [https://discord.gg/3H8EXZNKn](https://discord.gg/3H8EXZNKn) (discuss issues and ask for help)
