# Section 2 (part c) - Evans Chapter 3: Programming

**Source:** Evans, *Introduction to Computing*, Chapter 3 (pp. 35-52). Study Guide Section 2 (and Section 3, which asks "How do you use Scheme to define computing procedures?" and "How do you draw a parse tree for the Scheme expression?").

**Guide objectives this chapter serves:** explain procedures and mechanical procedures for computing; (Section 3) explain higher-order procedures. **Study Question 3** of Section 2 (compilers vs interpreters) is answered from Section 3.2 of this chapter.

---

## 1. Stage 1 - Plain-English mental model

**Why not just write instructions in English?** Because English is a terrible instruction-set for a machine with no common sense:
- **Huge** (you know ~40,000 of 615,000 words), **ambiguous** ("biweekly" can mean twice a week *or* every two weeks), **irregular** (goose -> geese, deer -> deer), **wordy** (it takes a paragraph to say "pick the bigger of two numbers"), and its nicknames ("it", "they") are **vague**.

So we invent a small, strict language. It needs to be *simple, unambiguous, regular, economical*, with *strong nicknaming*. You can't have everything: every feature you add makes the language stronger but less simple.

**Machine language vs. human language.** The chip itself only understands strings of 0s and 1s, e.g., `1110101111111110` ("jump back two places" - which traps the processor in an endless loop). Writing that by hand is miserable. So we write in a friendlier language and let a *translator program* convert.

**Two kinds of translator (a very common exam theme):**
- **Compiler = translate the whole book first, then hand over the finished translation.** Takes time up front, but afterwards the translated program runs fast. And the translator can proofread the whole book and catch errors *before* anyone uses it (great for plane software).
- **Interpreter = a live interpreter at a meeting, translating sentence by sentence as they are spoken.** No waiting; you can change one line and try again immediately and watch the program as it runs. But everything is slower because translation happens during the run.

**Scheme in one breath.** Scheme is a tiny language, built on **three ideas**: *things have values* (expressions), *you can name things* (definitions), and *you can build your own recipes* (procedures). Everything is written with brackets, operation first: `(+ 1 2)` means "add 1 and 2". To work out a big bracket expression, work out the **inside brackets first**, like working outwards from the middle of nested dolls.

**Building your own recipe.** `(lambda (x) (* x x))` is a recipe machine: "take x; give back x times x." Nothing happens until you feed it something. And since a recipe is just a thing, you can give a recipe *to* another recipe, or have a recipe *produce* another recipe (e.g., a recipe that makes "add-3 machines").

**Decisions.** `(if test A B)` means: check the test; do **only** the A or the B, never both. That "only one" is crucial: it means the *skipped* branch can even contain an error and nobody ever finds out.

---

## 2. Stage 2 - Academic & technical translation

### 2.1 Problems with natural languages (Evans 3.1) - memorise the five

| # | Problem | Evidence in the chapter |
|---|---|---|
| 1 | **Complexity** | OED has **615,000** words; a native speaker knows about **40,000** |
| 2 | **Ambiguity** | "**biweekly**" (two dictionaries disagree); British Admiralty warhead "TOP" label instruction |
| 3 | **Irregularity** | Plural -s rule fails: goose/geese, deer/deer |
| 4 | **Uneconomic** | "To find the max of two numbers, compare them..." vs Scheme `(define (bigger a b) (if (> a b) a b))` |
| 5 | **Limited means of abstraction** | Small fixed set of pronouns with unclear binding |

### 2.2 Programming languages, machine code, compilers and interpreters (Evans 3.2)

- **Programming language** = a language designed to be read and written by **humans** to create **programs** that can be **executed by computers**. Desired properties: **simple, unambiguous, regular, economical, powerful means of abstraction**. They conflict: *every feature added to increase expressiveness reduces simplicity and regularity*.
- Evans uses **Scheme** for Parts I-II (designed for **simplicity**) and **Python** for later parts (more expressive, more complex).
- Languages differ in **level of abstraction**: some give detailed control over machine resources (e.g., memory locations); others hide machine details.
- **Machine code**: the lowest level; a program is a sequence of **bits** encoding machine instructions (move data, simple arithmetic, jumping). Hard for humans, fast for processors. Example: **1110101111111110** = Intel x86 instruction "jump backwards two locations" -> infinite loop. A modern processor executes **billions of instructions per second**. (A "2 GHz processor" = 2 billion cycles/second, not exactly instructions/second.)
- **Until the early 1950s, all programming was done at the level of simple instructions.**
- **Compiler** = a computer program that **generates other programs**: it translates an input program in a **high-level language** into a **machine-level language** that can be executed directly. **Admiral Grace Hopper** developed the first compilers in the **1950s**.
- **Interpreter** = translates between higher and lower level languages, but **translates a small piece at a time while the program is running**.

