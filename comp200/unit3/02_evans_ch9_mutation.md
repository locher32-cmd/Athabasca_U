# Unit 3 · Evans Chapter 9 — Mutation (and imperative programming)

**Source:** David Evans, *Introduction to Computing: Explorations in Language, Logic, and Machines*, Ch. 9 (pp. 179–194). Check the book's **Errata** PDF too (e.g. p. 199 note affects Ch. 10).
**Why it's in Unit 3:** it is the precise, under-the-hood version of "imperative programming" from Reading 2, and it is the bridge to objects (Ch. 10).

> Scheme code appears in the book. I give each idea in plain English first, then Scheme as the book writes it, then Python (the language you will actually use), so you can recognise either.

---

## Stage 1 — Plain-English mental model (no jargon)

Until now, every labelled jar in our kitchen had **one permanent label and one permanent content**. A jar labelled `x` that contained 3 always contained 3. That made life easy: to know what `x` means, just read the label.

This chapter lets us **empty a jar and put something new in it**. Now a jar labelled `counter` can hold 0, then 1, then 2. Powerful, and it makes some jobs much easier and faster (you can fix one item in a big list instead of rebuilding the entire list). But three new headaches appear:

1. **Time matters.** The same instruction (`add one and tell me the number`) gives a *different* answer each time you do it. Before, doing the same thing twice always gave the same answer.
2. **Order of work matters.** If you ask "tell me what's in jar `counter`, and also add one to it and tell me", the answer depends on which one you do first. The old rules never said an order, because it never mattered.
3. **Two names, one thing.** If two labels are stuck on the *same* physical jar, emptying it through one label changes what the other label shows. That's surprising when you didn't know the labels pointed at the same jar.

Because jars can change, we also have to be careful about **where** we look when a label is used. So we picture a set of **rooms** (a big house-wide room, plus small private rooms that are created each time a recipe is followed). Each room has shelves of labelled jars. When you need a label, you look on the shelves of your room first, and if it's not there, you step into the next room out, and so on until the house-wide room. If it's not even there: error, "I don't know that name."

---

## Stage 2 — Academic & technical translation

### Vocabulary Bridge

| Plain English | Formal term |
|---|---|
| "Empty a jar and put in something new" | **Assignment** / **mutation** (`set!` in Scheme, `=` in Python) |
| "The instructions that do the emptying" | **Mutators** (special forms that change the value in a place) |
| "A jar" | **Place** (holds the value associated with a name) |
| "A shelf of labelled jars" | **Frame** (a collection of places) |
| "A room = a shelf + pointer to the next room out" | **Environment** (a frame + a pointer to a **parent environment**) |
| "House-wide room" | **Global environment** (no parent; holds built-ins and top-level definitions) |
| "Same action, different answers over time" | A **non-functional** procedure (not like a math function); **side effect** |
| "Do these steps in order, last one is the answer" | **`begin`** expression (special form) |
| "Two labels on one jar" | **Aliasing** |
| "Same jar vs. identical-looking jars" | **Identity vs. equality**: `eq?` tests *same object* |
| "Frozen pair" vs "changeable pair" | **Immutable** Pair vs **MutablePair** (`mcons`, `set-mcar!`, `set-mcdr!`) |
| "Programming by changing things until it's right" | **Imperative programming** |
| "Repeat while condition is true" | **`while` loop** |
| "Looks up label here, then outward" | **Stateful evaluation rule for names** (scope chain) |

### 1. Assignment and `begin` (9.1)
* `(set! name expr)` evaluates `expr` and **replaces the value in the place** called `name`. **An assignment has no value**; it is used for its **side effect**. The `!` is a naming convention meaning "may mutate state."
* `begin` evaluates subexpressions **left to right** and its value is the value of the **last** one. It must be a **special form** because the normal application rule does *not* specify evaluation order. The procedure-definition syntax and `let` contain a **hidden begin**.

```python
# Python equivalent of (define num 200) (set! num 150) (set! num 1120)
num = 200
num = 150          # assignment: replaces the value in the place called num
num = 1120         # num is now 1120 (earlier values are gone)
```

