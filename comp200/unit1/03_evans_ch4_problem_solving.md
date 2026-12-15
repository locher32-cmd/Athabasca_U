# Section 3 - Recursive Problem-Solving and Decomposition (Evans Chapter 4: Problems and Procedures)

**Source:** Evans, *Introduction to Computing*, Chapter 4 (pp. 53-73). Study Guide Section 3.

**Guide objectives:** explain higher-order procedures; describe **circular composition** and **recursive composition**; define a **recursive procedure**; define a higher-order procedure with a **case analysis**; **evaluate recursive applications**.

---

## 1. Stage 1 - Plain-English mental model

**Solving a problem vs. solving every instance.** If I ask "what's the best route from New York to Washington?", answering once isn't what a computer scientist wants. We want a *recipe* that works for *any* map, start and end. "A problem" = *what goes in* + *what property the answer must have*. A solution = a recipe that always finishes (an algorithm).

**The one big trick: divide and conquer.** No magic wand. You keep chopping the problem into easier problems until you reach ones you already know how to solve. The creative bit is choosing *which* easier problems fit back together into the answer.

**Trick #1 - Chain the machines (composition).** Imagine two machines on an assembly line: machine *f* does step 1 and its output drops straight into machine *g*, which does step 2. Together they make a bigger machine. Written in Scheme the order *looks* reversed, `(g (f x))`, because the inside bracket (f x) has to be worked out first.

**Trick #2 - Machines that handle machines.** You can hand a whole *machine* to another machine as its input, or have a machine *build* a new machine and hand it back. A machine that builds "add-3 machines" is an example. That's a **higher-order** procedure. Example: `fcompose` takes two machines and hands you back the chained machine.

**Trick #3 - Feed the machine its own output (recursion).** Imagine Russian nesting dolls: opening one reveals a smaller version of itself, until you reach the tiny solid doll in the middle. To "count the dolls" you could say: *if this is the solid doll, the answer is 1; otherwise, the answer is 1 + the answer for the doll inside.*

- If you *don't* shrink the doll each time, you'd open dolls forever (the **circular** version: `(define f (lambda (n) (f n)))` - an endless spiral).
- You need two things: **(1)** a **stopping case** you already know the answer to (the solid doll), and **(2)** a **step that makes the problem smaller** on each go.
- Think of an **elevator**: it takes you *down* floor by floor (winding) until you hit the ground (base case), and then the answers come back *up* (unwinding), each floor adding its bit.

**Tracking where you are.** While the dolls are opening, someone has to remember "I'm still waiting for the inner answer so I can multiply it by my number." That memory is a **stack of waiting jobs** - the same pile-of-trays idea as the RTN subnetworks in Chapter 2.

