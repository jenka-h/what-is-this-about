---
name: focus-study
description: >-
  Guide the user interactively through a study Markdown file section by
  section, teaching core intuition, questioning the user until finished, and
  generating a .md summary report of what to learn and what the user missed.
  Use when the user wants to actively study, quiz, or drill through a note.
---

# Focus Study

Run an interactive tutor-and-quiz session over a target `.md` module until every planned section is covered, then write a personalized `.md` diagnostic report.

## Workflow

### 1. Scope the Session
- Read the target `.md` file completely and extract its ordered list of study sections (`##` headings, skipping pure checklists or meta headers).
- Present the section roadmap briefly to the user and confirm:
  - Whether to cover **all sections** or specific sections only.
  - Preferred pace/depth if they have a preference (default: concise walkthrough + 1–2 probing questions per section).
- Match the user's language (or source `.md` language) while preserving canonical technical terms in English.

### 2. Interactive Teach → Question → Feedback Loop
Work through **one section at a time**:

1. **Teach concisely:** Summarize the section's mental model, key mechanism, and main trap in 3–6 crisp bullets (do not dump the entire `.md` verbatim).
2. **Question and stop:** Ask 1–2 focused questions targeting understanding rather than copy-paste recall (e.g., *why* something happens, a trade-off choice, a short "what happens if..." scenario, or a common pitfall). **Stop and wait for the user's response** before moving to the next section.
3. **Evaluate honestly:**
   - Confirm what the user got right.
   - Gently correct any misconception or missing nuance.
   - If a core concept in the section was missed or shaky, ask one quick follow-up check (or clarify and flag it) before advancing.
4. **Track progress internally:** After each section, record:
   - Status: `Mastered`, `Partial`, or `Missed`
   - Exact concept/trap missed, the user's misconception, and the accurate rule.

### 3. Generate the Post-Session `.md` Summary Report
Once all planned sections are finished—or immediately if the user asks to `"stop"` or `"wrap up"`—create a `.md` report alongside the source file (e.g., `Study_Report_<ModuleStem>.md`) using [report-template.md](./references/report-template.md).

Report requirements:
- **What You Mastered:** Sections and concepts answered accurately without hints.
- **What You Missed / Need to Learn:** Specific gaps, misconceptions vs. accurate answers, and tricky distinctions revealed during questioning.
- **Actionable Next Steps:** Concrete review targets (e.g., re-drilling weak sections, reviewing specific subsections, or running `mock-test`).

### 4. Verify Before Finishing
- Verify the written report reflects every missed or partial answer observed in the session—never invent scores or fabricate mastery for skipped sections (mark skipped sections clearly as `Not Covered`).
- Share a clickable link to the generated `Study_Report_<ModuleStem>.md` file.
