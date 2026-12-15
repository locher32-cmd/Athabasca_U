# Unit 3 · Reading 2 — Programming Paradigms: Imperative and Declarative Programming

**Source:** Zhang, *Introduction to Computer Science* (OER v1.1, 2025), Reading 2 (11 pages, incl. Appendix 1 & 2 sample code).
**Why it matters:** this is the Unit 3 "Programming Paradigms (Imperative vs. Declarative)" topic. Expect definition, compare/contrast, and "give an example" questions.

---

## Stage 1 — Plain-English mental model (no jargon)

Imagine you want a pizza made.

* **Way A — you give the cook a recipe, step by step:** "Roll the dough. Spread the sauce. Add cheese. Bake 12 minutes at 220°." You control every move, and the *order matters*. If you swap "bake" and "add cheese", you get a mess. You also keep changing the same pizza as you go (dough → dough with sauce → dough with sauce and cheese).
* **Way B — you just describe the pizza you want:** "One large pepperoni pizza." You do not say *how*. The kitchen decides the steps. You never touch the pizza while it is being made.

Way A is **how to do it**. Way B is **what I want**. That is the whole big idea of the reading.

Now the sub-ideas:

* Inside Way A there are three tidiness styles for writing your long recipe:
  1. **Keep the recipe readable** by using only a few simple building blocks: do-this-then-that, if-this-then-that, repeat-until (no jumping around randomly).
  2. **Split the recipe into named mini-recipes** ("make the dough", "make the sauce") that you can reuse.
  3. **Put related mini-recipes plus their ingredients into separate labelled boxes** (a "dough box", a "toppings box") that different cooks can work on independently, and swap out without disturbing the other boxes.
* Inside Way B there are two flavours:
  1. **Describe by transformation:** "take the list of orders, keep only the large ones, count them." Each step is a machine that takes something in and gives something *new* out; it never alters what you put in, and give it the same input twice and you get the same output.
  2. **Describe by facts and rules:** "Anna is Ben's parent. A parent of a parent is a grandparent." Then you just *ask*: "Who is Ben's grandparent?" and a search engine works it out from the facts.

Python is a "mix and match" kitchen: you can cook by recipe, by boxes of related stuff, or by transformation machines.

---

## Stage 2 — Academic & technical translation

### Vocabulary Bridge

| What we said in plain English | Formal term |
|---|---|
| "Way of cooking / way of writing programs" | **Programming paradigm** |
| "Recipe, step by step, changing the pizza as you go" | **Imperative programming**: statements that change a program's **state** |
| "Just describe the pizza" | **Declarative programming**: expresses the *logic* of a computation without describing its **control flow** |
| "The pizza as it is right now" | **State** (the current values held in memory) |
| "Changing the same pizza as you go" | **Mutable state / mutation**; leads to **side effects** |
| "Never touch what you put in" | **Immutability** |
| "Same input → same output, nothing else changes" | **Pure function** (no side effects) |
| "Only simple building blocks, no random jumping" | **Structured programming** (sequence, selection, iteration) |
| "Named mini-recipes" | **Procedural programming** (procedures / functions) |
| "Labelled boxes of recipes + ingredients" | **Modular programming** (modules, **encapsulation**) |
| "Transformation machines" | **Functional programming (FP)** — foundation: **lambda calculus** |
| "Facts and rules, then ask a question" | **Logic programming (LP)** — building block: **predicates**; uses an **inference engine** |
| "A machine that takes another machine as an ingredient" | **Higher-order function** |
| "A recipe that refers to itself" | **Recursion** (FP uses it instead of loops) |
| "Speaks more than one cooking style" | **Multi-paradigm language** (e.g. Python) |

### The paradigm family tree (Figure 2-1 in the reading)

```
Programming paradigms
├── Imperative  (HOW)
│     ├── Structured
│     ├── Procedural
│     ├── Modular
│     └── Object-oriented (OOP)  — the reading says OOP languages (C#, VB, C++, Java)
│                                  were designed primarily to support imperative/procedural programming
└── Declarative (WHAT)
      ├── Functional
      └── Logic
          (+ data-centric / dataflow languages, e.g. SQL)
```

### Imperative vs declarative (Table 2.1 — memorize this table)

