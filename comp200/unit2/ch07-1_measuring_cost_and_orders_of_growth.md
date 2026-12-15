# Evans Ch. 7.1–7.2 — Measuring Cost & Orders of Growth (Big-O, Omega, Theta)

**Unit 2 · Source:** Evans, *Introduction to Computing*, Chapter 7 "Cost": intro, §7.1 Empirical Measurements, Exploration 7.1 "Multiplying Like Rabbits" (Fibonacci), §7.2 Orders of Growth (7.2.1 Big O, 7.2.2 Omega, 7.2.3 Theta), pp. 124–136.

---

## 1. Stage 1 — The plain-English mental model (no jargon)

### The question
"How long will this recipe take if I cook for 10 people? 100? 1,000,000?" Two cooks may both finish a 4-person dinner in an hour, yet one is hopeless at feeding a stadium. We care about **how effort grows as the job grows**.

### Why a stopwatch isn't enough
1. **Noisy.** Time the same job twice and you get different answers (other things were running, memory happened to be arranged differently).
2. **Won't tell you if it ever finishes.** If it's been running an hour, is it nearly done, or will it take a quintillion years? You can't tell by waiting.
3. **Only tells you about the one job you timed.** It doesn't tell you what happens for a bigger job.

So we want a way to **predict** growth without waiting.

### The rabbit story: same answer, wildly different effort
Number of rabbit pairs each month follows: each month's count = last month's + the month before that. Method A (obvious): to find month 60, ask "what was month 59?" and "what was month 58?" — and each of those asks two more questions, and so on. Huge duplication: you re-answer "what was month 58?" over and over. Method B: start from months 1 and 2 and **build up** (1, 1, 2, 3, 5, 8, …), writing each new answer once. Method A takes more than a trillion steps for month 60. Method B takes about 59. Same question, same answer, **absurdly different effort**.

### How to talk about growth without worrying about the details
Compare two growth patterns by asking **"as the job gets enormous, which one eventually wins?"** — ignoring constant tweaks (a faster phone, a slightly better recipe) and small fixed overheads (+12). Ask three questions of a pair of patterns:
- Does mine grow **no faster** than yours? (**Big-O**: ceiling)
- Does mine grow **no slower** than yours? (**Omega**: floor)
- Both? i.e., same rate? (**Theta**: sandwich/squeeze)

An everyday comparison: walking 5 km vs. flying 5 km. For short trips the airport hassle makes walking win. For long enough trips, flying always wins, *no matter how long the airport queue.* Growth-rate comparisons are about the "long enough trip."

---

## 2. Stage 2 — The academic translation

### Vocabulary Bridge

