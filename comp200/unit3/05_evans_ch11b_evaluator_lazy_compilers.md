# Unit 3 · Evans Chapter 11 (part B) — The evaluator, lazy evaluation, and interpreters vs. compilers

**Source:** David Evans, *Introduction to Computing*, Ch. 11 §11.3–11.5 (pp. 223–235).
**Runnable code:** `code/charme_python3.py` (Charme) and `code/lazycharme_python3.py` (LazyCharme).
**Important:** the last section of this note (compilers) is **NOT from the uploaded readings** — Evans only covers interpreters and Reading 2 only mentions "the language compiler" in passing. It is general-knowledge supplementary material, included because your course roadmap lists "Interpreters and Compilers." Check it against your official Unit 3 page.

---

## Stage 1 — Plain-English mental model (no jargon)

Part A gave us the **nested boxes** (the structured program). Now the **doing job**: a little worker who walks through the boxes and carries out each one.

The worker follows a short rule book — **one rule per kind of box**:

* **A plain number box** ("42") → the answer is just that number.
* **A label box** ("x") → look the label up on the shelves of the current room (and outward rooms). If it's nowhere, complain.
* **A "make a recipe" box** ("lambda") → build a recipe card that remembers (a) its ingredients' names, (b) its steps, and (c) **which room it was written in**.
* **An "if" box** → first work out the question; if yes, do only the first option; otherwise only the second.
* **A "remember this label" box** ("define") → put a new jar on the current room's shelf.
* **A "do this" box** (an application, like `(+ 2 3)` or `(fibo 10)`) → first work out *everything inside it*, then use the first answer (the recipe) on the other answers. To follow a recipe card, open a **new room** whose "next room out" is the room the recipe was **written** in, put the ingredients on its shelf, and follow the steps there.

Notice the worker keeps calling itself on smaller boxes. That's recursion, and that is the whole interpreter: a **short loop-less rule book** that calls itself.

**Lazy twist:** the normal worker works out *every* ingredient before starting a recipe, even if the recipe never uses some of them. A **lazy worker** says "I'll write each ingredient on a sticky note ('how to work this out, and in which room') and only work it out **if and when** the recipe actually needs it — and then I'll remember the answer so I never do it twice." The sticky note is a **thunk**. Laziness lets you describe things that would otherwise take forever (like "the list of all whole numbers") because you only ever do the work for the part you actually look at. It also lets you write your own `if`.

---

## Stage 2 — Academic & technical translation

### Vocabulary Bridge

