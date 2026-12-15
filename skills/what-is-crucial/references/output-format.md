# Output Format Reference — `what-is-crucial`

Choose Mode A for targeted `.md` section reviews in chat, or Mode B when saving a standalone glossary file. Localize headings and labels to match the user's prompt or source `.md` language while keeping canonical technical terms in English.

---

## Mode A: Section-by-Section Key Terms (Default)

```markdown
# Crucial Terms — <Module Title>

## <Section 1 Heading from Source .md>
- **`<Term 1>`**: <Crisp 1–2 sentence definition grounded in the module.>
  - *Why it's crucial / exam trap:* <Why this matters or what people commonly get wrong.>
  - *Often confused with:* `<Contrasting Term>` — <1-line key differentiator>.
- **`<Term 2>`**: ...

## <Section 2 Heading from Source .md>
...

---

### Quick Contrast Table (Easily Confused Pairs)
| Term Pair | Core Difference |
| :--- | :--- |
| `<Term A>` vs `<Term B>` | <One-line rule to tell them apart> |
```

---

## Mode B: Standalone Glossary File (`Glossary_<Topic>.md`)

```markdown
# Glossary of Key Terms — <Course / Topic>

> Summarizes key terms from <list of source modules>.

---

## A – C
- **<Term A>** *(Chapter 1)*: <Concise definition, key mechanism, and boundary/contrasting note if relevant.>
- **<Term B>** *(Chapter 3)*: ...

## D – F
...
```