**The four-step recipe for solving with recursion (Evans' summary):** *Be optimistic -> find the simplest case -> imagine you already have the answer for one-size-smaller -> combine.*

**Debugging.** First versions are almost always wrong, even for experts. Test small pieces, predict the answer first, experiment, change one thing at a time. Two easy eyes into a running program: **print** things as it runs, and **trace** (an automatic log of every call and its answer).

---

## 2. Stage 2 - Academic & technical translation

### 2.1 Solving problems (Evans 4.1)

- **Problem** = defined by its **inputs** and the **desired property of the output**. We want an **algorithm** that solves **all instances**, not one instance.
- **Algorithm** (recall) = a procedure **guaranteed to always finish**. The word comes from the Latinised name of the Persian mathematician **Muhammad ibn Musa al-Khwarizmi**, who published a book on calculation with Hindu numerals in **825**. The **Babylonians** had algorithms for **square roots 3500+ years ago**.
- A **procedure** takes zero or more inputs and produces one output (or none): a mapping from inputs to output.
- **Divide-and-conquer** = solving problems by breaking them into simpler and simpler problems until they can be solved directly. Two key forms: **composition** and **recursive problem solving**.
- *(Footnote worth knowing: finding the best route without trying all routes is an open problem, tied to the most important open problem in CS - P vs NP, covered in later courses.)*

### 2.2 Composing procedures (Evans 4.2)

- **Composition** (Fig 4.2): output of f becomes input of g. Scheme: `(g (f x))`. The **inner subexpression `(f x)` is evaluated first** (evaluation Rule 3: evaluate all subexpressions, then apply).
- `(define fog (lambda (x) (g (f x))))` composes two *specific* procedures. Example: `(define sixth-power (lambda (x) (cube (square x))))`; `(sixth-power 2)` -> **64**.

**Procedures as inputs and outputs - higher-order procedures (4.2.1).**
- **Higher-order procedure** = a procedure that **takes other procedures as inputs** or **produces a procedure as its output**. Higher-order procedures let us write procedures that **behave differently depending on the procedures passed in**.
- Generic composition: `(define fog (lambda (f g x) (g (f x))))`. `(fog square cube 2)` -> 64; `(fog (lambda (x) (+ x 1)) square 2)` -> 9.
- `(define inc (lambda (x) (+ x 1)))` ("increment").
- Even better - **separate the input** and return a procedure:
```scheme
(define fcompose (lambda (f g) (lambda (x) (g (f x)))))
((fcompose inc inc) 1)        ; => 3
((fcompose inc square) 2)     ; => 9   (inc first, then square)
((fcompose square inc) 2)     ; => 5   (square first, then inc)  <- ORDER MATTERS
```
Note `(fcompose inc inc)` by itself evaluates to `#<procedure>` - a procedure value, not a number.

**Advantage of a higher-order procedure (Study Q3):** **generality and reuse** - write the pattern once (e.g., "apply f then g") and plug in different behaviours; reduces redundancy; encodes the *pattern* while leaving the *details* to the arguments (computational thinking: pattern recognition + abstraction).

### 2.3 Recursive problem solving (Evans 4.3)

**Circular composition (Fig 4.3).** Feed a procedure's output back into itself: `(define f (lambda (n) (f n)))`. **Never stops**: every application of f needs another application of f; no output is produced; the interpreter runs until stopped or out of memory. **This is a circular definition.**

**Recursive composition (Fig 4.4)** - fix: make *progress* and *stop*.
- **Base case** = the stopping condition: an input so simple the answer is already known (often 0 or 1 for numbers). *Same word as Chapter 2: `MoreDigits ::=> e`.*
- **Recursive case** = apply the procedure again to a **smaller input** that is **closer to the base case** (e.g., `(- n 1)`).
- Structure: an **if** expression: **predicate** tests for the base case; **consequent** gives the known answer; **alternate** is the recursive case.
```scheme
(define g (lambda (n) (if (= n 0) 1 (g (- n 1)))))   ; always ends with 1 for n >= 0
```
- **Winding** = calls go deeper toward the base case; **unwinding** = results flow back up. To solve interesting problems you **accumulate** results while winding or unwinding.

**Evans' three components of a recursive procedure (the guide's "two main components + combine"):** (1) **base case**; (2) **recursive case** with a smaller subproblem; (3) **combine** the sub-result with the current input.

**Example 4.1 - Factorial.** Number of arrangements of a 52-card deck = 52 x 51 x 50 x ... x 1 = 52! (a **68-digit** number starting with 8).
- **Recursive definition:** `0! = 1`; `n! = n * (n-1)!` for n > 0.
```scheme
(define (factorial n)
  (if (= n 0)
      1
      (* n (factorial (- n 1)))))
```
Only difference from `g`: the alternate *combines* the recursive result with n using `*`. **Accumulates during unwinding.**

