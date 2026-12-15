# Output Format Reference — `what-is-crucial`

Choose Mode A for targeted `.md` section reviews in chat, or Mode B when saving a standalone glossary file.

---

## Mode A: Section-by-Section Key Terms (Default)

```markdown
# Istilah Krusial — <Module Title>

## <Section 1 Heading from Source .md>
- **`<Term 1>`**: <Crisp 1–2 sentence definition grounded in the module.>
  - *Mengapa krusial / jebakan:* <Why this matters or what people commonly get wrong.>
  - *Sering tertukar dengan:* `<Contrasting Term>` — <1-line key differentiator>.
- **`<Term 2>`**: ...

## <Section 2 Heading from Source .md>
...

---

### Ringkasan Pasangan Terjebak (*Quick Contrast Table*)
| Pasangan Istilah | Perbedaan Inti |
| :--- | :--- |
| `<Term A>` vs `<Term B>` | <One-line rule to tell them apart> |
```

---

## Mode B: Standalone Glossary File (`Glosarium_<Topic>.md`)

```markdown
# Glosarium Istilah Lengkap — <Course / Topic>

> Merangkum istilah kunci dari <list of source modules>.

---

## A – C
- **<Term A>** *(Bab 1)*: <Concise definition, key mechanism, and boundary/contrasting note if relevant.>
- **<Term B>** *(Bab 3)*: ...

## D – F
...
```