**Compiler vs interpreter (Study Question 3):**

| Feature | Compiler | Interpreter |
|---|---|---|
| **Concept** | Translates the **entire program at once** into a machine-language program | Translates and executes **a small piece at a time** |
| **Process** | Run a separate tool to compile first; then run the machine-language output directly | Enter the program and run immediately; no separate compile step |
| **Speed of execution** | **Faster** (translation already done) | **Slower** (translation happens during run) |
| **Error detection** | Can **analyse the whole program** and catch certain mistakes **before** it runs | Errors found only when the faulty part runs |
| **Convenience / purpose** | Critical/performance software, e.g., **flight control** | **Interactive exploration**: easy to make small changes, try again, observe program state |
| **Evans' choice** | - | Uses an **interpreter** because he values interactive exploration over performance and early error detection |

### 2.3 Scheme (Evans 3.3)

- Developed at **MIT in the 1970s** by **Guy Steele and Gerald Sussman**, based on **LISP** (**John McCarthy, 1950s**).
- Simple and elegant; not widely used in industry, but excellent for learning. By the end of the book you can implement your own Scheme interpreter. (C++ and Java need thousands of pages to describe.)
- Programming system: *Scheme program -> interpreter (DrRacket) -> processor.* Evans uses the **Pretty Big** language in DrRacket.

### 2.4 Expressions (Evans 3.4)

- A Scheme **program** = a sequence of **expressions** and **definitions**.
- **Expression** = a syntactic element that **has a value**. **Evaluation** = determining that value. An interpreter is "a machine for evaluating Scheme expressions."
- **Primitives:** **numbers** (150, 0, -12, 3.14159, 3/4 - evaluate to themselves), **Booleans** (`true`/`false`; displayed `#t`/`#f`), **primitive procedures** (`+ * - / zero? = < > <= >=`; `+` with no inputs = 0, `*` with no inputs = 1).
- **Function** (mathematical) = a mapping from inputs to outputs with **exactly one output per valid input**.
- **Application expression:** `(Expression MoreExpressions)` - a parenthesised list. **The first expression's value must be a procedure; the rest are the operands (= arguments)**.

Grammar (BNF - from Chapter 2!):
```
Expression            ::=> ApplicationExpression
ApplicationExpression ::=> ( Expression MoreExpressions )
MoreExpressions       ::=> e | Expression MoreExpressions
```

**Worked evaluation of `(+ (* 10 10) (+ 25 25))`:**
1. Evaluate each subexpression: `+` -> the primitive addition procedure; `(* 10 10)` -> 100; `(+ 25 25)` -> 50.
2. Apply `+` to 100 and 50 -> **150**.

**How to draw a parse tree for a Scheme expression (Study Question in Section 3):** (a) the root is **Expression**; (b) rewrite as **ApplicationExpression**; (c) expand to `( Expression MoreExpressions )`; (d) the first Expression becomes the operator (a PrimitiveExpression such as `+`); (e) each following operand is another `Expression` linked through `MoreExpressions`; each may expand to a primitive or to another ApplicationExpression (a nested sub-tree); (f) the last `MoreExpressions` becomes `e`. **Leaves are terminals: parentheses, names, numbers.** (Evans often draws nested applications as triangles to save space.)

