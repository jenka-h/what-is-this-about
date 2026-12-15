# what-is-this-about

A personal repository for maintaining customized Antigravity skills, starting with a five-skill study workflow tailored for turning lecture slides into structured Markdown notes, interactive study sessions, key-term extraction, concept deep-dives, and mock exams.

## Available Skills

| Skill | Purpose | Key Outputs |
| :--- | :--- | :--- |
| [`structure-learning`](./skills/structure-learning/SKILL.md) | Convert PDF or PPTX lecture slides into structured `.md` modules with crucial visuals. | `Modul_Belajar/*.md`, `diagrams/*.png`, `00_Panduan_Belajar_dan_Peta_Materi.md` |
| [`what-is-crucial`](./skills/what-is-crucial/SKILL.md) | Extract high-yield terms, distinctions, and exam traps section-by-section from `.md` notes. | Inline section breakdown or `Glosarium_<Topic>.md` |
| [`focus-study`](./skills/focus-study/SKILL.md) | Interactive section-by-section tutoring and quizzing until completion, followed by a review report. | `Study_Report_<Module>.md` |
| [`mock-test`](./skills/mock-test/SKILL.md) | Generate a final mock exam testing crucial concepts, trade-offs, and common trick questions. | `Mock_Ujian_<Topic>.md` |
| [`explain-this-please`](./skills/explain-this-please/SKILL.md) | Explain any requested concept in a strict 4-part structure: (a) what, (b) why, (c) example, (d) related materials. | Structured in-chat explanation |

## Study Pipeline

```text
PDF / PPTX ──► [structure-learning] ──► Modul_Belajar/*.md + diagrams/*.png
                                                │
          ┌────────────────────┬────────────────┼───────────────────┐
          ▼                    ▼                ▼                   ▼
  [what-is-crucial]     [focus-study]   [explain-this-please]  [mock-test]
   Key terms /          Interactive Q&A   (a)(b)(c)(d)          Trick MCQs &
   Glosarium.md         + Report .md      deep-dive             Case Studies .md
```

Shared conventions for course folders, file naming, language matching, and image links are documented in [`docs/study-conventions.md`](./docs/study-conventions.md).

## Registering Globally in Antigravity

To make all skills in this repository available across every workspace (such as your study vault), add the `skills/` directory to `~/.gemini/config/skills.json`:

```json
{
  "entries": [
    {
      "path": "/home/Jenka/Repo/what-is-this-about/skills"
    }
  ]
}
```

Any new skill added under `skills/<skill-name>/SKILL.md` will be discovered automatically.
