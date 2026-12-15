---
name: explain-this-please
description: >-
  Explain any concept requested by the user using a strict four-part
  structure: (a) what the concept is, (b) why we need to learn it, (c) a
  concrete example, and (d) related materials and concepts. Use whenever the
  user asks to explain a term, topic, or concept, or invokes
  explain-this-please.
---

# Explain This Please

Provide a clear, memorable explanation of any concept using a consistent four-part structure grounded in the user's study notes whenever available.

## Workflow

### 1. Ground in Workspace Context (If Present)
- Identify the target concept(s) in the user's prompt.
- If the active workspace contains study `.md` files (e.g., `notes/*.md`, existing study modules, or a glossary), quickly search and read the matching section(s) so your definitions align with the course terminology and you can link directly to them in part **(d)**.
- Match the user's prompt language while keeping canonical technical terms in English.

### 2. Respond Using the Strict 4-Part Structure
Always include all four labeled sections in this exact order:

#### (a) What is the concept
- Give a crisp plain-language definition in 1–2 sentences, followed by the core mental model or how it works under the hood.

#### (b) Why we need to learn this
- Explain the real problem this concept solves (what breaks or gets slower/unsafe without it) and why it matters practically or in exams.

#### (c) Example of it
- Provide one concrete, easy-to-follow example—a mini scenario, short code/SQL/HTTP snippet, or crisp analogy—that makes the mechanics click immediately.

#### (d) Related materials
- **In your study notes:** Clickable links (`[filename](file:///...)#section` or relative links) to relevant chapters, glossaries, or diagrams found in the workspace (if none exist in the workspace, note that no local study files matched).
- **Adjacent & contrasting concepts:** 2–4 closely related, prerequisite, or easily confused concepts (e.g., "Compare with `X` vs `Y`") so the user knows what to read next.

### 3. Keep It Crisp
- Avoid filler intros or repeating the same point across sections. Each section `(a)`–`(d)` should have a distinct job.
