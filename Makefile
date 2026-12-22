organization = cb3
version := 1.0.0
project_name := web_dev_class
base_name := $(organization)_$(project_name)
tag_name := 20260801
full_name := $(base_name)_$(tag_name)_$(version)

PYTHON := $(if $(wildcard .venv/bin/python3),.venv/bin/python3,python3)
COURSE ?= modern-web-dev
MODULE ?=
FILE ?=
OUT_DIR ?= dist/pdfs
PDF_ENGINE ?= auto
COMBINED ?=
DRY_RUN ?=

PDF_FLAGS := --out-dir "$(OUT_DIR)" --engine "$(PDF_ENGINE)"
ifdef COMBINED
PDF_FLAGS += --combined
endif
ifdef DRY_RUN
PDF_FLAGS += --dry-run
endif

.PHONY: help install-hooks pdf-course pdf-module pdf-lesson pdf-clean

help:
	@echo "Available targets:"
	@echo "  make install-hooks                                   Enable Git pre-commit hook (.githooks/)"
	@echo "  make pdf-course COURSE=<slug> [COMBINED=1]           Convert an entire course to PDF(s)"
	@echo "  make pdf-module COURSE=<slug> MODULE=<dir> [COMBINED=1] Convert a single module to PDF(s)"
	@echo "  make pdf-lesson FILE=<path/to/lesson.md>             Convert a single lesson to PDF"
	@echo "  make pdf-clean                                       Remove generated PDFs ($(OUT_DIR))"
	@echo ""
	@echo "Optional variables: OUT_DIR=dist/pdfs PDF_ENGINE=auto DRY_RUN=1"

install-hooks:
	chmod +x .githooks/pre-commit scripts/pre_commit.py
	git config core.hooksPath .githooks
	@echo "Git hooks enabled (core.hooksPath = .githooks)."

pdf-course:
	@if [ -z "$(COURSE)" ]; then echo "Usage: make pdf-course COURSE=<course-slug>"; exit 1; fi
	$(PYTHON) scripts/md_to_pdf.py course "$(COURSE)" $(PDF_FLAGS)

pdf-module:
	@if [ -z "$(COURSE)" ] || [ -z "$(MODULE)" ]; then echo "Usage: make pdf-module COURSE=<course-slug> MODULE=<module-dir>"; exit 1; fi
	$(PYTHON) scripts/md_to_pdf.py module "$(COURSE)" "$(MODULE)" $(PDF_FLAGS)

pdf-lesson:
	@if [ -z "$(FILE)" ]; then echo "Usage: make pdf-lesson FILE=<path/to/lesson.md>"; exit 1; fi
	$(PYTHON) scripts/md_to_pdf.py lesson "$(FILE)" $(PDF_FLAGS)

pdf-clean:
	rm -rf "$(OUT_DIR)"