### 2. The impact of mutation (9.2)
* **Example 9.1 – counter:** `(define (update-counter!) (set! counter (+ counter 1)) counter)`. Each call returns 1, 2, 3… The **substitution model of evaluation breaks**, because the value of `counter` changes during evaluation.
* **Ambiguity:** in `(+ counter (update-counter!))` the application rule doesn't fix operand order, so first time it's 1 *or* 2 (and 3 or 4 the second time) depending on order.

```python
counter = 0
def update_counter():
    global counter          # say: "I mean the shared jar, not a new local one"
    counter = counter + 1   # side effect
    return counter

print(update_counter())  # 1
print(update_counter())  # 2  <- same call, different answer = not a mathematical function
```

### 3. Names, places, frames, environments (9.2.1)
* **Place** = name + value; **frame** = collection of places; **environment** = frame + parent pointer; **global environment** has no parent. Value of an expression depends on the **expression AND its environment**.
* Procedures are characterised by **parameters, body, and pointer to the environment in which they'll be evaluated** (their defining environment).

### 4. Stateful evaluation rules (9.2.2) — memorize these three
1. **Names:** search the evaluation environment's frame for a matching place. If found → its value. Otherwise evaluate the name in the **parent**. No parent → **error (undefined name)**.
2. **Definition:** creates a new place with that name in the **current frame** (or replaces the existing one in this frame). `define` ≠ `set!`: `set!` *finds* an existing place by the names rule (possibly in an outer environment) and changes it. Advice: use `define` for the first definition and `set!` to change.
3. **Application of a constructed procedure:** (1) make a new environment whose **parent is the environment of the applied procedure** (where it was *defined*); (2) create a place for each parameter, initialised to the value of the matching operand (operands are evaluated in the application's environment); (3) evaluate the body in the new environment; its value is the application's value.

**Worked trace — `(define inc (make-adder 1))` then `(inc 149)`** (Figures 9.3–9.4):
```
(define (make-adder v) (lambda (n) (+ n v)))
```
1. `(make-adder 1)` creates **Env 1** with `v = 1` (parent: global). It returns a `lambda` whose defining environment is **Env 1**.
2. `inc` (in the global environment) now refers to that procedure.
3. `(inc 149)` creates **Env 2** with `n = 149`; its parent is the procedure's defining environment (Env 1), **not** the caller's.
4. Evaluate `(+ n v)` in Env 2: `n` found in Env 2 (149); `v` not found → parent Env 1 → 1. Result **150**.

```python
def make_adder(v):          # each call creates a fresh environment holding v
    def add(n):
        return n + v        # n: local frame; v: found in the parent (enclosing) frame
    return add

inc = make_adder(1)         # v = 1 remembered in the enclosing environment
print(inc(149))             # 150   <- this "remembering" is called a closure
```

### 5. Mutable pairs and lists (9.3)
* The Pair datatype from Ch. 5 is **immutable** (cannot change after creation). **MutablePair**: `mcons`, `mcar`, `mcdr`, plus **`set-mcar!`** and **`set-mcdr!`** (return **Void**). It's an **error** to mix `car` with a MutablePair or `mcar` with an immutable Pair.
* `(set-mcdr! pair pair)` makes a **circular** structure (Figure 9.5): `(mcar (mcdr (mcdr (mcdr pair))))` is still 3. Recursing through such a list with `mcdr` **never terminates** (Exercise 9.4's point: `mlist-length` loops forever).
* **Mixed mutability:** an immutable pair containing a mutable pair: you can't change the outer cells, but you *can* change the inner mutable pair's cells.
* **MutableList** = null or a MutablePair whose second cell is a MutableList (`mlist`; needs `(require racket/mpair)`).
* Python lists are **mutable** (the book says so in Ch. 11); Python strings are **immutable**.

### 6. Imperative programming (9.4)
* **Functional programming:** main operation = **application** (pass outputs as inputs). **Imperative programming:** main operation = **assignment**; solve a problem by **modifying state** until the state is a solution. Languages: Pascal, Algol60, Java, Python (assignment written `:=` or `=`).
* **List mutators (9.4.1):** `mlist-map!`, `mlist-filter!`, `mlist-append!` change the list **in place**.
  * **Running time** same Θ(n) as the functional versions, but typically faster in practice; **memory**: functional `list-map` allocates n new cells → Θ(n) memory; `mlist-map!` mutates in place and is tail-recursive → **constant memory**.
  * `mlist-filter!` can't remove the *first* element (no way to change what the caller's variable points at) → must be combined with `set!`: `(set! a (mlist-filter! ... a))`.
  * `mlist-append!` errors on an empty first list (no pair to modify).
* **Aliasing:** after `(mlist-append! m1 m2)`, `m1`'s last cell *is* `m2`'s first cell; mutating `m1` (filtering) silently changes `m2` (from {4 5 6} to {4 6}). **`eq?`** tests whether two inputs are the **same object**: `(eq? (mcons 1 2) (mcons 1 2))` → false even though equal-looking.

```python
m1 = [1, 2, 3]
m2 = m1                 # ALIAS: both names refer to the SAME list object
m2.append(99)
print(m1)               # [1, 2, 3, 99]  <- changed "through" the other name!
print(m1 is m2)         # True  (Python's `is` ~ Scheme's eq?: same object)
m3 = [1, 2, 3, 99]
print(m1 == m3, m1 is m3)   # True False -> equal values, different objects
m4 = m1[:]              # slicing makes a copy -> breaks the alias
```

### 7. Imperative control: `while` (9.4.2)
* **`while` loop:** test condition + body; evaluate test; if true run body and repeat; stops when test is false. The book defines `while` as a *procedure* taking `test` and `body` **procedures** (so each iteration re-evaluates them).
* **`fibo-while`**: `a=1, b=1`; while `n>2`: `b = a+b`, `a = b−a` (because `b` already changed!), `n = n−1`. The trickiness: *the value of a variable depends on when it is used.* Alternative: save `oldb`.
* **Python double assignment:** `a, b = b, a + b` assigns both at once using old values.
* **`repeat-until`** (Ex. 9.12): body first, then test; repeats until test is true (body always runs at least once).

```python
def fibonacci(n):        # the book's own Python version
    a = 1
    b = 1
    while n > 2:         # test condition checked before every pass
        a, b = b, a + b  # double assignment: new a = old b; new b = old a + old b
        n = n - 1        # make progress toward ending the loop
    return b

print([fibonacci(i) for i in range(1, 9)])   # [1, 1, 2, 3, 5, 8, 13, 21]
```

### 8. Summary (9.5) — the chapter's thesis
Mutation **complicates evaluation rules** but **enables simpler, more efficient solutions** (no need to copy a data structure to change it). Cost: **order of events matters**; substitution is replaced by **always evaluating in an environment**; **harder to reason about** an expression's meaning. Ch. 10's fix: **package** procedures with the state they manipulate (objects).

---

## What to remember

1. **Mutators** change the value in a place; `set!` = **assignment**; an assignment has **no value** (used for **side effects**).
2. **Begin** = evaluate in order, value of the last; must be a special form (application doesn't fix operand order).
3. Mutation **invalidates the substitution model**; procedures stop behaving like mathematical functions.
4. **Place → Frame → Environment → Global environment** (definitions of each).
5. The **three stateful rules**: Names (search frame, then parent, else error); Definition (new place in current frame); Application (new environment with parent = procedure's defining environment, parameter places, evaluate body).
6. **define vs set!**.
7. **Immutable Pair vs MutablePair**; `mcons/mcar/mcdr/set-mcar!/set-mcdr!`; circular structures.
8. **Functional = application; Imperative = assignment** (change state to reach a solution).
9. In-place list mutators: **same Θ(n) time, constant memory** vs Θ(n) memory for functional versions.
10. **Aliasing**: multiple references to one object; `eq?` = same object.
11. **while loop** = test + body, repeat until test false; Python's `while` and double assignment.
12. Language list for imperative assignment operators: **Pascal, Algol60, Java, Python** (`:=` or `=`).
13. Price of mutation: hard to reason about code in isolation.

## Exam pitfalls

* **"Mutation is required for universal computation."** False. The chapter says every computation expressible with mutation is expressible with the purely functional subset; mutation only makes some things **more efficient and clearer**.
* **Mixing up `define` and `set!`.** `define` makes (or replaces) a place in the *current frame*; `set!` changes the place found by the names rule.
* **Wrong parent for a new environment.** It is the environment where the procedure was **defined**, not where it is **called**.
* **Equal vs. same.** Two objects can be equal in value but **not** the same object (`eq?` false).
* **Saying time complexity changes.** For `mlist-map!` the time is the same Θ(n); the *memory* is what changes (Θ(n) → constant).
* **Forgetting evaluation order ambiguity** when stating why `begin` must be a special form.
* **Writing "Python lists are immutable".** Lists are mutable; **strings are immutable**.
* When asked to *trace*, **draw the environments** (frames with places and parent pointers). Marks are for showing each new environment.

## Connections to other sections

* **Reading 2 (paradigms):** Table 2.1 "State: mutable" and "Side effects" = exactly this chapter; imperative = assignment-driven.
* **Ch. 4–5 (procedures, lists):** functional versions you now compare with mutating versions.
* **Ch. 7 (Cost):** Θ(n) time/memory analysis is reused here to compare list-map vs mlist-map!.
* **Ch. 10 (Objects):** encapsulation uses the new *environment* idea: a counter's variable lives in the environment created by `make-counter`.
* **Ch. 11 (Interpreters):** the interpreter's `Environment` class (frame as dictionary + parent) implements precisely the stateful rules here.

## Study questions (UNGRADED practice only)

> Official Unit 3 study questions weren't in the uploads; these are my practice questions based on the chapter. Not graded work. Use the structure shown.

### Q1. Explain how mutation changes the evaluation model of a programming language.
**Model answer.**
*Definition:* Mutation (assignment) changes the value associated with a name/place after it is defined; mutators like `set!` are used for their side effects and return no value.
*Components with examples:* (a) loss of the substitution model — `update-counter!` returns 1, 2, 3 for the same expression; (b) ambiguity of evaluation order — `(+ counter (update-counter!))` gives different results depending on operand order; (c) new structures — places, frames, environments (global environment has no parent); (d) revised rules for names, definition, application (new environment whose parent is the procedure's defining environment); (e) aliasing — appended lists share cells, so mutating one changes the other.
*Conclusion:* Mutation does not add computing power but allows more efficient/compact programs (no copying) at the cost of harder reasoning; the next step, objects, limits where state can be accessed.

### Q2. Compare functional and imperative programming using list-map and mlist-map!.
**Model answer.** *Definition:* functional programming builds results by applying procedures; imperative programming modifies state. *Components:* `list-map` builds a **new list** with `cons` (Θ(n) time, Θ(n) memory, original untouched); `mlist-map!` uses `set-mcar!` to **update the existing list** (Θ(n) time, constant memory, produces no output value, original changed). *Conclusion:* same asymptotic time; imperative saves memory but introduces side effects and aliasing risks.

### Q3. Define aliasing and explain why mutation makes it dangerous. Give an example.
**Model answer.** *Definition:* aliasing = more than one way to refer to the same object. *Why dangerous:* before mutation, values never changed so sharing was harmless; with mutation, a change via one reference is visible through all. *Example:* `m2 = m1; m2.append(99)` also changes `m1`; in the book, appending `m2` to `m1` then filtering `m1` changed `m2` to {4 6}. *Conclusion:* test identity with `eq?`/`is`, copy when you need independence.

### Q4. Trace the environments for `(define inc (make-adder 1)) (inc 149)`.
**Model answer.** See the worked trace above: Env 1 `{v: 1}` (parent global), Env 2 `{n: 149}` (parent Env 1). Name lookup of `v` goes Env 2 → Env 1 → **1**; result **150**.

---

## Active-recall question

Trace this Python code on paper (list each variable's value after each line, then say what is printed and *why*, using the word **alias**):

```python
a = [1, 2, 3]
b = a
c = a[:]
b.append(4)
c.append(5)
print(a, b, c)
print(a is b, a is c, a == c)
```