*Practice (not graded, different from Evans' Exercise 3.1):* Parse and evaluate `(- (* 3 4) (+ 1 1))`: operator `-`; operand 1 is the application `(* 3 4)` = 12; operand 2 is the application `(+ 1 1)` = 2; result **10**. The expression tree has `-` at the top, and two subtrees.

### 2.5 Definitions (Evans 3.5)

- `Definition ::=> (define Name Expression)` - introduces a **name** and **associates** it with the **value** of the expression. **A definition is NOT an expression** (it has no value).
- **Name** = sequence of letters, digits, special characters (such as `-`, `>`, `?`, `!`) that starts with a letter or special character. Choose names that are readable and not confusing.
- `NameExpression ::=> Name`, whose value is the value associated with the name.
- **Define is Scheme's means of abstraction** (giving a name to something so we can hide details).

```scheme
(define speed-of-light 299792458)
(define seconds-per-hour (* 60 60))
(/ (* speed-of-light seconds-per-hour) 1000)  ; => 1079252848 4/5  (km per hour)
```
(Scheme calculates **exactly**, so you get a fraction; `exact->inexact` converts to decimal.)

### 2.6 Procedures (Evans 3.6)

Procedures are *like* mathematical functions but differ in two ways:
1. **State:** a procedure may access/modify **state**, so the same inputs can give different outputs (functions can't). Ignored until Chapter 9.
2. **Resources:** a procedure needs **space (memory) and time**; an ideal function is instantaneous and free. Predicting time and finding the fastest procedure are **core problems of CS** (Chapter 7).

**Making procedures:** `ProcedureExpression ::=> (lambda (Parameters) Expression)`.
- `lambda` is the special form meaning "make a procedure". **Parameters** = the input names; the **body** is the expression; **the body is not evaluated until the procedure is applied.**
- Examples: `(lambda (x) (* x x))` squares; `(lambda (a b) (+ a b))` adds; `(lambda () 0)` returns 0; `(lambda (a) (lambda (b) (+ a b)))` returns a **procedure** that adds `a` - a **higher-order procedure**.
- **Higher-order procedure** = a procedure that **takes procedures as inputs or produces a procedure as output**.

**Substitution model of evaluation (apply a constructed procedure):**
1. Evaluate the operands to get the input values.
2. **Bind** each parameter name to the corresponding operand value (exactly one operand per parameter).
3. Evaluate the **body**, with parameter names evaluating to their bound values.

**Trace Example 3.1:** `((lambda (x) (* x x)) 2)` -> bind x=2 -> body `(* 2 2)` -> **4**.

**Example 3.2 (make-adder):**
```scheme
(define make-adder (lambda (a) (lambda (b) (+ a b))))
(define add-three (make-adder 3))   ; a procedure that adds 3
(add-three 4)                       ; => 7
```

**Abbreviation:** `(define (Name Parameters) Expression)` means exactly `(define Name (lambda (Parameters) Expression))`. So `(define (square x) (* x x))` = `(define square (lambda (x) (* x x)))`.

### 2.7 Decisions (Evans 3.7)

```
IfExpression ::=> (if ExpressionPredicate ExpressionConsequent ExpressionAlternate)
```
- Evaluate the **predicate** first. If it is **anything other than false** (true, a number, even a procedure), the value is the **consequent**; the alternate is **never evaluated**. If **false**, the value is the **alternate**; the consequent is never evaluated.
- `if` is a **special form**: it looks like an application but has its **own evaluation rule** because *not all subexpressions are evaluated*. Evidence: `(if (> 3 4) (* + +) 7)` evaluates to **7** even though `(* + +)` would be an error.
- **Example 3.3 (bigger):** `(define (bigger a b) (if (> a b) a b))` - returns the larger of the two numbers.

**Pseudocode view (what the Section 3/4 study questions call "pseudocode"):**
```
procedure bigger(a, b):
    if a > b then return a
    else return b
```

### 2.8 The evaluation rules - **memorise these five** (Evans 3.8)

| Rule | Applies to | What to do |
|---|---|---|
| **1. Primitives** | numbers, true/false, primitive procedures | Evaluates to its pre-defined value |
| **2. Names** | a name | Evaluates to the value associated with that name |
| **3. Application** | `( e0 e1 ... )` | (a) **Evaluate all the subexpressions**; (b) **apply** the value of the first to the values of the rest |
| **4. Lambda** | `(lambda (params) body)` | Evaluates to a **procedure** with those parameters and body |
| **5. If** | `(if p c a)` | Evaluate the predicate; if **false** -> value of alternate; otherwise value of consequent |

**Application rules (how `apply` works):** **(1) Primitives:** "just do it." **(2) Constructed procedures:** evaluate the **body** with each parameter name **bound** to the corresponding input value.

**Why this isn't circular:** evaluation rules use application rules, which use evaluation rules - but like the grammar examples there is a **base case**: primitive and name expressions evaluate directly, and primitive applications need no further evaluation. (Footnote: this doesn't guarantee that evaluation *finishes* - Ch 4 shows examples that never end.)

**Program grammar:** `Program ::=> e | ProgramElement Program`; `ProgramElement ::=> Expression | Definition`.

### 2.9 Summary (Evans 3.9)

The constructs covered (primitives, application, definition, lambda, if) are enough to express **every possible computation** (proved in Chapter 12). That is *universality* in action.

### Vocabulary Bridge

| Plain-English phrase | Formal term |
|---|---|
| "Strict mini-language for machines" | **Programming language** |
| "Strings of 0s and 1s the chip understands" | **Machine code / machine language** |
| "Translate the whole book first" | **Compiler** |
| "Live translator, sentence by sentence" | **Interpreter** |
| "A thing that has a value" | **Expression** |
| "Working out the value" | **Evaluation** |
| "Smallest ready-made pieces" | **Primitives** (numbers, booleans, primitive procedures) |
| "Operation first in brackets" | **Application expression** (operator + operands/arguments) |
| "Giving something a name" | **Definition / binding** (Scheme's means of abstraction) |
| "A recipe machine" | **Procedure** (made by `lambda`) |
| "Slots for inputs" | **Parameters** |
| "The recipe's steps" | **Body** |
| "A recipe that takes or makes recipes" | **Higher-order procedure** |
| "Plug the real inputs into the slots" | **Binding / substitution** |
| "Do only one of two branches" | **`if` special form** (predicate, consequent, alternate) |

### Commented Python snippet - the same ideas in Python (our course's later language)

```python
# Scheme: (define (bigger a b) (if (> a b) a b))
def bigger(a, b):            # 'def' = define a named procedure; a, b = parameters
    if a > b:                # predicate: evaluated first
        return a             # consequent  (only runs if the predicate is true)
    else:
        return b             # alternate   (only runs otherwise)

# Scheme: (define square (lambda (x) (* x x)))
square = lambda x: x * x     # lambda = "make a procedure"; body evaluated only when applied

# Scheme: (define (make-adder a) (lambda (b) (+ a b)))  -- a HIGHER-ORDER procedure
def make_adder(a):           # takes a number, RETURNS a procedure
    return lambda b: a + b

add_three = make_adder(3)    # add_three is a procedure that adds 3
print(bigger(3, 4))          # 4
print(square(2))             # 4
print(add_three(4))          # 7
```

---

## 3. What to remember

- **Five problems with natural language:** complexity, ambiguity, irregularity, uneconomical, limited means of abstraction.
- **Programming language** properties: simple, unambiguous, regular, economical, powerful abstraction (trade-offs).
- **Machine code** = bits; **until early 1950s** all programming was at this level; **Grace Hopper** - first compilers (1950s).
- **Compiler vs interpreter** table (concept, process, purpose, speed, error detection). Evans uses an **interpreter** (DrRacket).
- **Scheme:** MIT, **1970s**, **Steele & Sussman**, based on **LISP** (**McCarthy**, 1950s).
- **Expression** has a value; **definition** doesn't. **Application expression** = `(operator operand ...)`.
- **Five evaluation rules** (primitives, names, application, lambda, if) + **two application rules** (primitive: just do it; constructed: bind params then evaluate body).
- **`if` is a special form** because it doesn't evaluate all subexpressions; any non-false value counts as true.
- **`lambda` makes a procedure**; **`define`** names it; `(define (f x) ...)` is shorthand.
- **Higher-order procedure** = takes or returns procedures.
- **Procedures vs math functions:** **state** and **resources (space and time)**.
- **Scheme + these constructs is enough for every computation.**

## 4. Exam pitfalls

- **Compiler vs interpreter: reversing which is faster**, or forgetting to say *what is translated and when*. Always give **concept (whole vs piece-by-piece), process, purpose, trade-off**.
- **Evaluating operands/operators in the wrong order:** inside-out; **first** subexpression is the **procedure**.
- **Treating `if` like a normal application** and claiming both branches are evaluated.
- **Calling `define` an expression.** It has no value.
- **Forgetting that `lambda` doesn't run the body**; the body runs only when the procedure is applied.
- **Mixing up parameters (names in the procedure definition) and arguments/operands (values supplied when applied).**
- **Scheme syntax slips:** missing parentheses, writing `3 + 4` instead of `(+ 3 4)`, or `(f(x))`.
- **Saying Scheme is "weak."** It is simple but can express *every* computation.

## 5. Connections

- **Chapter 1** defined *procedure*; here you get a notation for writing one. **Chapter 2** supplied the BNF notation used to define Scheme's grammar.
- **Chapter 4 / Section 3:** recursion and higher-order procedures build directly on `define`, `lambda`, `if` (the "base case" structure from Ch 2/3 reappears).
- **Section 4:** *procedure abstraction* and *control abstraction* (Zhang 2.2) are what `define` and procedures give you; `fcompose` is a higher-order function like MapReduce's ingredients.
- **Unit 3:** interpreters vs compilers return in full; Python replaces Scheme.

## 6. Study questions - ungraded practice

### Section 2, Study Q3. "What are the differences between compilers and interpreters in terms of the concepts, process, and purpose of the computer program?"

**Answer structure (comparison questions):** (1) one-sentence definition of each; (2) a **compare-and-contrast** along the dimensions the question names (concept, process, purpose) + any extras (speed, errors); (3) a short example; (4) conclusion on when to choose which.

**Model answer.**
A compiler is a program that translates an entire program written in a high-level language into a machine-language program that the processor can run directly, whereas an interpreter translates a program a small piece at a time *while it is running*.

*Concept.* A compiler is a program that generates other programs; Admiral Grace Hopper developed the first compilers in the 1950s. An interpreter is a tool that sits between the program and the processor, evaluating the program piece by piece.

*Process.* With a compiler, the programmer must first run the compilation tool on the whole program, producing an executable that is then run separately. With an interpreter, the program is entered and run right away, with no separate step, so it is easy to make a small change and try again, and to observe the state of the program as it runs.

*Purpose.* Because the compiler translates everything beforehand, the compiled program executes faster, and the compiler can analyse the whole program for consistency and detect certain programming mistakes before it is run; this matters for critical programs such as flight-control software. The interpreter favours interactive exploration and fast development, at the cost of slower execution and later error detection. For example, Evans uses a Scheme interpreter (DrRacket) because the book values exploration more than performance.

In conclusion, compilers suit performance-critical and safety-critical software; interpreters suit learning, experimentation and rapid change.

### Section 3, Study Q1. "How do you use Scheme to define computing procedures?"

**Answer structure:** (1) say what a procedure is; (2) the forms: `lambda`, `define` (+ shorthand); (3) how it is evaluated (substitution); (4) decision with `if`; (5) a worked example; (6) conclusion.

**Model answer.**
A procedure is a description of a process: a mapping from inputs to an output. In Scheme, `lambda` makes a procedure: `(lambda (Parameters) Expression)` evaluates to a procedure whose inputs are the parameters and whose body is the expression, which is not evaluated until the procedure is applied. Since a procedure is a value, `define` gives it a name: `(define square (lambda (x) (* x x)))`, or in the condensed form `(define (square x) (* x x))`.

To apply it, e.g. `(square 3)`, the interpreter evaluates the operands (3), binds the parameter x to 3, and evaluates the body `(* 3 3)`, giving 9. For decisions we use `if`: `(define (bigger a b) (if (> a b) a b))` evaluates the predicate first and then only one of the two branches. Procedures may also be higher-order: `(define make-adder (lambda (a) (lambda (b) (+ a b))))` returns a procedure.

In conclusion, Scheme defines procedures with `lambda`, names them with `define`, makes choices with `if`, and evaluates them by the substitution model.

### Section 3, Study Q2. "How do you draw a parse tree for the Scheme expression?"

See Part 2.4: start at *Expression*, use the application grammar rules, expand nested applications as sub-trees, finish each `MoreExpressions` with `e`. **Model structure for an answer:** state the grammar rules used -> show the tree level by level -> show evaluation by working from the innermost subexpressions outwards.

## 7. Active-recall question

> **Trace it yourself:** Given `(define (f x) (if (> x 10) (* x 2) (+ x 100)))`, (a) write the equivalent `lambda` form; (b) evaluate `(f 4)` and `(f 20)` showing each evaluation rule you use (name, application, if); (c) explain in one sentence why `(f 20)` never evaluates `(+ x 100)`; (d) in two sentences, say why a compiler would be preferred over an interpreter for the flight-control software of an aircraft.