| Plain English | Formal term |
|---|---|
| "Rule book with one rule per kind of box" | **Evaluation rules** (implemented by the **evaluator**, `meval`) |
| "The worker's main routine" | **`meval(expr, env)`** (meta-evaluator) |
| "A number, or a built-in action" | **Primitive** (numbers; primitive procedures; booleans self-evaluate) |
| "A room" | **Environment** (class with a **frame** dictionary and a **parent**) |
| "Recipe card remembering where it was written" | **Procedure** object: parameters + body + **defining environment** (a **closure**) |
| "Work out every ingredient first" | **Eager evaluation** |
| "Sticky note, work it out only if needed" | **Lazy evaluation**; the sticky note = **thunk** |
| "Remember the answer" | **Memoization** (a thunk's two states: unevaluated/evaluated) |
| "Force the sticky note to give its answer" | **`force_eval`** |
| "An `if` I wrote myself" | A procedure that behaves like the `if` **special form** (possible only with lazy evaluation) |
| "A list that never ends" | **Infinite list** / stream (only needed parts created) |
| "Translate whole program ahead of time" | **Compilation** (**compiler**) — supplement |

### 11.3 The evaluator

The core is one big dispatch on the *type* of expression:

```python
def meval(expr, env):
    if   is_primitive(expr):   return eval_primitive(expr)         # numbers, built-ins
    elif is_if(expr):          return eval_if(expr, env)           # special form
    elif is_definition(expr):  eval_definition(expr, env)          # no value returned
    elif is_name(expr):        return eval_name(expr, env)         # look up a variable
    elif is_lambda(expr):      return eval_lambda(expr, env)       # make a procedure
    elif is_application(expr): return eval_application(expr, env) # LAST: catch-all for lists
    else: raise ValueError('Unknown expression type: ' + str(expr))
```
**Order matters:** *special forms are tested before application*, because an `if`/`define`/`lambda` expression is also a list and would otherwise be treated as an ordinary application.

**Special forms** are recognised by their first element: `is_special_form(expr, keyword)` = `isinstance(expr, list) and len(expr) > 0 and expr[0] == keyword`.

#### The five Charme evaluation rules (numbers follow Scheme's)
| Rule | Charme implementation idea |
|---|---|
| **1. Primitives**: evaluate to their pre-defined value | `is_number` (string of digits) → `int(expr)`; primitive procedures and booleans **self-evaluate**. Primitive procedures are Python procedures taking a *list of already-evaluated operands* (`primitive_plus`, `_times`, `_minus`, `_equals`, `_lessthan`; `check_operands` reports wrong operand counts). `+` of no operands → 0; `*` of none → 1. |
| **2. Names**: look in the frame, then the parent; error if undefined | `Environment.lookup_variable` |
| **3. Application** (constructed procedure): new environment whose parent is the **procedure's** environment; bind params; evaluate body | `mapply` |
| **4. Lambda**: creates a procedure | `Procedure(params, body, env)` |
| **5. If**: evaluate predicate; if not `False` evaluate consequent else alternate | `eval_if` |
| *(Definition)* | `env.add_variable(name, meval(expr[2], env))`; produces **no output value** |

* **`and` in Python** short-circuits like Scheme's `and`: `isinstance(expr, str) and expr.isdigit()` is safe because `.isdigit()` only runs if `expr` is a string.
* **Environment class:** `__init__(parent)` sets `self._parent` and `self._frame = {}`; `add_variable` (define/update via dictionary assignment); `lookup_variable` checks the frame, else delegates to the **parent**, else errors "Undefined name". Global environment: parent `None`. This directly implements the **stateful rule for names** from Ch. 9.
* **Application (eager):**
  ```python
  def eval_application(expr, env):
      vals = [meval(sub, env) for sub in expr]     # evaluate EVERY subexpression (operator and operands)
      return mapply(vals[0], vals[1:])             # apply the first value to the rest
  ```
  `mapply`: primitive → `proc(operands)` ("just does it"); `Procedure` → new `Environment(proc.getEnvironment())`, check parameter count matches, `add_variable` each parameter, then `meval(body, newenv)`; otherwise error "Application of non-procedure".
* **`evalLoop`** = the **REPL** (read–eval–print loop): builds the global environment (`true`, `false`, `+ - * = <`), then repeatedly *reads* a string, `parse`s it, `meval`s each expression, and prints. `quit` ends it.
* Sample: `(define fibo (lambda (n) (if (= n 1) 1 (if (= n 2) 1 (+ (fibo (- n 1)) (fibo (- n 2)))))))` then `(fibo 10)` → **55**. (The interpreter prints `None` after a definition because definitions produce no value.)

**Worked trace — `(+ 2 (* 3 4))`:**
1. `parse` → `[['+', '2', ['*', '3', '4']]]`; `meval` the single expression.
2. It's an application (a list not starting with a special-form keyword). Evaluate each subexpression: `'+'` → name → the primitive plus; `'2'` → primitive → 2; `['*','3','4']` → application → evaluate `*`, 3, 4 → apply primitive times → 12.
3. Apply plus to `[2, 12]` → **14**.

**Why this chapter matters conceptually:** the interpreter is only ~100 lines, yet runs *every* computable program (Charme is universal) — evidence that Python can do anything Scheme can. It also shows that **the meaning of a language is defined by its evaluation rules**.

### 11.4 Lazy evaluation

* **Eager evaluation** (Charme, standard Scheme): all operand subexpressions are evaluated whether or not their values are needed. Consequence: any expression that doesn't always evaluate all its subexpressions (like `if`) **must be a special form** — you can't define a procedure that behaves like `if`.
* **Lazy evaluation:** an operand is evaluated **only when its value is needed**.
* **Lazy Application Rule 2:** same as the stateful rule except step 2 puts a **thunk** (not a value) in each parameter's place.
* **Thunk:** object holding `expr`, `env`, and `evaluated` (False initially). `value()`: if not yet evaluated, `force_eval` the expression in its saved environment, store the result, set `evaluated = True`; then return the stored value → **evaluated at most once**.
* **Two evaluators:** `meval` (leaves thunks as thunks; a thunk evaluates to itself) and `force_eval` (calls `meval`, and if the result is a thunk, forces it).
* **Changes needed:** `eval_application` wraps each operand in a `Thunk` and uses `force_eval` only for the **operator**; `mapply` forces ("dethunks") operands before applying a **primitive** (primitives need real values); `eval_if` uses `force_eval` for the **predicate** (needs its actual value) but plain `meval` for consequent/alternate; `evalLoop` uses `force_eval` to show the final value.

```python
# The heart of LazyCharme (see code/lazycharme_python3.py)
class Thunk:
    def __init__(self, expr, env):
        self._expr, self._env, self._evaluated = expr, env, False
    def value(self):
        if not self._evaluated:                       # first demand: do the delayed work
            self._value = force_eval(self._expr, self._env)
            self._evaluated = True                    # remember: never recompute
        return self._value
```

#### Lazy programming (11.4.2)
* **Your own `if`:** define `true = (lambda (a b) a)`, `false = (lambda (a b) b)`, `ifp = (lambda (p c a) (p c a))`. Under eager evaluation both branches would be evaluated; under lazy evaluation only the chosen branch's thunk is forced.
* **Infinite lists:** `cons`, `car`, `cdr` defined with lambdas; `(define ints-from (lambda (n) (cons n (ints-from (+ n 1)))))`. Eagerly, `(ints-from 1)` never finishes (no base case); lazily, `(car (ints-from 1))` → 1 and `(car (cdr (cdr (cdr (ints-from 1)))))` → 4, doing only the needed work.
* **Not everything terminates:** `(list-length (ints-from 1))` never terminates even lazily, since the list really is infinite.
* **Fibonacci streams:** `fibo-gen` / `(define fibos (cons 0 (cons 1 (merge-lists fibos (cdr fibos) +))))` — a list defined in terms of itself; works only because of laziness.
* **Key theory point:** Charme and LazyCharme are both **universal** → they express the **same set of computations**; laziness doesn't add power, it changes *how conveniently* things are expressed ("if the solution can't be expressed easily in an existing language, define and implement an interpreter for a new language").
* Quote to recall: John Backus, *"Much of my work has come from being lazy."* (Also Larry Wall's "three great virtues of a programmer: Laziness, Impatience, and Hubris.")

```python
# Python has the same idea built in: generators are lazy sequences
def ints_from(n):
    while True:          # an "infinite" list: values are produced only when asked for
        yield n
        n += 1

import itertools
print(list(itertools.islice(ints_from(1), 4)))   # [1, 2, 3, 4] - only 4 values are ever created
```

### 11.5 Summary (thesis)
Languages are tools for thinking as well as means to express programs. A programming language is defined by its **grammar** and **evaluation rules**. To implement one you need a **parser** (grammar) and an **evaluator** (evaluation rules). **Changing the evaluation rules changes what programs mean** and enables new approaches to problem solving.

---

## Supplement (NOT in the uploaded readings): interpreters vs. compilers

> General computer-science knowledge to cover the roadmap item "Interpreters and Compilers." Verify against your official Unit 3 page.

| | **Interpreter** | **Compiler** |
|---|---|---|
| What it does | Reads the program and **executes it directly**, step by step | **Translates the whole program** into another form (often machine code) *before* it runs; you then run the translated program |
| Output | The program's results | An executable/object file/bytecode (a new program) |
| Feedback | Errors appear when execution reaches them; great for interactive use (REPL) | Many errors (syntax, types) reported **before** running |
| Speed | Usually slower at run time (translation work repeated) | Usually faster at run time (translation done once; can optimize) |
| Portability | Same source runs anywhere an interpreter exists | Compiled output is often specific to a CPU/OS |
| Examples | Charme (this chapter), classic Scheme/Python REPLs | C, C++ (to machine code) |
| Hybrids | Python and Java: source compiled to **bytecode**, run by a **virtual machine**; many systems also use **just-in-time (JIT)** compilation | |

Both need the **front-end steps you learned here**: tokenizing/parsing (analysis). The difference is the *back end*: evaluate immediately (interpreter) vs. generate code for later (compiler). This also connects to Reading 2: in declarative/data-centric languages "the specific processing steps … are left to the language compiler."

---

## What to remember

1. **Evaluator** implements the language's **evaluation rules**; `meval(expr, env)` dispatches on expression type; **special forms before application**.
2. Charme types: numbers, primitive procedures, booleans, names, `if`, `define`, `lambda`, applications.
3. **Environment** = frame (dictionary) + parent; **lookup** goes frame → parent → error.
4. A constructed **Procedure** stores **params, body, defining environment**.
5. **Application:** evaluate all subexpressions (eager) → apply; new environment's parent = **procedure's defining environment**.
6. `define` returns no value; `evalLoop` = read-parse-evaluate-print loop.
7. Interpreter output for `(fibo 10)` = **55**.
8. **Eager vs. lazy evaluation**; **thunk** = delayed expression + environment + evaluated flag, evaluated **at most once**.
9. Under eager evaluation `if` **must** be a special form; lazy evaluation lets you define it as a procedure.
10. Lazy evaluation enables **infinite lists** (only needed parts built) — but some computations (length of an infinite list) still never terminate.
11. **Charme and LazyCharme are both universal** → same computations; lazy only changes expressiveness.
12. **Language = grammar + evaluation rules**; change the rules → new language.
13. Supplement: compiler translates **ahead of time**; interpreter executes **directly**; Python/Java use bytecode + VM.

## Exam pitfalls

* **Which environment is the parent?** The **defining** environment of the procedure (lexical), not the caller's.
* **Lazy ≠ more powerful.** Same set of computations; just easier to express some.
* **Thunk evaluated once.** Don't say "re-evaluated each time needed."
* **Forgetting which parts are forced** in LazyCharme: operator (forced), predicate of `if` (forced), operands of primitives (forced), the final printed value (forced); operands of constructed procedures and `if` branches are **not** forced yet.
* **Special-form order** in `meval`: if application were tested first, `if`/`define`/`lambda` would be mis-evaluated.
* **Interpreter vs. compiler:** don't claim "an interpreter doesn't parse" — it does; the difference is executing now vs. generating code.
* **Not every lazy program terminates** (`list-length` of an infinite list).
* **Eval vs. parse mix-up:** parse = structure; eval = meaning.
* **Definitions have no value** (that's why a REPL shows `None`/nothing).

## Connections to other sections

* **Ch. 9:** stateful rules for names/definition/application are exactly what `Environment`, `eval_definition`, `mapply` implement.
* **Ch. 10:** `Environment`, `Procedure`, `Thunk` are classes — objects with instance variables and methods.
* **Ch. 3–4 (Programming, Problems & Procedures):** the evaluation rules (primitives, names, application, lambda, if) are the ones introduced there.
* **Ch. 12 (Computability) / universality:** Charme is a **universal** language; the interpreter shows Python can do anything Scheme can. *(Ch. 12 may or may not be assigned — I did not write notes on it.)*
* **Reading 2:** lazy evaluation and pure functions/immutability belong to the functional-programming mindset; declarative languages leave steps to the language implementation.
* **Unit 2 (efficiency):** lazy thunks save work; eager recursion in `fibo` is exponential (Evans Ch. 7).

## Study questions (UNGRADED practice only)

> My own practice questions (official guide not uploaded). Not graded work.

### Q1. Explain how the Charme evaluator applies a constructed procedure.
**Model answer.** *Definition:* application of a constructed (user-defined) procedure creates a new environment in which the body is evaluated. *Steps with example* for `((lambda (x) (* x x)) 5)`: (1) evaluate every subexpression (operator → Procedure object, operand 5 → 5); (2) create `Environment(proc.getEnvironment())` — parent is the procedure's defining environment; (3) add a place for each parameter with its operand value (`x = 5`); (4) `meval` the body in the new environment → 25. Errors: parameter-count mismatch; applying a non-procedure. *Conclusion:* this implements the stateful application rule from Ch. 9.

### Q2. Compare eager and lazy evaluation; define a thunk.
**Model answer.** Eager: all operands evaluated before application; therefore `if` must be a special form. Lazy: operands evaluated only when needed, tracked with thunks (expression + environment + evaluated flag + saved value; evaluated at most once). Benefits: user-defined `if`; infinite lists (`ints-from`); Fibonacci streams. Limits: still can't finish `list-length` of an infinite list; both languages are universal so lazy adds convenience, not power.

### Q3. What are the roles of the tokenizer, parser, and evaluator, and what is the difference between an interpreter and a compiler?
**Model answer.** Tokenizer: string → tokens. Parser: tokens → parse tree (nested list). Evaluator: parse tree + environment → value. Interpreter executes directly; compiler translates the whole program first (hybrids like bytecode + VM exist). Give an example of each.

### Q4. Why does Evans say "changing the evaluation rules" is a problem-solving strategy?
**Model answer.** If a problem is hard to express in an existing language, define a new language whose evaluation rules suit it and write an interpreter; LazyCharme shows how one rule change (delayed operand evaluation) makes infinite structures and user-defined conditionals easy.

---

## Active-recall question

Trace `(define twice (lambda (f x) (f (f x))))` followed by `(twice (lambda (n) (+ n 1)) 5)` through the **eager** Charme evaluator. Write down (a) which environments get created, with their frames and parents, and (b) the final value. Then say in one sentence whether anything would change under LazyCharme (hint: what would be stored in the places for `f` and `x`?).
