# Unit 3 · Evans Chapter 11 (part A) — Interpreters: the idea, Python, tokenizer & parser

**Source:** David Evans, *Introduction to Computing*, Ch. 11 §11.0–11.2 (pp. 211–223).
**Part B (next file)** covers the evaluator, LazyCharme, and the compiler-vs-interpreter comparison.
**Runnable code:** `code/charme_python3.py` is a Python 3 port of the book's (Python 2 style) interpreter; run it and experiment.

---

## Stage 1 — Plain-English mental model (no jargon)

A **language** is just agreed rules for what written marks *mean*. A computer can't "just understand" a written program; something has to read the text and *do what it says*. That "something" is a **translator-who-acts-immediately**: it reads one instruction, does it, reads the next. It is itself just another program — a program whose *input* is another program written as text.

Two jobs, in order:

1. **Reading job.** Take a long string of letters and symbols and **figure out its structure**, the way you read a sentence: first chop it into words ("(", "define", "square"...), then work out which words group together ("this bracket opens a phrase; that one closes it").
2. **Doing job.** Walk through the grouped structure and **carry out** what it means.

This note is about the **reading job**:

* **Chopping into words** → the *tokenizer*. Scan letter by letter, keeping a "word being built" in your hand. A space finishes the word. A bracket is its own word and also finishes whatever word you were holding.
* **Grouping the words by brackets** → the *parser*. Imagine nested boxes. Every "(" means "open a new box"; every ")" means "close this box and hand it up to the box outside." The result is boxes inside boxes, a structure the doing-job can walk through.

The big mind-bender of the chapter: **programs are just data** for another program. The interpreter decides what a program "means." If you change the interpreter, you change the meaning of the same text, and you can invent a new language that's perfectly suited to your problem.

---

## Stage 2 — Academic & technical translation

### Vocabulary Bridge

| Plain English | Formal term |
|---|---|
| "The translator-who-acts-immediately" | **Interpreter** (a program that takes a program in some language as input and produces *its output*) |
| "The language the interpreter understands" | **Target language** |
| "Reading job" | **Parsing** (done by a **parser**) |
| "Chopping into words" | **Tokenizing** (done by a **tokenizer**) |
| "A word" | **Token** (an indivisible syntactic unit) |
| "Nested boxes" | **Parse tree** (here, a nested list) |
| "Doing job" | **Evaluation** (done by an **evaluator**) |
| "Which operator binds tighter" | **Precedence** |
| "Parser that handles each ( by calling itself" | **Recursive descent parser** |
| "A statement that does something, no value" | **Statement** (vs. an **expression**, which has a value) |
| "Lookup table of name → value" | **Dictionary** (Python); used for a **frame** |