| Feature | Imperative | Declarative |
|---|---|---|
| **Focus** | *How* to achieve a result | *What* the desired result is |
| **State** | Mutable data and state, directly changed by code | Generally immutable; often uses pure functions |
| **Control flow** | Explicit: loops and conditionals; **order of execution is crucial** | Often managed by the language or framework |
| **Side effects** | May have side effects; directly changes program state | Typically avoids side effects |
| **Performance / complexity** | Can become verbose and hard to understand for complex scenarios | May need more system overhead; may not suit complex control flow |
| **Abstraction** | Lower level, more detail | Higher level, more abstraction |
| **Style** | Procedural or object-oriented | Functional or logic-based |
| **Greatest strength** | Precision and control, highly optimized code, low-level programming, granular state management for complex algorithms | Hides complexity, easier reasoning, more predictable and testable, good for data-driven work and clear maintainable code |
| **Example languages** | Fortran, Java, Pascal, ALGOL, C, C#, C++, Assembler, BASIC, COBOL, Python, Ruby | SQL, Prolog, Haskell, Lisp (the reading also lists Python and C++ here — they are multi-paradigm) |
| **Typical applications** | System programming | Data processing, rule engines, domain-specific languages |

**Declarative examples the reading names:** HTML, SQL, CSS, XML (most widely used); database query languages (SQL, XQuery); regular expressions; logic programming (Prolog, Datalog, answer-set programming); functional programming; configuration management; algebraic modelling systems. **Data-centric languages** are typically declarative and often **dataflow-oriented**: they define the result wanted and the compiler decides the processing steps.

### Structured vs procedural vs modular (all three are *imperative* styles)

| | Structured | Procedural | Modular |
|---|---|---|---|
| **Focus** | Control structures (loops, conditionals) and well-defined blocks | Dividing the program into **procedures/functions**, each doing one task | Independent, reusable **modules** (collections of code and data) |
| **Benefit** | Readable, easier to maintain and debug; lower complexity | Reusability, less redundancy, better organisation | Reusability, maintainability, team collaboration; parts can be replaced or updated |
| **Typical example** | Loops + if-statements processing data in clear sequence | Functions for input, validation, calculation, output | Each feature is its own module |
| **Level of organisation** | Control flow and basic blocks | Adds functions | Adds modules above functions |
| **Scope** | — | Often **global** variables | **Encapsulation** inside modules; may limit variable scope |

**Relationships (examiners love these):**
* Modular programming is often seen as a specific implementation of structured programming (emphasis on independent modules). The reading also says modular is a subtype of *both* structured and procedural.
* Procedural programming is the *foundation* providing the building blocks (functions/procedures) for structured and modular.
* OOP can also be seen as a form of structured programming, with **classes and objects acting as modules**.

### Functional vs logic programming (both declarative)

| | Functional (FP) | Logic (LP) |
|---|---|---|
| Building block | **Functions** | **Predicates** (statements expressing relationships between values; define facts and rules) |
| Metaphor | Transforming data by composing functions | Describing relationships; deriving new facts by inference |
| Foundation | **Lambda calculus**: variables, lambda abstraction (λ arg . body), application | Formal logic |
| Control | **Recursion** and **higher-order functions** | **Inference engine** searches for solutions satisfying the predicates |
| State | Pure, immutable, no side effects | Can involve state changes via variables/rules; "less strict" about side effects than pure FP |
| Examples | Haskell, Lisp, (Python/JS in functional style) | Prolog, Datalog |

One-line summary the reading gives: *LP is about defining what is true and deriving conclusions; FP is about defining transformations and composing them, emphasizing immutability.*

**Lambda calculus pieces:** *variables* (inputs), *abstraction* (a function written with λ, then an argument, then a body), *application* (applying a function to an argument).

**Four FP features illustrated in Appendix 2:** pure functions, higher-order functions, immutability, recursion.

### Python is multi-paradigm
Supports procedural (functions), object-oriented (classes, objects, **inheritance**, **polymorphism**), and functional (functions as **first-class citizens**, higher-order functions, immutability concepts). Benefit: choose the style that fits the task, mix them, readable and scalable.

