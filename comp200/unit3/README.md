# COMP 200 (Rev. 9) — Unit 3 study notes: Computer Languages and Programming

Built for Trevor to answer "what do I actually need to remember?" Every note follows the same layout:

1. **Stage 1** – plain-English mental model (no jargon)
2. **Stage 2** – academic translation + **Vocabulary Bridge** + commented Python
3. **What to remember** – must-know definitions, names, dates, lists
4. **Exam pitfalls**
5. **Connections** to other sections
6. **Study questions** with answer structure + model answer (**ungraded practice only**)
7. **One active-recall question**

## Reading order

| # | Note | Source |
|---|---|---|
| 1 | [Programming paradigms: imperative vs declarative](01_reading2_programming_paradigms.md) | Reading 2 (Zhang) |
| 2 | [Mutation & imperative programming](02_evans_ch9_mutation.md) | Evans Ch. 9 |
| 3 | [Objects & OOP](03_evans_ch10_objects.md) | Evans Ch. 10 |
| 4 | [Interpreters A: Python, tokenizer, parser](04_evans_ch11a_python_tokenizer_parser.md) | Evans Ch. 11 §11.0–11.2 |
| 5 | [Interpreters B: evaluator, lazy evaluation, compilers](05_evans_ch11b_evaluator_lazy_compilers.md) | Evans Ch. 11 §11.3–11.5 (+ supplement) |

Runnable helpers in `code/`: `charme_python3.py` (the book's interpreter ported to Python 3) and `lazycharme_python3.py`. Run with `python3 charme_python3.py`.

## Things to know / caveats (read this)

* **The Unit 3 study-guide HTML pages were not in the uploads** (only the Unit 1 pages and a Table of Contents that lists Unit 1 only). So I could not copy the official Section objectives, "Required Reading" lines, or Study Questions. I inferred the Unit 3 reading list from the course roadmap (Programming Paradigms; Objects/OOP; Interpreters & Compilers) and the materials supplied:
  * **Reading 2** (paradigms) → clearly Unit 3.
  * **Evans Ch. 9 (Mutation), Ch. 10 (Objects), Ch. 11 (Interpreters)** → my best match for the OOP/interpreter topics. *Confirm against your Unit 3 pages.* Ch. 9 may belong elsewhere; the notes are still useful for OOP.
  * **Evans Ch. 12 (Computability)** — not covered; ask if your Unit 3/4 assigns it.
  * **Reading 1** = Unit 1; **Reading 3** (Virtual Machines, Networks, Databases, Security, Graphics, E-Commerce, AI, Ethics) = Unit 4. Not in these notes.
* **Compilers:** neither Evans nor Reading 2 explains compilers. The compiler section in note 5 is clearly labelled general knowledge.
* **Study questions** in each note are *my own practice questions* because the official ones weren't available. They are ungraded study aids, never answers to graded assignments or exams.
* The book's code is Python 2 style (`raw_input`, `print x`, `has_key`); the `code/` files are Python 3.
* Check the book's **Errata** PDF (uploaded) — e.g. p. 199 needs `(define counter (make-adjustable-counter))` before `(ask counter 'adjust! 5)`.