| Plain English | Formal term |
|---|---|
| "How effort grows as the job grows" | **Cost scaling**; the **order of growth** / **asymptotic behaviour** |
| "Time on a stopwatch" | **Empirical measurement**; Scheme `(time Expression)` |
| "Time the processor really worked" | **CPU time** |
| "Wall-clock time" | **Real time** (≥ CPU time because other processes run) |
| "Time cleaning up unused memory" | **GC time** (garbage collection) |
| "Recompute the same sub-answer again and again" | **Redundant computation** (naïve recursion) |
| "Build up from the base case, write each answer once" | **Dynamic programming** (Evans's use) |
| "Ceiling on growth" | **Big O**, O(f) — functions that grow **no faster** than f |
| "Floor on growth" | **Omega**, Ω(f) — grow **no slower** than f |
| "Same rate" | **Theta**, Θ(f) = O(f) ∩ Ω(f) |
| "Long enough trip" | **n ≥ n₀** (threshold) |
| "Constant-factor wiggle room" | **c** (positive constant multiplier) |
| "Ignore the +12 and the ×3" | Constants & lower-order terms are **absorbed**/**dominated** |

### 7.1 Empirical measurements
- Cost can be **time** (most common), **memory**, **energy** — and indirectly **money**.
- `(time Expression)` is a **special form** (so the expression isn't evaluated before timing starts) that prints **cpu time**, **real time**, **gc time** (ms).
- Example from the book: pegboard solve ≈ 141,797 ms CPU ≈ **2.5 minutes** (real 152,063 ms; gc 765 ms).
- Two identical expressions gave **531 ms vs 609 ms** → "it is dangerous to draw conclusions about which procedure is faster based on a few timings."
- **Three limitations** (memorise): (1) results vary run to run; (2) you can only measure if it **finishes**; (3) one timing says nothing about how time **scales with input size**.
- Von Neumann quote: *"There's no sense in being precise when you don't even know what you're talking about."*

### Exploration 7.1 — Fibonacci (the central example)
Definition: Fibonacci(1)=1, Fibonacci(2)=1, Fibonacci(n)=Fibonacci(n−1)+Fibonacci(n−2) for n>2 → 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, …
- Filius **Bonacci** (12th c.), *Liber Abbaci*; introduced Hindu-Arabic numerals to Europe. (The sequence was probably already known to Indian mathematicians.)
- **fibo** (naïve recursion) – `(fibo 30)` ≈ 2 s; `(fibo 60)` "hangs". Terminates, but with tremendous duplicated work. Evans's count: the number of applications of fibo is itself ~ a Fibonacci number — about **2.5 trillion** for `(fibo 60)`.
- **fast-fibo** – keeps the previous two values (a, b) and a counter (`left`); just **59** applications of `fibo-iter` for n=60. Result: **1,548,008,755,920** rabbit pairs (>1.5 trillion).
- This is "dynamic programming" in Evans's usage: *build up from the base case* instead of breaking the problem into slightly smaller copies of itself.

> **Verification note (I ran the code):** the naïve version makes exactly **2·Fib(n) − 1** calls (e.g. fibo(10) → 109 calls, fibo(20) → 13,529, fibo(25) → 150,049). Evans's text says "the 61st Fibonacci number" which is the right *order of magnitude* (trillions) but a loose count. **What matters for exams:** the naïve call count grows as **Θ(φⁿ) where φ ≈ 1.618 (the golden ratio)**, i.e. exponentially in n.

```python
calls = 0
def fibo(n):                      # naive recursion: two recursive calls, lots of repeated work
    global calls; calls += 1
    return 1 if n in (1, 2) else fibo(n-1) + fibo(n-2)

def fast_fibo(n):                 # "build up from the base cases" (dynamic programming)
    a, b = 1, 1                   # Fibonacci(1), Fibonacci(2)
    for _ in range(n - 2):        # n-2 steps -> grows LINEARLY with n
        a, b = b, a + b
    return b

calls = 0; print(fibo(25), calls)     # 75025 150049   (calls ~ 2*Fib(25)-1)
print(fast_fibo(60))                  # 1548008755920  (instant)
```

### 7.2 Orders of growth — the three tools
Each takes a **function** and returns a **set of functions**.

| Notation | Pronounced | Meaning | Inequality in the definition |
|---|---|---|---|
| **O(f)** | big-oh | grow **no faster** than f | g(n) ≤ c·f(n) |
| **Ω(f)** | omega | grow **no slower** than f | g(n) ≥ c·f(n) |
| **Θ(f)** | theta | grow **as fast as** f | c₁·f(n) ≥ g(n) ≥ c₂·f(n) |

#### Formal definitions (learn exactly)
- **g ∈ O(f)** ⇔ there **exist positive constants c and n₀** such that **for all n ≥ n₀, g(n) ≤ c·f(n).**
- **g ∈ Ω(f)** ⇔ there exist positive constants c and n₀ such that for all n ≥ n₀, **g(n) ≥ c·f(n).**
- **g ∈ Θ(f)** ⇔ there exist positive constants c₁, c₂ and n₀ such that for all n ≥ n₀, **c₁·f(n) ≥ g(n) ≥ c₂·f(n)**. Equivalent: g ∈ O(f) **and** g ∈ Ω(f). (Evans: *"Θ(f) is the intersection of O(f) and Ω(f)"* — the ring in Figure 7.2.)

#### How to *prove* membership (the structure examiners reward)
**To show g ∈ O(f):** *choose* c and n₀, then show g(n) ≤ c·f(n) for all n ≥ n₀. (Any valid pair works; larger values also work.)
**To show g ∉ O(f):** the **adversary game** — "whatever c and n₀ the opponent picks, I can then pick an n ≥ n₀ with g(n) > c·f(n)." The **n is chosen after c and n₀**.

Worked examples from the text, restated:
| Claim | Choice | Reasoning |
|---|---|---|
| n−7 ∈ O(n+12) | c=1, n₀=1 | n−7 ≤ n+12 always |
| n+12 ∈ O(n−7) | c=2, n₀=26 | n+12 ≤ 2n−14 ⇔ n ≥ 26 |
| 2n ∈ O(3n) and 3n ∈ O(2n) | c=1; c=2 (n₀=1) | same growth rate |
| n ∈ O(n²) | c=1, n₀=1 | n ≤ n² for n ≥ 1 |
| n² ∉ O(n) | — | for any c choose n > c, then n² > cn |
| n ∈ O(Fibonacci(n)) but Fibonacci(n) ∉ O(n) | c=1, n₀=3 | Fib(n+2) > 2·Fib(n): **grows multiplicatively** (at least ×√2 per +1; truly ×φ ≈ 1.618) |

#### My own fresh examples (practise the *technique*)
- **3n + 5 ∈ O(n):** pick c = 4, n₀ = 5. Then 3n+5 ≤ 4n ⇔ 5 ≤ n ✔.
- **n² + 10n ∈ Θ(n²):** upper: n²+10n ≤ 11n² for n ≥ 1 (since 10n ≤ 10n²) → c₁=11. Lower: n²+10n ≥ 1·n² → c₂=1. n₀=1 ✔.
- **n³ ∉ O(n²):** given any c, n₀, pick n > max(c, n₀). Then n³ = n·n² > c·n² ✔.

#### Key properties
- **Constants and lower-order terms don't matter:** Θ(an + k) ≡ Θ(n) for a>0. Generalised: Θ(a₀ + a₁n + … + a_k n^k) ≡ **Θ(n^k)** — *only the highest power matters.* Also holds for O and Ω.
- If g ∈ Θ(f), then **Θ(f) and Θ(g) are the same set.**
- **Θ is the most informative**; it pins down the rate. Knowing only O or only Ω gives half the story.
- Plot lesson (Figure 7.3): at small n, n² can beat Fibonacci(n); for larger n, Fibonacci(n) dwarfs everything. **Asymptotic = behaviour as n → ∞.**

---

## 3. What to remember (must-know list)

- **Three cost measures:** time, memory, energy (→ money).
- **`time` prints:** cpu time, real time, gc time. **Garbage collection** reclaims memory that will never be used again.
- **Three limits of empirical timing** (variance; must finish; no scaling insight).
- **Fibonacci**: naïve = exponential duplication; **fast-fibo** = linear (≈ n applications). Value for 60 months: **1,548,008,755,920**.
- **Formal definitions** of O, Ω, Θ (with c, n₀, "for all n ≥ n₀").
- **Θ(f) = O(f) ∩ Ω(f).**
- **Constants and lower-order terms vanish; highest power rules.**
- Proof recipes: **choose c and n₀** (membership); **adversary game** (non-membership).
- **Fibonacci(n) ∉ O(n)** because Fib(n+2) > 2·Fib(n) (multiplicative growth, ratio → golden ratio φ=(1+√5)/2≈1.618).
- Asymptotic results must be **interpreted cautiously**: constants are hidden (see Ch. 7.5).

## 4. Exam pitfalls

- **Pitfall 1: "Big-O means the exact running time."** No: it is an **upper bound on growth rate** (a *set* of functions). It says nothing about the exact value.
- **Pitfall 2: Writing g = O(f) as if it's equality.** Evans treats O(f) as a **set**; say "g **is in** O(f)".
- **Pitfall 3: Using "Big-O" to mean "tight."** The *tight* bound is **Θ**. n ∈ O(n²) is true but not tight.
- **Pitfall 4: Choosing n before c in non-membership proofs.** Order matters: **opponent picks c and n₀; you pick n.**
- **Pitfall 5: Forgetting the "for ALL n ≥ n₀".** One n where it works proves nothing.
- **Pitfall 6: Thinking a smaller order always means faster in practice.** For small inputs, a Θ(n²) procedure can beat a Θ(n) one because constants are hidden.
- **Pitfall 7: Using timing to *prove* anything.** Timing is evidence; analysis is argument.
- **Pitfall 8: Saying fibo "never finishes."** It **does** terminate (recursion shrinks toward base case) — it's just astronomically slow.

## 5. Connections to other sections

- **6.3** — "step" (Turing machine) underpins what we count; **7.3** makes that explicit.
- **7.3–7.4** — apply O/Ω/Θ to procedures, and meet the standard growth classes.
- **8.1–8.2** — the quest to move from Θ(n²) sorting to Θ(n log n) and from Θ(n) searching to Θ(log n).
- **Unit 1 §3 (recursion)** — Fibonacci is a recursion example; here we learn its *cost*.
- **Unit 3/4** — efficiency considerations in language implementations, databases, and AI at scale.
- **Reading 1 (Zhang) §1.2** — "Algorithms and Data Structures … optimising computation" — same idea in other words.

## 6. Practice questions (ungraded)

> Not from the official study guide (not uploaded) and not assignment/exam questions. My own practice material.

### Model-answer structure for "define & explain a concept (e.g. Big-O)" questions
1. **Definition** (formal, with symbols).
2. **Components/intuition** (what each symbol means; sets vs. numbers).
3. **Example** (a proof or numeric illustration).
4. **Conclusion / why it matters** (link to algorithm comparison).

### Q1. Explain why measuring running time with a stopwatch (e.g. the `time` special form) is not enough to compare algorithms.

**Model answer.**
*Definition.* Empirical measurement runs a procedure and records the elapsed time (CPU, real and GC time).
*Components.*
1. **Variability** — the same expression gave 531 ms and 609 ms because of unrelated factors such as where data sits in memory; a few timings are misleading.
2. **Non-termination ambiguity** — if it hasn't finished, we can't tell whether it needs 61 minutes or a quintillion years.
3. **No scaling information** — one timing says nothing about how the time changes for bigger inputs, which is what we need to choose the best procedure.
*Conclusion.* We need analytical tools (orders of growth) that predict how cost scales with input size, independent of machine details.

### Q2. State the formal definition of g ∈ O(f) and use it to show 3n + 5 ∈ O(n).

**Model answer.**
*Definition.* g ∈ O(f) iff there exist positive constants c and n₀ such that for all n ≥ n₀, g(n) ≤ c·f(n).
*Proof.* Choose c = 4, n₀ = 5. For n ≥ 5, 5 ≤ n so 3n + 5 ≤ 3n + n = 4n = c·n. ∎
*Conclusion.* 3n+5 grows no faster than n; the constants 3 and 5 are hidden by the notation.

### Q3. Compare O, Ω and Θ.

**Model answer.** O(f): set of functions growing **no faster** than f (upper bound, g ≤ c f). Ω(f): **no slower** (lower bound, g ≥ c f). Θ(f): **same rate** = O(f) ∩ Ω(f), i.e. c₁f ≥ g ≥ c₂f. Example: n ∈ O(n²) and n² ∈ Ω(n) but n ∉ Θ(n²); n²+10n ∈ Θ(n²). Θ is most informative, so we aim to give Θ bounds.

### Q4. Why does fibo(60) not finish while fast-fibo(60) finishes instantly, though both give the same answer?

**Model answer.** fibo recomputes the same sub-problems (fibo 58 twice, fibo 57 three times …) so the number of applications is itself Fibonacci-sized: exponential, Θ(φⁿ). fast-fibo builds up from the base cases once, using about n applications: linear. Same output, drastically different cost.

## 7. Active-recall question

**Prove or disprove (use the c, n₀ definition, and say which player picks which value): "4n² + 3n ∈ Θ(n²)."**
