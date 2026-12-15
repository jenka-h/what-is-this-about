---
name: mock-test
description: >-
  Create a final mock exam testing crucial concepts, trade-offs, and trick
  questions from one or more Markdown study files, complete with separated
  answer keys and distractor explanations. Use when the user asks for a mock
  exam, practice test, trick questions, or UTS/UAS exam prep on study notes.
---

# Mock Test

Generate a realistic, trap-aware mock exam `.md` file that tests deep understanding rather than superficial definition recall.

## Workflow

### 1. Analyze Source Material and Mine Traps
- Read the target `.md` file(s) (either a single module or an entire `Modul_Belajar/` folder).
- Explicitly extract:
  - *Common Pitfalls & Exam Traps* sections.
  - Comparison tables and trade-off decisions ("when to use X vs Y").
  - Edge cases, order-of-execution rules, protocol headers/states, and failure modes.
- Match the language of the user or source `.md` files while keeping canonical technical terms in English.

### 2. Ask the User for Question Counts Before Generating
- Unless the user already specified exact question counts in their prompt, **ask the user how many questions they want** for each section before writing the exam file, and wait for their reply:
  - **Part A — Trick Multiple-Choice Questions** (suggested default: `15`)
  - **Part B — True / False Questions (`Benar / Salah`)** (suggested default: `10`)
  - **Part C — Case Studies / Code & Architecture Analysis** (suggested default: `3–5`)
- Spread the confirmed question counts evenly across all target modules/sections.

### 3. Design Balanced Exam Coverage
Structure the exam into four clearly separated parts:
- **Part A — Trick Multiple-Choice Questions:** Every question must test a nuanced distinction, cause-and-effect, or realistic trap—never "What does X stand for?".
- **Part B — True / False Questions (`Benar / Salah`):** Concise, tricky statements targeting subtle edge cases, reversed rules, or absolutes ("always"/"never"). False statements must be genuinely plausible traps rather than obviously silly claims.
- **Part C — Case Studies / Code & Architecture Analysis:** Realistic debugging, design-choice, or scenario-evaluation problems requiring multi-concept reasoning.
- **Part D — Answer Key & Explanations:** Placed strictly at the bottom (or in a separate file if the user requests it) so Parts A–C contain zero inline spoilers.

### 4. Craft High-Quality Trick Questions, True/False & Distractors
Follow [exam-template.md](./references/exam-template.md):
- **MCQs (Part A):** Make all 4 options (`A`–`D`) plausible, similar in length/tone, and free of obvious throwaway jokes. Anchor distractors in real student misconceptions (e.g., confusing `no-cache` with `no-store`, `401` with `403`, `HTTP/2` solving TCP HoL blocking, or `SSI` preventing write skew).
- **True/False (Part B):** Keep each statement unambiguous (`True` or `False`, never half-true) and balance `True` vs `False` items so the user cannot guess by pattern.
- **Explanations (Part D):** For Part A, explain both **why the correct choice is right** and **why each wrong option fails**. For Part B, state `Benar` or `Salah`, explain why, and provide the **corrected rule** whenever the statement is False.

### 5. Save and Verify
- Write the exam to `Mock_Ujian_<Topic>.md` (or the path specified by the user).
- Verify:
  1. Every question maps cleanly to concepts present in the source `.md` file(s).
  2. Each MCQ has a single unambiguous correct answer, and every True/False statement is unambiguously True or False.
  3. Answer keys in Part D match the question numbers, option letters, and True/False verdicts in Parts A–C, with zero spoilers leaked earlier in the document.
- Return a clickable link to the generated mock exam file along with its question breakdown.