### 11.0 The chapter's framing
* "Languages are powerful tools for thinking." Solve a problem by **designing a language** in which the solution is easy to express and **implementing an interpreter** for it.
* **Interpreter:** input = a specification of a program in some language; output = the output of that program. It further **blurs the line between data and programs**.
* To build an interpreter for a **target language** you need **(1) a parser** (string → structural parse/parse tree) and **(2) an evaluator** (parse tree → result, implementing the language's evaluation rules).
* The target language is **Charme** (a simple subset of Scheme with Python-style name play: "Charmer" shortened; Scheme was "Schemer" shortened because of six-letter file names). Charme is **universal**: it can express all computations. It's implemented **in Python**.
* Dijkstra quote: tools we use influence our thinking.

### 11.1 Python (the implementation language)
* Designed by **Guido van Rossum in 1991** (name from *Monty Python's Flying Circus*). Reasons for using it: pedagogical (learn a second language to separate fundamentals from artifacts of a language), richer features (**built-in support for objects and imperative control structures**), widely used for web applications.
* **Python and Scheme are both universal** — whatever one expresses, the other can. *Evidence:* we can write an interpreter for a Scheme-like language in Python, so every Charme program has an equivalent Python program (the interpreter + the program as input).

#### Python programs (11.1.1)
* Scheme = expressions & definitions; Python = mostly **statements** (no value) → more **imperative** style. (You *can* program functionally in Python or imperatively in Scheme, but it isn't recommended.)
* **Whitespace matters:** one statement per line; **indentation** groups statements into blocks (not parentheses). The interpreter errors if indentation doesn't match the logical structure.
* `def Name(Parameters): Block` defines a procedure.
* **Assignment** `x = e` ≈ `(set! x e)` in Scheme, except in Python the name **need not exist beforehand** (creates a new place).
* **Precedence:** `3 + 4 * 5` is `23` because the grammar lets an AddExpression contain a MultExpression but not vice versa → `*` binds tighter. `(3 + 4) * 5` is `35` (parentheses via PrimaryExpression ::= `( Expression )`). Comparisons are *lower* precedence than addition (a CompExpr contains AddExpressions).

```python
print(3 + 4 * 5)        # 23   (multiplication grouped first)
print((3 + 4) * 5)      # 35   (parentheses force grouping)
print(3 > 2 + 2)        # False: 2 + 2 happens first, then 3 > 4
```

#### Data types (11.1.2)
| Type | Notes | Mutable? | Speed fact |
|---|---|---|---|
| **List** `[1, 2]` | any element types; subscript `a[0]`; slices `a[1:]`, `a[:1]`, `a[:]`; slice assignment can add/replace elements; `IndexError` if out of range | **Mutable** | Subscript is **constant time** (elements stored as a block; address = start + k × size) |
| **String** (`str`) | single/double/triple quotes; `+` concatenates | **Immutable** — methods like `capitalize()` return **new** strings | — |
| **Dictionary** `{}` | lookup table key → value; keys must be **immutable** types (strings, numbers); `d['k'] = v` adds/replaces; `d['k']` looks up | Mutable | Lookup/update ≈ **constant time** (key → number → index into a list-like structure) |

Analogies: `p[0]` ≈ `(car p)`; `p[1:]` ≈ `(cdr p)`; `append` ≈ `mlist-append!` (but works on an empty list too).

```python
a = [1, 2, 3]
a[1:4] = [4, 5, 6]          # slice assignment: replaces and can GROW the list
print(a)                    # [1, 4, 5, 6]
birthyear = {}              # empty dictionary
birthyear['Ada'] = 1815     # add a key->value pair
print('Ada' in birthyear, birthyear['Ada'])   # True 1815   (book: has_key; Python 3: `in`)
s = 'hello'
t = s + '!'                 # strings are immutable -> a NEW string is made
```

#### Applications and invocations (11.1.3)
* Nearly every Python value (lists, strings) is an **object**; you manipulate it by **invoking methods**: `tokens.append(current)`, `c.isspace()`. The `object.name` form is an **AttributeReference** (same syntax reaches an object's internal state). `len(x)` is a plain built-in **procedure** (not a method).

#### Control statements (11.1.4)
* **`if / elif / else`:** evaluate predicates in order, run the first true block only. (No need for an alternate; statements need no value.)
* **`for Target in Expression: Block`:** evaluate the collection; for each value assign it to the target and run the block.
* **`return Expression`:** ends the procedure and gives back the value (needed because statements have no value).

### 11.1 (cont.) The tokenizer
A **token** is an indivisible syntactic unit. `(define square (lambda (x) (* x x)))` contains **15 tokens**: `( define square ( lambda ( x ) ( * x x ) ) )`. Tokens are separated by whitespace; **parentheses are tokens by themselves**.

```python
def tokenize(s):
    current = ''                   # the token being built (starts empty)
    tokens = []                    # the result list
    for c in s:                    # visit each character in turn
        if c.isspace():            # whitespace: the current token (if any) is finished
            if len(current) > 0:
                tokens.append(current)
                current = ''
        elif c in '()':            # a parenthesis: finish current token, then add the paren itself
            if len(current) > 0:
                tokens.append(current)
                current = ''
            tokens.append(c)
        else:                      # any other character extends the current token
            current = current + c
    if len(current) > 0:           # IMPORTANT: flush the last token at the end of input
        tokens.append(current)
    return tokens

print(tokenize('(+ 12 3)'))        # ['(', '+', '12', '3', ')']
```

**Trace** `tokenize('(+ 12 3)')`:

| char | current | tokens after |
|---|---|---|
| `(` | '' | `['(']` |
| `+` | '+' | `['(']` |
| ` ` | '' | `['(', '+']` |
| `1` | '1' | same |
| `2` | '12' | same |
| ` ` | '' | `['(', '+', '12']` |
| `3` | '3' | same |
| `)` | '' (flushed) | `['(', '+', '12', '3', ')']` |

### 11.2 The parser
Input: Charme program **string**; output: a **nested list** (parse tree) encoding structure, with **parentheses removed** (their presence determines the structure).
`(define square (lambda (x) (* x x)))` → `['define', 'square', ['lambda', ['x'], ['*', 'x', 'x']]]`.

```python
def parse(s):
    def parse_tokens(tokens, inner):          # inner: are we inside an open parenthesis?
        res = []
        while len(tokens) > 0:                # keep going while tokens remain
            current = tokens.pop(0)           # remove AND return the first token -> progress guaranteed
            if current == '(':
                res.append(parse_tokens(tokens, True))   # RECURSION: parse the inner expression
            elif current == ')':
                if inner: return res          # closes the current box: hand it back up
                else: raise SyntaxError('Unmatched close paren')   # ")" with nothing to close
            else:
                res.append(current)           # an ordinary token goes straight into the result
        if inner:                             # ran out of tokens but a "(" was never closed
            raise SyntaxError('Unmatched open paren')
        return res
    return parse_tokens(tokenize(s), False)   # start OUTSIDE any parenthesis

print(parse('(+ 1 (* 2 3))'))   # [['+', '1', ['*', '2', '3']]]
print(parse('(+ 1 2) (+ 3 4)')) # [['+', '1', '2'], ['+', '3', '4']]   (two top-level expressions)
```
* This is a **recursive descent parser**: each `(` triggers a recursive call that consumes tokens until the matching `)`.
* Why `inner` matters: it lets the parser distinguish a *valid* `)` (closes an open box) from an *unmatched* `)` (error), and detect an *unclosed* `(` at end of input.
* `pop(0)` **mutates** the token list, so each call makes progress (the list shrinks) — the loop terminates.
* The book's `parse` returns a *list of expressions* (hence `[['+', '1', '2']]` even for one expression); `parse('150')` → `['150']`.

---

## What to remember

1. **Interpreter** = program that takes a program in some language as input and produces that program's output. **Programs are data** to an interpreter.
2. Interpreter for a target language needs **parser + evaluator**.
3. **Parser** = string → structural parse (parse tree); **evaluator** = implements evaluation rules.
4. **Charme** = tiny Scheme subset, universal, implemented in **Python** (created by **Guido van Rossum, 1991**).
5. **Python and Scheme are both universal** (can express all mechanical computation).
6. Python programs = **statements**; **whitespace/indentation** gives structure; statements have **no value**; `return` supplies a procedure's result.
7. **Precedence** is encoded in the grammar (`*` higher than `+`; comparisons lower than `+`).
8. Types: **list (mutable, O(1) index)**, **string (immutable)**, **dictionary (key→value, ~O(1), keys immutable)**.
9. **Token** = indivisible syntactic unit; Charme tokens separated by whitespace; parentheses are their own tokens. The example expression has **15 tokens**.
10. Tokenizer → list of strings; **Parser → nested lists**, parentheses removed; **recursive descent**.
11. Parser error cases: **unmatched close paren**, **unmatched open paren**.
12. Python control: `if/elif/else`, `for x in collection`, `while`, `return`.

## Exam pitfalls

* **Parser vs. evaluator.** The parser only determines *structure*; it never computes `(+ 1 2)` = 3. Evaluating is the evaluator's job.
* **Tokenizer vs. parser.** Tokenizer = flat list of tokens; parser = nested structure.
* **Forgetting to flush the last token** is the classic tokenizer bug; the final `if len(current) > 0` handles it.
* **Dictionary keys must be immutable** (a list can't be a key).
* **Strings immutable, lists mutable.** `s = s + c` creates a new string each time.
* **Don't call Python "compiled" or "interpreted" blindly** — this chapter uses Python as a language to *write* an interpreter in. Keep "the language we implement" (Charme) separate from "the language we implement it in" (Python).
* **Whitespace significance in Python** vs. Scheme (parentheses). Mention it when comparing languages.
* Python 2 vs 3: the book uses `raw_input`, `print x`, `has_key`; modern Python uses `input`, `print(x)`, `in`. (Concepts identical.)

## Connections to other sections

* **Unit 1 (Language, grammar, RTNs — Ch. 2):** the grammar rules (BNF-style `Expression ::⇒ ...`) are what the parser implements; precedence is a grammar property.
* **Ch. 5 (Data) & Ch. 9 (Mutation):** Python lists ≈ mutable lists; `pop`/`append` are mutators.
* **Ch. 10 (Objects):** in Python, strings/lists are objects with methods; Part B uses classes.
* **Ch. 7 (Cost):** list indexing and dictionary lookup constant time facts feed cost analysis.
* **Reading 2:** Python is multi-paradigm; this chapter shows its imperative side.

## Study questions (UNGRADED practice only)

> My own practice questions (official guide not uploaded). Not graded work.

### Q1. What does it take to implement an interpreter for a language? Explain each component.
**Model answer.** *Definition:* an interpreter is a program that takes a program in a target language as input and produces that program's output. *Components:* **(1) parser**: converts the program string into a parse tree. It has two steps — a tokenizer (string → tokens, e.g. `(define x 3)` → `(`, `define`, `x`, `3`, `)`) and a structuring step (tokens → nested lists using recursive descent). **(2) evaluator**: takes the parse tree (and an environment) and applies the language's evaluation rules (Part B). *Conclusion:* parser provides syntax/structure, evaluator provides meaning; changing the evaluator changes the language's meaning.

### Q2. Trace `tokenize` and `parse` on `(+ 1 (* 2 3))`.
**Model answer.** Tokens: `['(', '+', '1', '(', '*', '2', '3', ')', ')']`. Parse: first `(` → recursive call; `+`, `1` appended; second `(` → another recursive call collecting `*`, `2`, `3`; the first `)` returns `['*','2','3']` to the middle call; the last `)` returns `['+','1',['*','2','3']]`; the outer call wraps it as `[['+','1',['*','2','3']]]`.

### Q3. Compare Python's list, string, and dictionary.
**Model answer.** Definitions + mutability + efficiency + example, as in the table above; conclude with how each is used in the interpreter (list for tokens/parse trees, string for the input and current token, dictionary for frames).

---

## Active-recall question

Without running anything, write the exact output of `tokenize('(f (g 1) 22)')` and then the exact output of `parse('(f (g 1) 22)')`. Then explain in one sentence why `parse` needs the boolean `inner` parameter.
