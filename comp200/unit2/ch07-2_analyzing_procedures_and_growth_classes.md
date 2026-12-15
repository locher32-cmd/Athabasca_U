# Evans Ch. 7.3–7.5 — Analyzing Procedures & the Growth Classes

**Unit 2 · Source:** Evans, *Introduction to Computing*, §7.3 Analyzing Procedures (input size, running time, worst case), §7.4 Growth Rates (constant, linear, quadratic, exponential, faster-than-exponential, non-terminating), Examples 7.4–7.10, §7.5 Summary (pp. 136–150).

---

## 1. Stage 1 — The plain-English mental model (no jargon)

### Step 1: agree on what "size of the job" means
For a shopping task, the job's size is the **length of the shopping list**, not the price of the items. For a number, the "size" is **how many digits it takes to write down**, not how big the number is. (A billion has 10 digits; the *digit count* is what costs you when you add, not the billion itself.)

### Step 2: agree on what "a unit of work" means
Say each tiny action (look at one thing, write one thing, move on) is one **step**. It doesn't matter exactly how long a step takes. We only care that the time for one step **doesn't depend on how big the job is**.

### Step 3: always plan for the worst day
If you're looking for the first positive number in a list, sometimes it's the first item (instant). Sometimes none are positive and you must check every single one. We usually quote the **worst day**: "never worse than this."

### Step 4: count "how many times do I repeat, and how much work per repeat?"
That's usually all you need: **(number of repeats) × (work per repeat).**

### The classic growth families, as everyday pictures
- **Flat (constant):** "grab the top book from the pile." Pile size doesn't matter.
- **Straight line (linear):** "read every page once." Double the book, double the time.
- **Squared (quadratic):** "compare every person with every other person in a room (handshakes)." Double the people, ~4× the handshakes.
- **Doubling (exponential):** "every new topping on a pizza doubles the number of possible pizzas." Add *one* more item, work **doubles**. Soon impossible.
- **Never-ending:** "a recipe whose last step says 'go back to step 1'."

### The big warning
"Better family" wins **in the long run**. For small jobs, a "worse" family with tiny hidden overhead can beat a "better" family with big hidden overhead.

---

## 2. Stage 2 — The academic translation

### Vocabulary Bridge

