# what-is-this-about

An open-source collection of custom [Antigravity](https://antigravity.google) agent skills for turning raw lecture slides into structured Markdown study modules, interactive tutoring sessions, key-term breakdowns, concept explanations, and trap-aware mock exams.

## Available Skills

| Skill | Purpose | Key Outputs |
| :--- | :--- | :--- |
| [`structure-learning`](./skills/structure-learning/SKILL.md) | Convert PDF or PPTX lecture slides into structured `.md` modules with only the visual images crucial for understanding. | `notes/*.md`, `diagrams/*.png`, `00_Study_Guide_and_Map.md` |
| [`what-is-crucial`](./skills/what-is-crucial/SKILL.md) | Extract high-yield terms, distinctions, and exam traps section-by-section from `.md` notes. | Inline breakdown or `Glossary_<Topic>.md` |
| [`focus-study`](./skills/focus-study/SKILL.md) | Interactive section-by-section tutoring and quizzing until completion, followed by a diagnostic review report. | `Study_Report_<Module>.md` |
| [`mock-test`](./skills/mock-test/SKILL.md) | Ask your preferred question counts and generate a mock exam with trick MCQs, True/False, case studies, and separated answer keys. | `Mock_Exam_<Topic>.md` |
| [`explain-this-please`](./skills/explain-this-please/SKILL.md) | Explain any requested concept in a strict 4-part structure: (a) what, (b) why, (c) example, (d) related materials. | Structured in-chat explanation |

## Study Pipeline

```text
PDF / PPTX ──► [structure-learning] ──► notes/*.md + diagrams/*.png
                                              │
         ┌────────────────────┬───────────────┼───────────────────┐
         ▼                    ▼               ▼                   ▼
 [what-is-crucial]     [focus-study]   [explain-this-please]  [mock-test]
  Key terms /          Interactive Q&A   (a)(b)(c)(d)          Trick MCQs, T/F &
  Glossary.md          + Report .md      deep-dive             Case Studies .md
```

All skills automatically adapt to the language of your prompt or source slides while keeping canonical technical terms in English. See [`docs/study-conventions.md`](./docs/study-conventions.md) for the shared folder and naming conventions.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/jenka-h/what-is-this-about.git
```

### 2. Register the skills in Antigravity

**Option A — Global (available in every workspace):**  
Add the `skills/` directory to `~/.gemini/config/skills.json`:

```json
{
  "entries": [
    {
      "path": "/path/to/what-is-this-about/skills"
    }
  ]
}
```

**Option B — Project-local (inside a single study repository):**  
Add `.agents/skills.json` at your project root pointing to your cloned `skills/` directory, or copy the folders you want into `.agents/skills/`.

## Prerequisites

All skills work out of the box with Antigravity. For `structure-learning`'s slide extractor ([`extract_slides.py`](./skills/structure-learning/scripts/extract_slides.py)):

- **Python 3.10+** (uses only the Python standard library — no `pip install` needed).
- **PDF support (optional):** `poppler-utils` (`pdftotext`, `pdftoppm`, and optionally `pdfimages`).
- **PPTX slide rendering (optional):** LibreOffice (`soffice`) if you want full rendered slide PNGs in addition to extracted `ppt/media/` images and XML text/speaker notes.

## Quick-Start Example Prompts

- **Convert slides to notes:** *"Use `structure-learning` on `slides/` to generate structured study modules and crucial diagrams."*
- **Find key terms:** *"Use `what-is-crucial` to pull out the crucial terms from each section of `notes/01_Chapter1_HTTP.md`."*
- **Interactive study session:** *"Run `focus-study` on `notes/01_Chapter1_HTTP.md` and quiz me section by section."*
- **Generate a mock exam:** *"Use `mock-test` on `notes/` to build a final practice exam."*
- **Explain a concept:** *"Use `explain-this-please` to explain Head-of-Line Blocking."*

## Contributing

Contributions are welcome! To add or improve a skill:

1. Create or edit `skills/<skill-name>/SKILL.md` with valid `name` and `description` YAML frontmatter.
2. Place bulky templates under `references/` and helper scripts under `scripts/`.
3. Keep workflows self-contained, workspace-agnostic, and free of personal/machine-specific paths.
4. Open a pull request describing what the skill does and how you verified it.

## License

MIT — see [`LICENSE`](./LICENSE).
