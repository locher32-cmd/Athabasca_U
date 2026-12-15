# COMP 200 (Rev. 9) — Unit 2 Study Notes

Notes for **Unit 2: Computing and Problem-Solving Procedures** (Modelling Computing and Abstract Machines; Efficiency of Algorithms; Sorting and Searching), written for someone who finds note-taking hard and needs to know **exactly what to remember**.

## Read in this order

| # | File | Evans chapter / pages | Topic |
|---|---|---|---|
| 1 | [ch06-1_history_of_computing_machines.md](ch06-1_history_of_computing_machines.md) | Ch. 6 intro, §6.1 (pp. 105–108) | Pebbles → Pascal → Babbage → Ada → stored programs |
| 2 | [ch06-2_mechanizing_logic.md](ch06-2_mechanizing_logic.md) | §6.2 (pp. 108–116) | AND/OR/NOT/NAND, digital abstraction, binary addition |
| 3 | [ch06-3_modeling_computing_turing_machines.md](ch06-3_modeling_computing_turing_machines.md) | §6.3–6.4 (pp. 116–123) | Turing Machine, balanced-parentheses example, Alan Turing profile |
| 4 | [ch07-1_measuring_cost_and_orders_of_growth.md](ch07-1_measuring_cost_and_orders_of_growth.md) | §7.1–7.2 (pp. 124–136) | Timing, Fibonacci, Big-O / Omega / Theta |
| 5 | [ch07-2_analyzing_procedures_and_growth_classes.md](ch07-2_analyzing_procedures_and_growth_classes.md) | §7.3–7.5 (pp. 136–150) | Input size, worst case, constant/linear/quadratic/exponential |
| 6 | [ch08-1_sorting.md](ch08-1_sorting.md) | §8.1 (pp. 153–167) | Best-first, insertion, tree sort, quicksort |
| 7 | [ch08-2_searching.md](ch08-2_searching.md) | §8.2–8.3 (pp. 167–178) | Linear, binary, indexed search; web crawling & ranking |

Every file has the same seven parts:
1. **Stage 1** — plain-English mental model (no jargon)
2. **Stage 2** — academic translation + **Vocabulary Bridge** + short commented Python (all run and checked)
3. **What to remember** — the must-know list
4. **Exam pitfalls**
5. **Connections** to other sections
6. **Practice questions** with a *model-answer structure* and a model answer (**ungraded practice only**)
7. **One active-recall question** for you to answer yourself

## Important notes on sources (please read)

- **Unit 2 study guide HTML files are NOT in the uploads.** The uploaded course folder (`Content/03_StudyGuide/`) only contains **Unit 01**, and its `Table of Contents.html` lists only Unit 1. So I could **not** see the official Unit 2 section objectives, required-reading list or official study questions.
- **How I chose the chapters:** the project roadmap puts *Modelling Computing and Abstract Machines*, *Efficiency of Algorithms* and *Sorting and Searching* in Unit 2, which lines up with Evans **Chapters 6 (Machines), 7 (Cost) and 8 (Sorting and Searching)**. Unit 1's guide used Chapters 1–5, so this follows on. **Please confirm** against your real Unit 2 guide.
- **Practice questions:** because the official study questions are missing, the questions in each file are **mine** (clearly labelled), written on the same topics. Upload the Unit 2 guide HTML files and I will add the official questions with model answers.
- **Zhang readings:** `Reading 1` (Intro to CS; Data & Abstraction) is Unit 1. `Reading 2` (Programming Paradigms) looks like **Unit 3**. `Reading 3` (Virtual Machines, Networks, Applications) is **Unit 4**. None of the three uploaded Zhang readings is obviously assigned to Unit 2. If Unit 2 assigns a Zhang reading, **it is missing from the uploads**.
- **Oddity:** the Unit 1 file named "Section 3 - The Efficiency of Algorithms.html" actually contains *Recursive Problem-Solving and Decomposition*. It looks mis-named; the "Efficiency of Algorithms" content is Evans Ch. 7 (these notes).
- **Errata:** the uploaded Evans errata PDF was checked; the one relevant to Unit 2 is the Ch. 6 adder-bit correction (r0 = xor), noted in the 6.2 file.

## Academic integrity

These notes explain concepts and use **new** worked examples. They do **not** answer Evans's end-of-section exercises (e.g. 6.1, 6.4, 6.10, 7.x, 8.x) or any graded assignment/quiz/exam item. Treat the practice answers as *models of structure*, then write your own answers.

---

## Unit 2 on one page (cheat sheet)

**Machines (Ch. 6)**
- Computer = input → mechanical procedure → output. Programmable = inputs control **operations**, not just values. Stored program = program lives in memory like data (theory: Turing 1930s; first built: Manchester 1948).
- Babbage (Difference Engine 1822, Analytical Engine 1833–44; never finished), Ada Lovelace = first programmer (Bernoulli numbers).
- Boolean logic (Boole, 1854). Digital abstraction = threshold → 2 values. **NAND is universal**: not A = nand A A; and = not(nand); or = nand(not A, not B). Addition: r_k = xor(xor(a,b),c); carry = any two of a, b, c.
- **Turing Machine** (1936): infinite tape, head (read/write/move L-R/halt), finite states, rules (state, symbol) → (write, move, state). Universal; model for counting steps.

**Cost (Ch. 7)**
- Timing is noisy, needs termination, says nothing about scaling → use **orders of growth**.
- **O** = no faster (g ≤ c·f), **Ω** = no slower (g ≥ c·f), **Θ** = same rate; all "for n ≥ n₀, exist c". Constants and lower terms vanish.
- Input size = tape symbols (number → log n; list → n). Count **steps**; use **worst case**.
- Constant (car, cdr, cons) · Linear (append, length, get-element) · Quadratic (reverse, school multiplication) · Exponential (powerset, factoring, naïve fibo) · Doubling rules: ×2, ×4, +1→×2.

**Sorting & Searching (Ch. 8)**
- Best-first Θ(n²) · Insertion Θ(n²) · Tree sort / Quicksort **expected Θ(n log n), worst Θ(n²)** · No general sort beats Θ(n log n).
- Sorted binary tree: depth d holds ≤ 2^(d+1) − 1 nodes; balanced ⇒ depth ≈ log₂ n.
- Search: linear Θ(n) · binary Θ(log n) (sorted + balanced) · indexed Θ(log d) after a one-time index build.
- Web search = crawler + index + ranking (R(u) = Σ R(v)/L(v), solved by relaxation).
