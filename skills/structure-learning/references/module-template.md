# Module & Study Map Templates

Use these structures when generating study `.md` files. Localize headings and prose to match the language of the user's prompt or source slides while keeping standard technical terms in English.

---

## 1. Study Map Template (`00_Study_Guide_and_Map.md`)

```markdown
# Study Guide & Material Map — <Course Name>

> **Scope:** <Range of source slides>
> **Goal:** <One-sentence overarching learning goal>

---

## 1. Module Map

| No | Module File | Source Slides | Main Focus |
| :---: | :--- | :--- | :--- |
| 1 | [01_Chapter1_<Topic>.md](./01_Chapter1_<Topic>.md) | `<slide1.pdf>`, `<slide2.pdf>` | <3-5 concise keywords> |

---

## 2. Big Picture Flow

```text
<High-level ASCII flow connecting modules end-to-end>
```

---

## 3. Effective Study Tips
1. <Key study strategy grounded in the course structure>
2. <Where common exam traps appear across chapters>
```

---

## 2. Chapter Module Template (`01_Chapter1_<Topic>.md`)

```markdown
# Module <N>: <Chapter Title>

> **Source Slides:** `<file1.pdf>` & `<file2.pptx>`
> **Learning Objectives:** <2-3 measurable learning outcomes for this chapter>

---

## 1. Big Picture & Intuition

<2-4 crisp sentences explaining the core problem this chapter solves and how the pieces fit together.>

---

## 2. <Core Topic A>

<Clear explanation broken into digestible subsections and bullet points.>

![<Descriptive caption explaining what to notice in the figure>](../diagrams/<NN_descriptive_name>.png)

### Comparison: <Concept X> vs <Concept Y>

| Aspect | <Concept X> | <Concept Y> |
| :--- | :--- | :--- |
| **Primary Goal** | ... | ... |
| **Strengths** | ... | ... |
| **Limitations / Trade-offs** | ... | ... |

---

## 3. <Core Topic B>

<Additional subsections, worked steps, formulas, or short code snippets.>

---

## 4. Common Pitfalls & Exam Traps

- **<Trap 1>:** <Common misconception> -> **Accurate rule:** <Correct behavior and why>.
- **<Trap 2>:** <Confused pair A vs B> -> **Key differentiator:** <Crisp distinction>.

---

## 5. Quick Self-Check
- [ ] <Can you explain X without looking at notes?>
- [ ] <Can you distinguish Y from Z and state when to use each?>
```
