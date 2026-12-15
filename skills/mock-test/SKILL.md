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

### 2. Design Balanced Exam Coverage
Unless the user specifies a custom count or format, target:
- **Part A — Trick Multiple-Choice Questions (15–20 questions):** Spread evenly across all modules/sections. Every question must test a nuanced distinction, cause-and-effect, or realistic trap—never "What does X stand for?".
- **Part B — Case Studies / Code & Architecture Analysis (3–5 questions):** Realistic debugging, design-choice, or scenario-evaluation problems requiring multi-concept reasoning.
- **Part C — Answer Key & Explanations:** Placed strictly at the bottom (or in a separate file if the user requests it) so Part A and Part B contain zero inline spoilers.

### 3. Craft High-Quality Trick Questions & Distractors
Follow [exam-template.md](./references/exam-template.md):
- Make all 4 options (`A`–`D`) plausible, similar in length/tone, and free of obvious throwaway jokes.
- Anchor distractors in real student misconceptions (e.g., confusing `no-cache` with `no-store`, `401` with `403`, `HTTP/2` solving TCP HoL blocking, or `SSI` preventing write skew).
- In **Part C**, explain both **why the correct choice is right** and **why each wrong option fails**.

### 4. Save and Verify
- Write the exam to `Mock_Ujian_<Topic>.md` (or the path specified by the user).
- Verify:
  1. Every question maps cleanly to concepts present in the source `.md` file(s).
  2. Each MCQ has a single unambiguous correct answer.
  3. Answer keys in Part C match the question numbers and option letters in Parts A and B, with zero spoilers leaked earlier in the document.
- Return a clickable link to the generated mock exam file along with its question breakdown.