**Example 4.2 - Find Maximum (higher-order + recursion).** `find-maximum` takes a *procedure* f and integer range `low..high` and outputs the greatest value of f over that range.
```scheme
(define (find-maximum f low high)
  (if (= low high)
      (f low)                                   ; base case: one value
      (bigger (f low) (find-maximum f (+ low 1) high))))  ; combine with smaller range
```
Example results: `(find-maximum (lambda (x) x) 1 20)` -> 20; `(find-maximum (lambda (x) (- 10 x)) 1 20)` -> 9; `(find-maximum (lambda (x) (* x (- 10 x))) 1 20)` -> 25.
**Case analysis idea** (the guide's "higher-order procedure with a case analysis"): the `if` splits the input into **cases** - the base case (`low = high`) and the recursive case (`low < high`) - and the procedure handles each case differently. Approach to *designing* it: pick the base case, then see how a slightly bigger input reduces to a smaller one (high = low + 1: `(bigger (f low) (f (+ low 1)))`; high = low + 2: nest another `bigger`; generalise by replacing the inner part with the recursive call).

**Example 4.3 - Euclid's algorithm (greatest common divisor).** From **Book 7 of Euclid's *Elements***. Uses `modulo` (remainder). Two properties: (1) if `(modulo a b)` = 0, gcd(a, b) = b; (2) otherwise gcd(a, b) = gcd(b, r) where r = `(modulo a b)`.
```scheme
(define (gcd-euclid a b)
  (if (= (modulo a b) 0)
      b
      (gcd-euclid b (modulo a b))))
```
Example: gcd of 150 and 200 = **50**. *Practice:* trace `(gcd-euclid 12 18)`: (modulo 12 18) = 12, not 0 -> `(gcd-euclid 18 12)`: (modulo 18 12) = 6 -> `(gcd-euclid 12 6)`: (modulo 12 6) = 0 -> answer **6**.
- **Tail recursive** = no further computation is needed after the recursive call returns; **the result of the recursive application is the final result** (no outer application). Advantage: can be evaluated **without keeping a stack of previous calls**. Factorial and find-maximum are **not** tail recursive (they multiply/compare *after* the recursive call returns); gcd-euclid **is**.

**Exploration 4.1 - Square roots (Heron's method).** Oldest algorithms. New guess `g_n = (g_(n-1) + a/g_(n-1)) / 2`. Converges very quickly (5 guesses give ~16 correct digits for sqrt 2). Idea: users care about the **tolerance** ("how close is it?") not the number of iterations, so change the stopping condition to `close-enough?`. *(Illustrates changing the base-case test to match what the user cares about - abstraction.)*

**Exploration 4.2 - Recipes for pi.** Gregory-Leibniz series: pi = 4/1 - 4/3 + 4/5 - 4/7 + ... (converges slowly; 1 digit after 10 terms; four digits after 10,000). **Madhava's** series converges much faster (21 terms -> 12 correct digits). **Feynman point**: six consecutive 9s in pi.

**Exploration 4.3 - Games.** Winning strategies by **working backwards from the winning position (the base case)**; Nim, Thai 21 (pile of 21 stones, take 1-3, last stone wins), Corner the Queen. *Recursive thinking applied to games.*

### 2.4 Evaluating recursive applications (Evans 4.4)

Recursive evaluation follows **exactly the same five evaluation rules** from Chapter 3.8; there is no special rule for recursion. The apparent circularity is resolved by the **`if` special form**: it does *not* evaluate the alternate when the predicate is true, so at the **base case** no further recursive call is made. (If `if` were an ordinary application, all subexpressions would be evaluated and the recursion would never finish.)

**Condensed trace of `(factorial 2)` (Evans' "most revealing steps"):**
```
(factorial 2)
(* 2 (factorial 1))              ; step 17: waiting for (factorial 1)
(* 2 (* 1 (factorial 0)))        ; step 31: waiting for (factorial 0)
(* 2 (* 1 1))                    ; step 40: base case returns 1
(* 2 1)                          ; step 41
2                                ; step 42: done
```
- Full evaluation of (factorial 2) takes **42 steps** using the substitution model (details of which rule used at which step were in the text).
- **The Evaluation Stack:** each recursive application is tracked using a **stack**; the first application started is the **last one to finish** (**LIFO**). Compare: RTN subnetwork stack (Ch 2).
- Evaluation order of subexpressions is **not specified** by the rule; the value does not depend on the order (*for this subset of Scheme*; side effects change that).
- *Open question from Ex 4.17:* which inputs make `(factorial n)` finish? Non-negative integers finish because n decreases by 1 each time and hits the base case 0; a negative number or a fraction (e.g., -1 or 0.5) never equals 0 so it never finishes.

### 2.5 Developing complex programs (Evans 4.5)

- **Debugging** strategy: (1) understand the intended behaviour (pick representative inputs with expected outputs); (2) experiment: observe actual behaviour on simple inputs first; (3) change in small steps and retest. Test sub-components independently. Grace Hopper's notebook, **1947**, shows the "first actual bug".
- **Printing:** `display`, `newline`, `printf` (with `~a` markers, `~n` newline). These produce **side effects**, not output values. **Side effect** = something that **changes the state of a computation**; side effects make reasoning harder because the **order of events matters**.
- **Tracing:** `(require racket/trace)` then `(trace proc)` prints each application and its output, indented to show nesting.

### 2.6 Summary (Evans 4.6) - the four-step recursive problem-solving strategy
1. **Be optimistic!** Assume you can solve it.
2. Think of the **simplest version** of the problem - the **base case**.
3. Consider how to solve a **big** version using the result for a **slightly smaller** version - the **recursive case**.
4. **Combine** base case and recursive case.
For numbers the base case is often 0, and the size is usually reduced by subtracting 1.

**Template for any recursive procedure (pseudocode):**
```
procedure solve(problem):
    if problem is simple enough (BASE CASE):
        return the known answer
    else (RECURSIVE CASE):
        smaller = make the problem smaller
        partial = solve(smaller)           # same procedure, smaller input
        return combine(problem, partial)   # build the answer from the pieces
```

### Vocabulary Bridge

| Plain-English phrase | Formal term |
|---|---|
| "A recipe that works for any map" | **Algorithm** solving **all instances** of a problem |
| "Chop it into easier problems" | **Divide-and-conquer / decomposition** |
| "Machine A's output drops into machine B" | **Composition** `(g (f x))` |
| "Machine that takes or makes machines" | **Higher-order procedure** |
| "Spiral that never stops" | **Circular composition / circular definition** |
| "Feed it its own (smaller) output" | **Recursive composition / recursive procedure** |
| "The solid doll in the middle" | **Base case** |
| "Open the next smaller doll" | **Recursive case** (smaller input, makes progress) |
| "Going down the elevator" | **Winding** |
| "Answers coming back up" | **Unwinding** |
| "Stack of waiting jobs" | **Evaluation stack / call stack** (LIFO) |
| "Nothing left to do after the call" | **Tail recursion** |
| "Print or log as it runs" | **Printing / tracing** (uses **side effects**) |
| "Work backwards from the win" | **Base-case-first design** |
| "Handle each situation differently" | **Case analysis** (the `if`) |

### Commented Python snippet - recursion, winding and unwinding, tail recursion, higher-order

```python
def factorial(n):
    if n == 0:                      # BASE CASE: simplest input, answer known
        return 1
    return n * factorial(n - 1)     # RECURSIVE CASE: smaller input (n-1) + COMBINE with n
                                    # NOT tail recursive: still must multiply after the call returns

def gcd_euclid(a, b):
    if a % b == 0:                  # BASE CASE (Euclid property 1)
        return b
    return gcd_euclid(b, a % b)     # tail call: the recursive result IS the final result

def fcompose(f, g):                 # HIGHER-ORDER: takes two procedures, returns a procedure
    return lambda x: g(f(x))        # inner f(x) is evaluated first

def find_maximum(f, low, high):     # higher-order AND recursive, with a case analysis
    if low == high:                 # case 1: a single value
        return f(low)
    return max(f(low), find_maximum(f, low + 1, high))   # case 2: combine with smaller range

inc = lambda x: x + 1
square = lambda x: x * x
print(factorial(5))                       # 120
print(gcd_euclid(150, 200))               # 50
print(fcompose(inc, square)(2))           # 9  (inc first, then square)
print(find_maximum(lambda x: x * (10 - x), 1, 20))   # 25

# Tracing (the unwinding is visible in the indentation):
def fact_trace(n, depth=0):
    print("  " * depth + f"fact({n})")                 # printing = side effect
    result = 1 if n == 0 else n * fact_trace(n - 1, depth + 1)
    print("  " * depth + f"-> {result}")
    return result
fact_trace(2)
```

---

## 3. What to remember

- **Problem** = inputs + desired property of output. **Algorithm** solves **all instances** and **always finishes**. **al-Khwarizmi (825)**; Babylonian square-root algorithm (3500+ years).
- **Divide-and-conquer** -> two forms: **composition** and **recursion**.
- **Composition** `(g (f x))`: inner first. **fcompose** returns a procedure. **Order of composition matters.**
- **Higher-order procedure** = takes or returns procedures.
- **Circular** (no progress / no base case) vs **recursive** (base case + smaller subproblem).
- **Recursive procedure skeleton:** `if base-case -> known answer, else combine(n, recursive(smaller))`.
- **Winding / unwinding.** **Stack** (LIFO) tracks waiting evaluations.
- **Factorial:** 0! = 1; n! = n x (n-1)!; 52! has 68 digits.
- **Find-maximum** (higher-order + recursion + bigger). **Euclid's gcd** (Elements, Book 7) - **tail recursive**.
- **Tail recursion:** no work after the recursive call -> no need to keep the stack.
- **Evaluation of recursive calls uses the same rules; `if` special form ends the "circularity".**
- **Evans' 4-step strategy:** be optimistic; find base case; use smaller version; combine.
- **Debugging:** understand intended behaviour -> experiment -> small changes; **side effect** = changes the state of a computation.
- **Unit One guide page:** recursion = **decomposition** (same-type smaller subproblems) + **pattern recognition** (recurring tasks) + **abstraction** (generalise so one method fits each subproblem) + **algorithm design**.

## 4. Exam pitfalls

- **Missing or wrong base case** (infinite recursion). Also: base case that the recursive step **never reaches** (e.g., base case 0 but input decreases by 2 from an odd number).
- **Recursive call that doesn't shrink the problem** -> circular.
- **Wrong order when tracing:** the innermost applications finish first; results return **outward**.
- **Describing recursion as "a loop."** It's a procedure defined in terms of a smaller version of itself, tracked on a stack.
- **Claiming factorial is tail recursive.** It isn't, because `*` waits for the result.
- **Writing `(f g x)` for composition** when you meant `(g (f x))`; or composing in the wrong order: `(fcompose inc square)` = inc *then* square.
- **Not combining** the recursive result (e.g., returning `(factorial (- n 1))` and forgetting `* n`).
- **Treating `if` as an ordinary procedure** in a trace.
- **Case analysis questions:** always list **all** cases and say what each returns.

## 5. Connections

- **Chapter 2** (`MoreDigits ::=> e | Number`) = a *recursive definition with a base case*; **stack** in RTNs = **stack** in recursive evaluation.
- **Chapter 3:** `define`, `lambda`, `if` + evaluation rules -> recursion needs nothing more. (Evans: these are enough for *every* computation.)
- **Section 1:** decomposition, pattern recognition, abstraction, algorithm design are *exactly* what recursion practises (the guide's Unit One page says so).
- **Section 4:** higher-order procedures + **procedure abstraction** and **control abstraction** (Zhang 2.2: Map, Filter, Reduce); **stack ADT** (LIFO) is the data structure behind the evaluation stack.
- **Unit 2:** *Efficiency of algorithms* (Ch 7) will analyse how the number of recursive calls grows (e.g., the `fibo` example) - recursion is where "orders of growth" start to matter; Ch 8 (sorting/searching) uses recursion heavily.

## 6. Study questions - ungraded practice

### Q1. "How do you use Scheme to define computing procedures?" -> see Chapter 3 notes (`02c_evans_ch3_programming.md`), Section 6.

### Q2. "How do you draw a parse tree for the Scheme expression?" -> see Chapter 3 notes, Section 2.4 and 6.

### Q3. "What is an advantage of defining a higher-order procedure in a problem-solving solution?"

**Answer structure:** (1) definition; (2) the advantage(s) with reasons; (3) example; (4) link to computational thinking; (5) conclusion.

**Model answer.**
A higher-order procedure is a procedure that takes other procedures as inputs or produces a procedure as its output. The main advantage is that it **captures a general pattern of problem solving once and lets the caller supply the specific behaviour**, so the same code can be reused for many problems, which reduces duplication and makes solutions more modular and easier to change.

For example, `fcompose` takes any two one-input procedures f and g and returns the procedure that applies f and then g: `(define fcompose (lambda (f g) (lambda (x) (g (f x)))))`. With it we can build `((fcompose inc square) 2)` = 9 or `((fcompose square inc) 2)` = 5 without writing a new composed procedure each time. Likewise `find-maximum` takes the function f as an input, so the same recursive search works for any function over any integer range.

This is computational thinking in practice: **pattern recognition** (seeing that many problems share the same shape), **abstraction** (hiding the particular operations behind parameters), and **decomposition** (building a solution from smaller procedures). In conclusion, higher-order procedures make solutions general, reusable and modular.

### Q4. "How do you use pseudocode to define a procedure?"

**Answer structure:** (1) say what pseudocode is (language-neutral, human-readable, structured, no strict syntax); (2) list the parts of a procedure definition (name, parameters, body, return); (3) show the control structure for decisions/repetition; (4) give an example; (5) mention translation into code.

**Model answer.**
Pseudocode is an informal, language-independent way of writing the steps of a procedure using structured English and programming-like keywords, so that the logic can be read by people and later translated into any programming language. To define a procedure in pseudocode, give it a **name**, list its **parameters** (inputs), write a **body** made of ordered statements using clear control structures (**if/else** for decisions, recursion or loops for repetition), and state what it **returns**.

For example, a procedure for the larger of two numbers:
```
PROCEDURE bigger(a, b)
    IF a > b THEN RETURN a
    ELSE RETURN b
END PROCEDURE
```
and a recursive one (the factorial):
```
PROCEDURE factorial(n)
    IF n = 0 THEN RETURN 1               // base case
    ELSE RETURN n * factorial(n - 1)     // recursive case
END PROCEDURE
```
This pseudocode maps directly onto Scheme: `(define (bigger a b) (if (> a b) a b))`. In conclusion, pseudocode defines a procedure's name, inputs, decisions and output precisely enough to be implemented while hiding language-specific syntax.

### Q5. "How do you define the recursive composition for the procedures?"

**Answer structure (this follows the study guide's three essential components):** definition -> (1) recursive definition, (2) base case, (3) combine results -> example -> contrast with circular composition -> conclusion.

**Model answer.**
Recursive composition is a problem-solving method in which a procedure's output for an input is built from the output of **the same procedure applied to a smaller instance of the problem**, and the results are combined. Its essential components are:

1. **Recursive definition.** Define the solution in terms of solutions to smaller instances of the same problem, each recursive application moving closer to the base case (for numbers, usually by subtracting 1). For factorial: n! = n x (n-1)!.
2. **Base case.** Specify the simplest instance that can be solved directly, with no further recursion (0! = 1). A test for the base case is the predicate of an `if` expression, and the consequent is the known answer.
3. **Combine the results.** Once the smaller subproblem is solved, combine its result with the current input to obtain the final answer (multiply by n).

```scheme
(define (factorial n)
  (if (= n 0) 1 (* n (factorial (- n 1)))))
```
This differs from **circular composition**, `(define f (lambda (n) (f n)))`, where the output is fed back into the procedure with no progress and no base case, so evaluation never finishes. Evaluation proceeds by winding down to the base case and unwinding the results, tracked on a stack.

In conclusion, recursive composition = recursive case + base case + combination, and it exemplifies decomposition, pattern recognition, abstraction and algorithm design.

## 7. Active-recall question

> **Trace and build.** (a) Write (in Scheme, Python or pseudocode) a recursive procedure `sum-to(n)` that adds 1 + 2 + ... + n, naming the base case and the recursive case. *(This is a different task from your assignment - it is just practice.)* (b) Show the winding and unwinding for `(sum-to 3)` in the same style as the `(factorial 2)` trace. (c) Is your procedure tail recursive? Explain in one sentence. (d) What would happen for `(sum-to -1)`, and why?
