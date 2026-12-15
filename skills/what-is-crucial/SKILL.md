---
name: what-is-crucial
description: >-
  Identify and explain high-yield terms, core distinctions, and exam traps
  from each section of one or more Markdown study files. Use when the user
  asks what terms are crucial, important, or worth memorizing in a study note,
  or wants a section-by-section key-terms breakdown or glossary.
---

# What Is Crucial

Extract the highest-signal terminology, trade-offs, and easily confused pairs from each section of a study `.md` file without drowning the user in filler words.

## Workflow

### 1. Map the Source Document(s)
- Read the target `.md` file(s) and list every major section (`##` and significant `###` headings) in order.
- Match the user's language (or the source `.md` language) while keeping canonical technical terms in English.

### 2. Filter for High-Yield Terms per Section
For each section, select only terms that genuinely carry conceptual weight or exam risk:
- **Core mechanisms & definitions:** Terms that anchor how the system/model works.
- **Confused pairs & trade-offs:** Terms that look similar or represent competing choices (e.g., `no-cache` vs `no-store`, `PUT` vs `PATCH`, `401` vs `403`, `Deferred` vs `Immediate Modification`).
- **Acronyms & rules:** Protocols, metrics, guarantees, or invariants referenced repeatedly.
- **Skip:** Generic English/Indonesian prose words or self-explanatory labels.

### 3. Choose Output Mode
Follow [output-format.md](./references/output-format.md):
- **Default (Mode A — Section-by-Section Breakdown):** Present terms grouped under each original section heading, highlighting *What it means*, *Why it's crucial / exam trap*, and *Often confused with*.
- **Glossary File (Mode B — Standalone `.md`):** When the user asks to save a glossary or passes an entire `Modul_Belajar/` folder, also generate `Glosarium_<Topic>.md` (alphabetical A–Z grouped format, with section origin noted).

### 4. Verify Grounding and Coverage
- Confirm every section in the target `.md` is represented in order.
- Ground every definition in the source `.md`. If you add helpful extra context not explicitly stated in the file, mark it clearly as extra context.
