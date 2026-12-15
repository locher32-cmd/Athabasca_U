# Section 4 (part a) - Evans Chapter 5: Data

**Source:** Evans, *Introduction to Computing*, Chapter 5 (pp. 75-103). Study Guide Section 4 ("Data and Abstraction").

**Guide objectives:** describe the roles of abstraction; define and analyze ADTs; define/analyze ADT behaviour with pseudocode; validate Stack and Array ADTs with case analysis (the Stack/Array ADTs are in Zhang's reading - see `04b_...md`).

---

## 1. Stage 1 - Plain-English mental model

**Why more than numbers?** Until now our "ingredients" are single things: one number, one true/false. Real problems have *structured* things: a calendar date (day + month + year), a playing card (rank + suit), a shopping list of any length. You *could* squash anything into one gigantic number, but then nobody can think about it. We want ingredients shaped like the problem.

**Types = "what kind of thing is this and what can I do with it?"** A number can be added; a true/false can steer an `if`; a recipe (procedure) can be run. Using the wrong kind of thing is a mistake, like trying to eat a spoon. Every recipe has a *shape*: "takes two numbers, gives back a number."

**Pairs = a two-pocket envelope.** A pair is the simplest container: two slots. `cons` packs two things in; `car` pulls out the left pocket; `cdr` pulls out the right pocket. A pocket can itself hold another envelope, so you can nest envelopes inside envelopes to hold bigger things.

**Lists = a chain of envelopes with an end marker.** To hold *any number* of things: each envelope holds one item in its left pocket and, in its right pocket, *the rest of the chain*. The last envelope's right pocket holds a special "nothing here" marker (`null`). Without that end marker you'd have an endless chain you could never start building - it's the same missing-stopping-rule problem as a circular definition.

**Working with a chain:** since a chain is "one item + a smaller chain," the natural way to handle it is recursion: *base case = empty chain; recursive case = deal with the first item, then do the same to the rest.* Typical jobs: count them, add them, find the n-th, make a new chain where each item is changed (**map**), keep only some (**filter**), glue two chains (**append**), flip (**reverse**).

**Data abstraction = a dashboard instead of an engine.** Don't make users remember "a position is a pair whose first cell is the row." Give them named controls: `make-position`, `get-row`, `get-column`. Then you can swap the engine underneath (pairs -> tagged lists -> something else) and nobody using the dashboard has to change a thing. Also, Evans warns: don't name things after how they are built (`car` and `cdr` are named after a 1950s register - a bad name that stuck).

---

## 2. Stage 2 - Academic & technical translation

### 2.1 Types (Evans 5.1)

- **Scalar data** = simple data with no structure (numbers, Booleans).
- **Datatype** = defines a **set (often infinite) of possible values**. Internally all data is just bits, so the **type** says what the bits **mean** and **what can be done with them**.
- Primitive types: **Number**, **Boolean**, **Procedure**. Every real computer has finitely many values of each type, but we reason as if infinite.
- **Type notation:** `Number x Number -> Boolean` for `>`: inputs on the left separated by x, output on the right. `bigger : Number x Number -> Number`. Procedure types depend on input/output types, so there are **infinitely many** procedure types. The x notation makes sense by counting: two Booleans give 2 x 2 possible inputs.
- *Type inference by analysis:* we know `bigger` takes Numbers because its body applies `>` (Number x Number -> Boolean). Output is a Number since both branches return an input.
- Using the wrong type produces an **error** (e.g., `(car 1)`: "expects argument of type pair").
- **Higher-order types:** `(Number -> Number) x (Number -> Number) -> (Number -> Number)` is the type of something like `fcompose`.

### 2.2 Pairs (Evans 5.2)

| Procedure | Type | Meaning |
|---|---|---|
| `cons` | Value x Value -> Pair | builds a Pair (first cell, second cell); inputs can be any type |
| `car` | Pair -> Value | first cell |
| `cdr` | Pair -> Value | second cell |

- Names: **cons** = "construct"; **car** = "Contents of the Address part of the Register"; **cdr** = "Contents of the Decrement part of the Register" (IBM 704, original LISP). **Lesson: it's a mistake to name things after implementation details.**
- DrRacket prints `(37 . 42)`. Nested pairs: `(define doublepair (cons (cons 1 2) (cons 3 4)))`; `(cdr (car doublepair))` -> 2; `(car (cdr doublepair))` -> 3; `((fcompose cdr cdr) doublepair)` -> 4.
- `(car (car (car doublepair)))` -> **error** (applies `car` to scalar 1). *The type of data defines how it can be used.*
- Diagrams: **box-and-arrow notation** (cells as boxes; arrows to non-simple contents).
- **Making pairs from procedures (5.2.1):** no magic needed:
```scheme
(define (scons a b) (lambda (w) (if w a b)))   ; a pair IS a procedure that remembers a and b
(define (scar pair) (pair true))
(define (scdr pair) (pair false))
```
  This is a powerful universality/abstraction demonstration: **data can be built from procedures**.
- **Triples to octuples (5.2.2):** an n+1-uple is a Pair whose second cell is an n-uple. `make-triple` as `(cons a (cons b c))`.

### 2.3 Lists (Evans 5.3)

- Tuples need a new definition per length; we want **any length**. "An any-uple is a Pair whose second cell is an any-uple" has **no stopping point** (can't be built without already having one) - like `MoreDigits` without `e`.
- **`null`** (printed `()`) = empty list. `null?` tests for it.
- **Recursive definition:** **A List is either (1) null or (2) a Pair whose second cell is a List.** Grammar: `List ::=> null | (cons Value List)`.
- `(list 1 2 3)` = `(cons 1 (cons 2 (cons 3 null)))`. Three Pairs for three elements.

| Procedure | Type | Output |
|---|---|---|
| `cons` | Value x Value -> Pair | a Pair |
| `car`, `cdr` | Pair -> Value | first / second cell |
| `list` | zero or more Values -> List | list of inputs |
| `null?` | Value -> Boolean | true if null |
| `pair?` | Value -> Boolean | true if a Pair |
| `list?` | Value -> Boolean | true if a List |

*Note:* `(cons 1 2)` is a Pair but **not** a List (second cell is not a List). `(cons (list 1 2 3) 4)` is a Pair, not a List.

### 2.4 List procedures (Evans 5.4)

**Strategy specialised for lists:** (1) be very optimistic; (2) base case = **empty list**; (3) recursive case = solve for the **`cdr`** (the rest) and combine with the **`car`**; (4) combine. With numbers you progress by subtracting 1; with lists, by **taking the `cdr`**.

**Procedures that examine lists (list -> scalar):**
```scheme
(define (list-length p) (if (null? p) 0 (+ 1 (list-length (cdr p)))))
(define (list-sum p)    (if (null? p) 0 (+ (car p) (list-sum (cdr p)))))
(define (list-product p)(if (null? p) 1 (* (car p) (list-product (cdr p)))))
```
Product's base case is **1** (not 0; otherwise everything multiplies to 0).

**Generic accumulator (5.4.2) - a higher-order procedure:**
```scheme
(define (list-accumulate f base p)
  (if (null? p) base (f (car p) (list-accumulate f base (cdr p)))))
(define (list-sum p)     (list-accumulate + 0 p))
(define (list-product p) (list-accumulate * 1 p))
(define (list-length p)  (list-accumulate (lambda (el length-rest) (+ 1 length-rest)) 0 p))
```
Pattern recognition at work: sum, product and length share one skeleton.

**Accessing the n-th element (Example 5.3):** base case n = 1 -> `(car p)`; recursive: `(list-get-element (cdr p) (- n 1))`. Out-of-range index gives an error unless you add a `null?` check with `(error "Index out of range")` - **defensive programming** = explicitly checking for invalid inputs, giving clear error messages instead of hard-to-debug failures.

**Procedures that construct lists (5.4.3) - base case usually `null`; recursive case uses `cons`:**
- **Map** (Example 5.4): apply a procedure to every element.
```scheme
(define (list-map f p)
  (if (null? p) null (cons (f (car p)) (list-map f (cdr p)))))
```
- **Filter** (5.5): keep elements passing a test.
```scheme
(define (list-filter test p)
  (if (null? p) null
      (if (test (car p)) (cons (car p) (list-filter test (cdr p)))
                         (list-filter test (cdr p)))))
```
  Also definable with `list-accumulate`.
- **Append** (5.6): `(if (null? p) q (cons (car p) (list-append (cdr p) q)))`.
- **Reverse** (5.7): `(list-append (list-reverse (cdr p)) (list (car p)))` (cons only adds at the front, so use append with a singleton list).
- **Intsto** (5.8): list `1..n`. Base case on a *number* (0). `revintsto` gives descending order; fix by reversing or by `list-append ... (list n)`. All variants produce the same output but **take different amounts of work** (Part II / Unit 2 analysis).

### 2.5 Lists of lists (Evans 5.5)

- Elements may be Lists; procedures then use **more than one recursive call** (one for the first element if it is a list, one for the rest).
- `nested-list-sum` (list of lists, uses `list-sum` on each); `deep-list-sum` (arbitrary nesting: if `(list? (car p))` recurse into it, else add the number); `list-flatten` (append inner lists); `deep-list-flatten`; `deep-list-sum` = `(fcompose deep-list-flatten list-sum)`.
- **Exploration 5.1: Pascal's Triangle** - each number is the sum of the two above; row n gives the binomial coefficients of (x+y)^n and the "n choose k" counts. Example: (pascals-triangle 4) -> ((1) (1 1) (1 2 1) (1 3 3 1) (1 4 6 4 1)).

### 2.6 Data abstraction (Evans 5.6)

- **Data abstraction** = **hiding how data is represented from how it is used.** Goal: think at the level of the problem (positions, moves, boards) not "which cell of the pair".
- **Good data abstraction** is abstract enough to be used without worrying about which cell contains what; provide **meaningfully-named procedures** (constructor + selectors).
- **Exploration 5.2 - Pegboard puzzle** (extended example): triangular board of 15 holes, jump pegs to remove them; win = exactly one peg left. Design **datatypes first**: **Position** (row, column; `make-position`, `position-get-row`, `position-get-column`), **Direction**, **Move** (start Position + Direction -> jumped and landing positions computed), **Board** (`make-board`, `board-rows`, `board-valid-position?`, `board-is-winning?`, `board-contains-peg?` ...).
  - **Tagged list** = a list whose first element is a **tag** (a Symbol like `'Position`) identifying the datatype; every operation checks the tag -> a *defensive* implementation (clear "Bad tag" error).
  - **Brute force** = try all possibilities (works only on small problems; generalised pegboard is **NP-complete** - no known substantially better algorithm).
  - Solution: generate all positions (map + intsto + flatten), all conceivable moves, filter on-board, filter legal, then **recursively try moves** (`solve-pegboard` and `try-moves`). Starting with a full board returns **false** (unwinnable); with the top peg removed it finds a solution in ~3 minutes.
  - Key lesson: **only the procedures named `board-...` need change if the Board representation changes** - the point of abstraction (representation independence).
  - Key design lesson: *"Most of the work in solving the problem is defining the right datatypes."*

### 2.7 Summary of Part I (Evans 5.7) - the three themes revisited

| Theme | Where we saw it |
|---|---|
| **Recursive definitions** | Grammars (base case produces a terminal/empty), procedures (base case = known small answer), **data structures** (List: base case `null`) |
| **Universality** | The small Scheme subset is a **universal programming language** - powerful enough to describe all computations; code and data are interchangeable (procedures as inputs/outputs) |
| **Abstraction** | **Procedural abstraction** (a procedure with inputs abstracts infinitely many processes) and **data abstraction** (procedures hide the representation) |

### Vocabulary Bridge

| Plain-English phrase | Formal term |
|---|---|
| "One thing, no structure" | **Scalar data** |
| "What kind of thing, and what can I do with it" | **Datatype** (a set of values + allowed operations) |
| "Two-pocket envelope" | **Pair** (`cons`, `car`, `cdr`; cells) |
| "Chain of envelopes" | **List** (recursive data structure) |
| "Nothing here" marker | **`null`** (empty list); the **base case** of the List definition |
| "Handle first item, then do the rest" | **Recursion on `car`/`cdr`** |
| "Change every item" | **Map** |
| "Keep only some items" | **Filter** |
| "Combine all items into one" | **Accumulate / fold / reduce** |
| "Dashboard instead of engine" | **Data abstraction / abstract data type (ADT)** |
| "Label on the envelope saying what it holds" | **Tagged list** |
| "Check inputs and give a clear error" | **Defensive programming** |
| "Try every possibility" | **Brute force** |
| "The data shapes decide the solution" | **Data modelling** |

### Commented Python snippet - lists, map/filter/accumulate, and a data abstraction

```python
# Python lists play the role of Scheme lists. Here is the Scheme pattern with
# "first item" (car) and "rest" (cdr).
def list_sum(p):
    if not p:                       # BASE CASE: empty list (null)
        return 0
    return p[0] + list_sum(p[1:])   # first item (car) + sum of the REST (cdr)

def list_map(f, p):                 # higher-order: f is a procedure
    if not p:
        return []                   # map of nothing = nothing
    return [f(p[0])] + list_map(f, p[1:])   # cons (f (car p)) onto the mapped rest

def list_filter(test, p):
    if not p:
        return []
    rest = list_filter(test, p[1:])
    return [p[0]] + rest if test(p[0]) else rest   # keep or skip the first item

def list_accumulate(f, base, p):    # generic: sum, product, length are all special cases
    if not p:
        return base
    return f(p[0], list_accumulate(f, base, p[1:]))

print(list_sum([1, 2, 3]))                                     # 6
print(list_map(lambda x: x * x, [1, 2, 3]))                    # [1, 4, 9]
print(list_filter(lambda x: x >= 0, [1, -3, -4, 5, -2, 0]))    # [1, 5, 0]
print(list_accumulate(lambda el, rest: 1 + rest, 0, [7, 8, 9]))  # 3  (length)

# DATA ABSTRACTION: callers use the named operations and never touch the tuple layout.
def make_position(row, col):  return ("Position", row, col)   # tagged tuple
def position_get_row(pos):
    assert pos[0] == "Position", "Bad tag"                    # defensive check
    return pos[1]
```

---

## 3. What to remember

- **Datatype** defines the set of values and what can be done; **scalar** = no structure. Types: Number, Boolean, Procedure. Notation `Number x Number -> Boolean`.
- **Pair:** `cons`, `car`, `cdr` (names from the IBM 704; don't name things after implementation).
- **List = null OR a Pair whose second cell is a List.** Needs the base case `null`.
- `(cons 1 2)` is a Pair, not a List.
- **List-procedure strategy:** base case empty list; recursive case on `cdr`.
- **Product base case = 1; sum base case = 0.**
- **Generic accumulator** `list-accumulate f base p`; **map**; **filter**; **append**; **reverse**; **intsto**; **flatten**; **deep** versions use two recursive calls.
- **Defensive programming** = check invalid input, give meaningful errors. **Tagged list** = tag + data.
- **Data abstraction** = hide representation from use; only the `board-` procedures change if the Board changes.
- **Pegboard** = brute force, NP-complete generalisation; full board has no solution.
- **Part I themes:** recursive definitions, universality, abstraction.

## 4. Exam pitfalls

- **Calling a nested pair a list** or forgetting the `null` base case.
- **Wrong base case value** (product = 0).
- **Confusing `car`/`cdr`** or applying them to scalars (type error).
- **Describing abstraction as "removing information."** It's hiding details *behind names/interfaces* so they can be changed.
- **Mixing up "what" and "how."** ADT = what operations do; implementation = how.
- **Forgetting that the recursive step must shrink the list** (use `cdr`).
- **Saying "map" modifies the original list.** It builds a **new** list.
- **Concluding "same output => same cost."** `intsto` variants differ in running time (Unit 2).

## 5. Connections

- **Chapters 2-4:** the List definition is the same recursive-with-base-case shape as `MoreDigits`; list procedures are Ch 4 recursion with `null` as the base.
- **Section 1 (Zhang):** data structures and abstraction are core areas/foundations of CT.
- **Zhang Reading 1 Sec 2** (next file): ADT, Stack, Array with pseudocode - the formal version of Evans' data abstraction; `list-map`/`list-filter`/`list-accumulate` correspond to **Map/Filter/Reduce** (MapReduce).
- **Unit 2:** Ch 7 (efficiency of list operations, e.g., append/reverse cost), Ch 8 (sorting/searching lists/trees); **Unit 3:** OOP/encapsulation continue data abstraction.

## 6. Study questions - ungraded practice

*(Section 4 Q2 and Q3 are answered in `04b_zhang_reading1_sec2_data_abstraction.md`, together with Q1, since they rely on Zhang's definitions.)*

**Practice drill (not from the guide):** Without running anything, write `list-count-positive` (counts how many numbers in a list are > 0) using (a) direct recursion and (b) `list-accumulate`. State the base case and what the combining function does.

## 7. Active-recall question

> **Trace it yourself:** Evaluate `(list-map (lambda (x) (+ x 1)) (list 4 5))` by writing out the recursive calls (winding) and the `cons` results (unwinding). Then explain in two sentences why `(cons 4 5)` is a Pair but not a List, and what single change makes it one.
