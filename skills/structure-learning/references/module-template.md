# Module & Study Map Templates

Use these structures when generating `Modul_Belajar/*.md` files. Match the language of the user or source slides while keeping standard technical terms in English.

---

## 1. Study Map Template (`00_Panduan_Belajar_dan_Peta_Materi.md`)

```markdown
# Panduan Belajar & Peta Materi — <Course Name>

> **Cakupan:** <Range of source slides>
> **Tujuan:** <One-sentence overarching learning goal>

---

## 1. Peta Modul Belajar

| No | File Modul | Sumber Slide | Fokus Utama |
| :---: | :--- | :--- | :--- |
| 1 | [01_Bab1_<Topic>.md](./01_Bab1_<Topic>.md) | `<slide1.pdf>`, `<slide2.pdf>` | <3-5 concise keywords> |

---

## 2. Alur Keterkaitan Konsep (*Big Picture*)

```text
<High-level ASCII flow connecting modules end-to-end>
```

---

## 3. Tips Belajar Efektif
1. <Key study strategy grounded in the course structure>
2. <Where common exam traps appear across chapters>
```

---

## 2. Chapter Module Template (`01_Bab1_<Topic>.md`)

```markdown
# Modul <N>: <Chapter Title>

> **Sumber Slide:** `<file1.pdf>` & `<file2.pptx>`
> **Target Pemahaman:** <2-3 measurable learning outcomes for this chapter>

---

## 1. Peta Konsep & Intuisi (*Big Picture*)

<2-4 crisp sentences explaining the core problem this chapter solves and how the pieces fit together.>

---

## 2. <Core Topic A>

<Clear explanation broken into digestible subsections and bullet points.>

![<Descriptive caption explaining what to notice in the figure>](../diagrams/<NN_descriptive_name>.png)

### Perbandingan <Concept X> vs <Concept Y>

| Aspek | <Concept X> | <Concept Y> |
| :--- | :--- | :--- |
| **Tujuan Utama** | ... | ... |
| **Kelebihan** | ... | ... |
| **Keterbatasan / Trade-off** | ... | ... |

---

## 3. <Core Topic B>

<Additional subsections, worked steps, formulas, or short code snippets.>

---

## 4. Common Pitfalls & Exam Traps

- **<Trap 1>:** <Common misconception> -> **Yang benar:** <Accurate rule and why>.
- **<Trap 2>:** <Confused pair A vs B> -> **Kunci pembeda:** <Crisp distinction>.

---

## 5. Checklist Pemahaman Cepat
- [ ] <Can you explain X without looking at notes?>
- [ ] <Can you distinguish Y from Z and state when to use each?>
```