### Commented Python snippet — same task, three paradigms
Task: *sum of the squares of the even numbers in a list* (the reading's Appendix 2 problem; answer for [1..6] is 56).

```python
nums = [1, 2, 3, 4, 5, 6]

# --- IMPERATIVE (HOW): a variable is mutated step by step -------------
total = 0                      # state: starts at 0
for n in nums:                 # explicit loop = explicit control flow
    if n % 2 == 0:             # explicit decision
        total = total + n * n  # MUTATION: total changes each time (side effect on state)
print(total)                   # 56

# --- FUNCTIONAL style (WHAT, via transformations) ---------------------
from functools import reduce
evens   = filter(lambda n: n % 2 == 0, nums)    # higher-order function: takes a function
squares = map(lambda n: n * n, evens)           # builds new values; nums is never changed
total_f = reduce(lambda acc, n: acc + n, squares, 0)  # fold the values into one
print(total_f)                 # 56  (no variable was reassigned in the pipeline)

# --- PURE vs IMPURE ---------------------------------------------------
def pure_multiply(x, y):       # PURE: output depends only on inputs, changes nothing outside
    return x * y

counter = 0
def impure_increment():        # IMPURE: changes outside state (side effect)
    global counter
    counter += 1
    return counter
```

(The reading also shows the *same* problem in JavaScript and Haskell, e.g. Haskell: `sum (map (^2) (filter even nums))`, to show that functional style is a paradigm, not a language.)

### Procedural vs modular — the grading example (Appendix 1)
Both solve: collect student names + scores → compute grades (A ≥ 90, B ≥ 80, C ≥ 70, else F) → display.
* **Procedural version:** one linear flow with **global variables** (`students`, `scores`, `grades`) and minimal abstraction.
* **Modular version:** separate functions/modules `getStudentData()`, `calculateGrades(scores)`, `displayResults(...)`, tied together by `main()`. Data is passed through parameters and `return` values instead of shared globals.

---

## What to remember (must-know list)

1. **Paradigm** = a fundamental style/approach to organising and writing code.
2. **Imperative** = statements that **change program state**; says *how*; order crucial. **Declarative** = expresses logic *without* control flow; says *what*.
3. Imperative sub-styles: **structured, procedural, modular** (and OOP is built on imperative/procedural ideas).
4. Declarative sub-paradigms: **functional** and **logic**.
5. FP building block = **function**; foundation = **lambda calculus**; key features = **pure functions, higher-order functions, immutability, recursion**.
6. LP building block = **predicate**; works with **facts and rules** and **inference**; examples **Prolog, Datalog**.
7. Declarative languages: **HTML, SQL, CSS, XML**, regex, Prolog, Haskell, Lisp.
8. Imperative languages: Fortran, Pascal, ALGOL, C, C++, C#, Java, BASIC, COBOL, Assembler, Ruby (+ Python).
9. **Python = multi-paradigm** (procedural, OOP, functional, imperative).
10. Procedural → **global scope** common; modular → **encapsulation** limits scope.
11. Imperative strength: control/performance; declarative strength: abstraction, testability, readability.
12. Weakness: imperative gets **verbose/hard for complex scenarios**; declarative may have **overhead / not suit complex control flow**.
13. Pure function = same input → same output, **no side effects**.

## Exam pitfalls

* **Mixing up "what" and "how."** Imperative = **how**. Declarative = **what**. Write both words in every compare-contrast answer.
* **Forgetting that OOP sits mostly inside the imperative world** in this course's reading (C#, VB, C++, Java were designed primarily for imperative/procedural programming). Don't file OOP under declarative.
* **Calling SQL/HTML "programming paradigms."** They are *languages* that are *declarative*. The paradigm is "declarative".
* **Saying functional and logic are the same.** FP = functions & transformations; LP = predicates & inference.
* **Saying Python is only OOP.** It is multi-paradigm. Likewise the table lists Python (and C++) on both sides because they support both styles.
* **Treating structured/procedural/modular as separate from imperative.** They are all *under* the imperative umbrella.
* **"Side effect" vs "state."** State is the data held; a side effect is a change to state/outside world made by a function in addition to returning a value.
* Always give a concrete **example** (named language or small snippet); marks are often attached to examples.

## Connections to other sections

* **Unit 1 (Computational Thinking, abstraction, recursion):** recursion replaces loops in FP; abstraction = declarative is "higher level."
* **Evans Ch. 9 Mutation (next note):** defines imperative programming precisely (assignment is the primary operation) and shows *why* mutation makes reasoning harder (matches Table 2.1 "State" and "Side effects" rows).
* **Evans Ch. 10 Objects:** OOP packages state with procedures — an imperative-style technique.
* **Evans Ch. 3–5:** the purely functional Scheme subset is the functional paradigm in action (procedures composed, no `set!`).
* **Evans Ch. 11 / Interpreters & compilers:** the declarative idea "language/compiler decides the steps" connects to how languages get implemented.
* **Unit 4 Databases:** SQL is the classic declarative language.

## Study questions (UNGRADED practice only)

> The official Unit 3 study-guide page was **not in the uploads**, so these are *my own practice questions* built from the reading and the Unit 3 topic list. Swap in the official ones when you have the page. These are for learning only, not graded assignment answers.

### Answer structure to use for "explain / compare" questions
1. **Definition** — one precise sentence for each concept.
2. **Components / key features** — bullets with a concrete example for each.
3. **Comparison** (if asked) — 3–5 dimensions (focus, state, control flow, side effects, strengths).
4. **Conclusion** — when you would choose each, or how they relate.

### Q1. Compare imperative and declarative programming.
**Model answer.**
*Definition.* Imperative programming is a paradigm that uses statements that change a program's state, specifying explicit steps (the *how*). Declarative programming expresses the logic of a computation without describing its control flow, stating *what* result is wanted.
*Components with examples.*
- Focus: imperative = how (e.g. a Python `for` loop that adds up numbers); declarative = what (e.g. SQL `SELECT ... WHERE`).
- State: imperative uses mutable state directly changed by code; declarative generally immutable, using pure functions.
- Control flow: imperative uses explicit loops/conditionals and order matters; declarative leaves it to the language/framework.
- Side effects: imperative may have them; declarative typically avoids them.
- Abstraction: imperative lower level; declarative higher level.
- Strengths: imperative = precision, control, optimization (system programming); declarative = readability, predictability, testability (data processing, rule engines).
- Examples: C, Java, Pascal vs SQL, Prolog, Haskell, HTML/CSS.
*Conclusion.* Neither is "better"; choose imperative when fine control and performance matter and declarative when clarity and abstraction matter. Python supports both, so a programmer can mix them.

### Q2. Distinguish structured, procedural, and modular programming and explain how they relate.
**Model answer.** *Definitions:* structured = control structures (loops, conditionals) in well-defined blocks; procedural = program divided into procedures/functions each doing a task; modular = program divided into independent reusable modules (code + data). *Examples:* loops and ifs processing data; functions for input/validation/calculation/output; each feature in its own replaceable module (grading program: `getStudentData`, `calculateGrades`, `displayResults`). *Differences:* level of organisation (blocks → functions → modules), reusability, scope (global in procedural vs encapsulated in modular). *Relationship/conclusion:* all are imperative; procedural supplies building blocks; modular is a specific implementation of structured programming; OOP can be viewed as structured with classes/objects as modules.

### Q3. Explain functional versus logic programming, with the key features of FP.
**Model answer.** *Definition:* both are declarative; FP computes by composing functions, LP by deriving conclusions from predicates (facts and rules). *Components:* FP — lambda calculus, pure functions, higher-order functions, immutability, recursion (e.g. `map/filter/reduce`); LP — predicates, rules, inference engine, search (e.g. Prolog). *Conclusion:* FP = transformations, LP = relationships/knowledge.

### Q4. Why is Python called a multi-paradigm language?
**Model answer.** *Definition:* a multi-paradigm language supports more than one paradigm. *Components:* procedural (functions), OOP (classes, objects, inheritance, polymorphism), functional (first-class and higher-order functions, immutability concepts), imperative (assignment, loops). *Conclusion:* lets a developer choose the style best matching the task.

---

## Active-recall question

Without looking: take the task *"find the average of the positive numbers in a list."* In 3–4 sentences, describe how an **imperative** programmer and a **declarative (functional)** programmer would each approach it. Name at least two of the Table 2.1 features (e.g. state, control flow) that differ between the two approaches.
