# Exam Template — `mock-test`

Use this structure when writing `Mock_Exam_<Topic>.md`. Keep Parts A, B, and C spoiler-free; place all answers and explanations in Part D. Localize headings and labels to match the user's prompt or source `.md` language while keeping canonical technical terms in English.

```markdown
# Mock Exam & Answer Key — <Course / Topic>

> **Scope:** <List of modules or sections covered>
> **Focus:** Crucial concepts, trade-offs, and common pitfalls (trick questions).
> **Instructions:** Complete **Part A**, **Part B**, and **Part C** before scrolling down to **Part D (Answer Key & Explanations)**!

---

## Part A: Trick Multiple-Choice Questions (<N> Questions)

### Question 1 (<Module / Section>)
<Realistic scenario, code snippet, or nuanced claim to evaluate.>
- A. <Plausible misconception 1>
- B. <Correct, nuanced answer>
- C. <Plausible misconception 2>
- D. <Partially true statement with a fatal flaw>

---

## Part B: True / False (<K> Statements)

### Statement 1 (<Module / Section>)
<Single unambiguous statement testing an edge case, reversed rule, or common misconception.>
- `[ ]` True  /  `[ ]` False

---

## Part C: Case Studies & Analysis (<M> Cases)

### Case 1 (<Module / Section>)
**Context:** <Short concrete system, query, or code snippet.>

**Questions:**
1. Identify the primary bug, bottleneck, or risk in the scenario above.
2. Propose the best fix and explain its trade-offs.

---

## Part D: Answer Key & Explanations

### Part A Key & Distractor Breakdown
- **Question 1 — Answer: B**
  - **Why correct:** <Clear explanation grounded in source material.>
  - **Why distractors fail:**
    - `A`: <Specific flaw>
    - `C`: <Specific flaw>
    - `D`: <Specific flaw>

### Part B Key & Explanations
- **Statement 1 — Answer: False**
  - **Explanation:** <Why the statement is True or False, plus the corrected rule if False.>

### Part C Explanations & Rubric
- **Case 1:**
  - **Required points (Rubric):**
    1. <Key flaw/diagnosis (weight X%)>
    2. <Proposed fix + trade-off justification (weight Y%)>
```