| Plain English | Formal term |
|---|---|
| "Size of the job" | **Input size** — number of symbols needed on a TM tape (not the magnitude) |
| "A unit of work" | **Step** — ideally one **Turing Machine step**; in practice one **evaluation rule** application |
| "The worst day" | **Worst-case input** / **worst-case running time** |
| "A typical day" | **Average-case** analysis |
| "Number of repeats × work per repeat" | Recursion analysis: **(# recursive applications) × (work per application, excluding the recursive call)** |
| "Function that says how much work for input size n" | **Max-Steps_Proc: Number → Number** |
| "Flat" | **Constant time**, **O(1)** |
| "Straight line" | **Linear**, **Θ(n)** |
| "Squared" | **Quadratic**, **Θ(n²)** |
| "Doubling" | **Exponential**, **Θ(2ⁿ)** (or wⁿ) |
| "Goes on forever" | **Non-terminating** |
| "Ignore fixed overhead" | **Constants hidden** inside O/Ω/Θ |

### 7.3.1 Input size (Evans's rules)
Measured as **the number of symbols to write the input on a Turing Machine tape.** The alphabet size doesn't matter (changes size by a constant factor, hidden inside Θ).
| Input type | Size |
|---|---|
| **Boolean** | **fixed** (constant) |
| **Number of magnitude n** | **log n** symbols: log₁₀ n decimal digits or log₂ n bits (log base is irrelevant — constant factor) |
| **List of n constant-size elements** | **Θ(n)** |
| **List of n lists of n elements** | **Θ(n²)** |

*Consequence:* the **magnitude** of a number is **exponential in its size** (b bits can represent values up to 2ᵇ−1). That's why `find-factor` looks linear in n but is *exponential in the input size*.

### 7.3.2 Running time
Two desired properties: **(1) robust against quirks of one machine/execution; (2) informative over a wide range of inputs.** We count steps. Precise step = one TM step (read symbol, write symbol, change state, move one square). More practical: count **applications of evaluation rules**, which "could be simulated with a constant number of TM steps." Evaluating an application = **1 unit for the application rule + all the work to evaluate subexpressions.**

### 7.3.3 Worst case vs average case
Example: `list-first-pos` returns the first positive number of a list. Best: first element positive. Worst: none positive → test all n elements. **Default to worst case** (safe, pessimistic; maximum running time). Use **average case** when a helper's worst case would grossly overestimate the main procedure — Evans's example: `+` inside `list-length`.

### 7.4 The general method
1. Choose the input-size variable(s) (n_p for first list, n_q for second…).
2. Write a **recurrence** (e.g., Max-Steps(n) = C + Max-Steps(n−1), base Max-Steps(0) = C₀).
3. Solve it, or shortcut: **(number of recursive calls) × (constant work per call).**
4. Express as Θ(...) — Θ is preferred because it says more than O or Ω alone.

### Growth classes with Evans's examples

#### Constant — O(1)
Procedure can only look at a **fixed-size part** of the input. Examples: **car, cdr, cons, null?, pair?**. (By convention write **O(1)** not Θ(1).)

#### Linear — Θ(n)
Doubling input ≈ doubles time.
- **Elementary-school addition** of d-digit numbers (constant work per digit).
- **Example 7.4: list-append** — Θ(n_p), n_p = length of the **first** list (second list's size doesn't matter). Recurrence C + Max(n_p−1) → (n_p−1)C + C₀.
- **Example 7.5: list-length** — Θ(n). Subtle point: `(+ 1 …)` is **constant time on average** (not worst case!). Adding 1 to a b-bit binary number examines on average **fewer than 2 bits** (1 + ½ + ¼ + … < 2). Worst case is `99999 + 1` style carries (all digits change).
- **Example 7.6: list-get-element** — Θ(s_p), s_p = length of the **list** (not the index n; once n exceeds the list length it errors). `=` and `−` against a constant are constant time.
- **Odometer** idea: counting up by one changes most digits rarely.

#### Quadratic — Θ(n²)
Doubling input ≈ **quadruples** time. "Go through all elements once *for every* element."
- **Example 7.7: list-reverse** — n recursive calls, each calls `list-append` on lists of length (n−1), (n−2), …, 0; average ≈ n/2 → n·Θ(n) = **Θ(n²)**.
- **Example 7.8: elementary-school multiplication** — n² digit products + n² digit additions → **Θ(n²)**. Faster known: **Karatsuba (1960)**: Θ(n^{log₂3}), log₂3 < 1.585; **Fürer (2007)** even faster; unknown if fastest.

#### Exponential — Θ(2ⁿ) (or wⁿ)
Input size +1 → time × constant factor (w). "Not feasible for large inputs." Many important problems have best-known algorithms exponential: **best route between locations, the pegboard puzzle, generalised Sudoku/Minesweeper, factoring.** Evans: whether faster algorithms exist for these "is the most important open problem in computer science" (the P vs NP idea; footnote: pegboard is **NP-complete**).
- **Example 7.9: find-factor** — tries every number up to n; n's magnitude is Θ(2^b) for b bits → running time **Ω(2^b)**. Security of **RSA** depends on factoring being hard (movie *Sneakers*).
- **Example 7.10: list-powerset** — power set of a set S has **2^|S|** subsets; each +1 element doubles the output, so **Θ(2ⁿ)**. *Lower bound reasoning:* a TM writes at most one square per step, so **output size is a lower bound on running time**; no faster than exponential is possible here.

#### Faster than exponential
`fibo` (naïve) is Θ(φⁿ) in the *magnitude* n; since n can be as large as 2^b for b input bits, it is **Θ(φ^(2^b))** in input size — hence "still waiting for (fibo 60)."

#### Non-terminating
`(define (run-forever) (run-forever))` — no progress toward base case; running time effectively infinite. Everything else in the section is an **algorithm** = guaranteed to finish eventually (cf. Turing's definition).

### Growth comparison table (my numbers, computed)

| n | log₂ n | n log₂ n | n² | 2ⁿ |
|---|---|---|---|---|
| 10 | 3.3 | 33 | 100 | 1,024 |
| 100 | 6.6 | 664 | 10,000 | ≈ 1.3×10³⁰ |
| 1,000 | 10 | ≈ 10,000 | 1,000,000 | astronomically large |
| 1,000,000 | ≈ 20 | ≈ 20 million | 10¹² | impossible |

**Doubling test (rules of thumb):** O(1): same · Θ(n): ×2 · Θ(n²): ×4 · Θ(2ⁿ): *adding one* to n doubles the time.

### Python demonstration (verified)
```python
steps = 0
def append(p, q):                       # Θ(len(p)): one step per element of the FIRST list
    global steps; steps += 1
    return q if not p else [p[0]] + append(p[1:], q)

def reverse(p):                         # calls append on a shrinking list each time -> Θ(n²)
    global steps; steps += 1
    return [] if not p else append(reverse(p[1:]), [p[0]])

for n in (10, 20, 40, 80):
    steps = 0; reverse(list(range(n)))
    print(n, steps)    # 66, 231, 861, 3321  -> about x4 each time n doubles: quadratic
```

### 7.5 Summary (Evans)
- Constant: touches a **fixed amount**.
- Linear Θ(n): + fixed amount per +1 input.
- Quadratic Θ(n²): **doubling input quadruples time.**
- Exponential Θ(2ⁿ): **+1 input doubles time**; only small inputs feasible.
- **Caution:** for large enough inputs Θ(n) always beats Θ(n²), but at a *particular* size the Θ(n²) procedure may be faster; hidden constants matter.

---

## 3. What to remember (must-know list)

- **Input size** = symbols on the tape: numbers → **log n**; lists → **number of elements**; Booleans → constant.
- **Running time** = **number of steps** (1 TM step, or one evaluation-rule application assuming constant time).
- **Default = worst case**; average case used when helper worst case overestimates.
- **Max-Steps_Proc(n)** notation; prefer **Θ**.
- **Shortcut:** (#calls) × (work per call).
- **Constant time:** car, cdr, cons, null?, pair? (all O(1)).
- **Linear:** list-append (first list), list-length, list-get-element, elementary addition.
- **Quadratic:** list-reverse, elementary multiplication (Karatsuba 1960 Θ(n^1.585); Fürer 2007).
- **Exponential:** find-factor (Ω(2^b)), list-powerset (Θ(2ⁿ)), pegboard, route-finding, Sudoku (best known). **RSA relies on factoring being hard.**
- **Output size is a lower bound** on running time.
- **Adding 1 is O(1) on average** (< 2 bits examined on average), though worst case is linear.
- **Doubling rules** (×2, ×4; +1 → ×2).
- **Θ(n²−n) ≡ Θ(n²)**; **Θ(c(n+1)) ≡ Θ(n)**.

## 4. Exam pitfalls

- **Pitfall 1: Measuring a number's size by its value.** Size is **log** of the value. This one error causes wrong answers on `find-factor` and `factorial`-type questions.
- **Pitfall 2: Using the wrong input for the size.** In `list-append`, only the **first** list matters. In `list-get-element` the **list length** matters, not the index value.
- **Pitfall 3: Forgetting to analyse the helper procedure** inside each recursive call (e.g. `+`, `list-append` inside `list-reverse`).
- **Pitfall 4: Multiplying instead of summing correctly.** For reverse: n calls × **average** Θ(n) = Θ(n²) — not n × n×n.
- **Pitfall 5: Treating worst case as the only case.** Say what input gives the worst/best case.
- **Pitfall 6: Saying linear when the loop touches every pair.** Nested/pairwise ⇒ quadratic.
- **Pitfall 7: Believing exponential = just "very big polynomial."** Exponential means **the input size is in the exponent**.
- **Pitfall 8: Forgetting constants vanish:** don't write Θ(3n+7); write **Θ(n)**.
- **Pitfall 9: Claiming the powerset can be built faster with a cleverer algorithm.** Output is exponential-size ⇒ any algorithm is at least exponential.

## 5. Connections to other sections

- **7.1–7.2** — supplies the O/Ω/Θ machinery used here.
- **6.2** — elementary addition algorithm ⇒ addition cost.
- **6.3** — TM defines "step" and "input size."
- **Ch. 5 (lists)** — the list procedures analysed here (`list-append`, `list-reverse`, `list-length`) come from Unit 1's reading.
- **8.1** — selection (Θ(n²)), insertion (Θ(n²)), then tree sort/quicksort Θ(n log n) expected.
- **8.2** — linear search Θ(n) vs binary search Θ(log n).
- **Ch. 12** — "non-terminating" vs algorithm; limits of computation.
- **Unit 4 — Information security** — RSA/factoring hardness underpins public-key encryption (Reading 3).

## 6. Practice questions (ungraded)

> Not from the official guide (not uploaded), not graded/assigned work. Method practice only.

### Model-answer structure for "analyse the running time of a procedure" questions
1. **State the input-size variable(s)** and what an input of that size is.
2. **Identify the worst-case (and best-case) input.**
3. **Count recursive applications** in terms of n.
4. **Count work per application** (excluding the recursive call) — justify each piece as constant/linear.
5. **Combine** (product or sum) and **simplify** to Θ.
6. **State the conclusion in words** ("doubling the list roughly …").

### Q1. Define "worst-case input" and explain why computer scientists usually analyse it.

**Model answer.** *Definition.* For a given input size, the worst-case input is the one that makes the procedure do the most work. *Reasons.* (1) It gives a **guaranteed maximum** running time without assuming anything about inputs; (2) a procedure can run quickly on easy inputs (e.g. `list-first-pos` when the first element is positive) but we cannot rely on that; (3) average case requires knowing an input distribution. *Exception.* average-case is used for helpers like `+` in `list-length` to avoid overestimating. *Conclusion.* Worst case is the safe, standard measure.

### Q2 (new worked example — not from the book). Analyse `list-last`, which returns the last element of a non-empty list by calling itself on the `cdr` until one element is left.
*Input size:* n = list length. *Worst/best:* every input of length n takes the same work. *Recursive applications:* n (each `cdr` shortens by 1). *Work per application:* `null?`, `cdr`, comparison with 1 element — all constant. *Total:* n × constant = **Θ(n)**, linear: doubling the list doubles the work.

### Q3. Explain why list-reverse is quadratic.

**Model answer.** list-reverse makes **n** recursive applications; each calls **list-append** whose cost is **Θ(m)** where m is the length of its **first** input; those lengths are n−1, n−2, …, 0 so the average is ≈ n/2 ∈ Θ(n). Total: n · Θ(n) = **Θ(n²)**. Experiment (my Python run): n = 10, 20, 40, 80 gave 66, 231, 861, 3321 steps — each doubling of n ≈ quadruples the cost.

### Q4. Why is the running time of `find-factor` exponential even though its recursion only counts up to n?

**Model answer.** The size of the input is the number of bits b, but the value n can be as large as 2^b, and in the worst case (n prime) the procedure makes up to n recursive calls ⇒ Θ(2^b) calls, each at least linear in b. So running time is **Ω(2^b)**: exponential in the input *size*. This is why RSA relies on factoring being hard.

## 7. Active-recall question

**Procedure P takes 2 seconds on a list of 1,000 elements. Predict how long it will take on 4,000 elements if P is (a) Θ(n), (b) Θ(n²). Then explain in one sentence why those predictions might still be wrong in practice.** (Hint: think about what the notation hides.)
