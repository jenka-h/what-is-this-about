---
name: structure-learning
description: >-
  Convert PDF or PPTX lecture slides into structured Markdown study modules with
  only the visual images crucial for understanding. Use when the user asks to
  turn slides, PDFs, or PowerPoint decks into structured notes, study modules,
  or a course study map.
---

# Structure Learning

Turn raw `.pdf` or `.pptx` lecture materials into clean, exam-ready `.md` study modules with carefully curated visual diagrams.

## Workflow

### 1. Discover Inputs and Output Paths
- Locate the source `.pdf` or `.pptx` file(s) (for example, inside `slides/` or an existing slide directory in the course folder).
- Determine output directories in the course folder (respecting existing directories if present, or creating defaults):
  - `notes/` for structured `.md` chapters and the study map.
  - `diagrams/` for curated visual `.png` files.
- Match the language of the user's prompt or source slides while keeping canonical technical terms in English.

### 2. Extract Slide Text and Visual Candidates
Run [extract_slides.py](./scripts/extract_slides.py) into a temporary directory under `/tmp/` (never leave raw extraction dumps inside the study folder):

```bash
python3 ./scripts/extract_slides.py --input <source_pdf_pptx_or_dir> --output /tmp/extract_<course> --extract-embedded
```

- Pass `--render-pptx` as well if LibreOffice (`soffice`) is installed and you want full rendered PNGs for `.pptx` slides in addition to extracted `ppt/media/` images.
- Inspect `/tmp/extract_<course>/manifest.json` and `/tmp/extract_<course>/extracted_text.md`.

### 3. Curate Crucial Visuals (Do Not Dump Every Slide)
Review candidate slide PNGs and embedded images with `read_file` to decide which visuals are **crucial for understanding**:

- **Keep:** Architecture diagrams, protocol/sequence flows, state machines, ERDs, timelines, memory layouts, mathematical plots, or visual comparisons that text alone cannot convey cleanly.
- **Skip:** Title slides, agenda/outline slides, plain bullet-list slides, decorative clip art, speaker photos, and repetitive headers/footers.
- **Convert simple flows/tables to Markdown:** If a slide is just a simple linear flow or table, prefer crisp Markdown tables or ASCII/Mermaid diagrams over an image; reserve `diagrams/` for genuine visual figures.

Copy only the selected visuals into `diagrams/` using descriptive, prefixed names (e.g., `01_http_evolution.png`, `03_recovery_wal_flow.png`). If a rendered PDF page contains excess whitespace or surrounding bullet text around a single diagram, crop or note the specific figure cleanly before saving to `diagrams/`.

### 4. Write Structured Markdown Modules
Synthesize the extracted text and selected visuals into numbered chapter files inside `notes/` (e.g., `01_Chapter1_HTTP_and_Web_Architecture.md`) following [module-template.md](./references/module-template.md).

Rules while writing:
- Group related slide decks logically into cohesive chapters rather than blindly creating one giant dump per slide.
- Embed each chosen visual right where the concept is explained using relative Markdown links:
  `![Concise description](../diagrams/01_http_evolution.png)`
- Include structured comparison tables for trade-offs and easily confused concepts.
- End every chapter with a **Common Pitfalls & Exam Traps** section grounded in the slide material.

### 5. Create or Update the Study Map
Create `00_Study_Guide_and_Map.md` in `notes/` indexing every module, its source slide files, its main focus, and an overall Big Picture diagram/flow connecting the chapters (see [module-template.md](./references/module-template.md)).

### 6. Verify Outputs
- Confirm every `![](../diagrams/...)` link in `notes/*.md` resolves to an existing `.png` file in `diagrams/`.
- Confirm no unused temporary extraction files were created inside the course directory.
- Report the created modules, study map, and curated diagram count to the user with clickable file links.
