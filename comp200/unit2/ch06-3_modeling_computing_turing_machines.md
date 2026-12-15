# Evans Ch. 6.3–6.4 — Modeling Computing: The Turing Machine

**Unit 2 · Source:** Evans, *Introduction to Computing*, §6.3 (pp. 116–123), Example 6.1 "Balancing Parentheses", Profile: Alan Turing, §6.4 Summary.
**Also relates to:** the Unit 1 §2 study question "What are the properties used to measure the power of a computing machine?" (Evans §1.2).

---

## 1. Stage 1 — The plain-English mental model (no jargon)

### The goal
We want the **simplest possible imaginary machine** that can still do *anything* any computer can do. Why? Because later (Ch. 7) we want to count how many "steps" a procedure takes, and we need an agreed, universal definition of a step.

### Build it from a human with a pencil
Picture a person doing long arithmetic on **graph paper** with:
- a **very long strip of paper** divided into squares, one symbol per square;
- a **finger** pointing at one square at a time;
- a small **mood** (what they're currently "up to"), like "hunting for a closing bracket" or "double-checking."
- a **rule book** that says: *"If you're in this mood and see this symbol, then (1) write this symbol, (2) move one square left or right (or stop), and (3) switch to that mood."*

That is the whole machine. Nothing else.

### Why a strip of paper is enough
- **Input** can always be turned into a string of symbols (keyboard keys, mouse movements, pictures, sound can all be written as numbers → bits). If time matters, add a **timestamp** to each event.
- **Output** is also just symbols. We ignore the physical effect (the picture on screen); only the *information* matters.
- **Scratch paper** is the same strip. So one strip does input, working space and output: start with the input written on it; at the end, what's written is the answer.

### Why the "moods" must be limited
Two reasons: (1) you have to write the rule book, and you can't write rules for infinitely many moods; (2) Turing's argument: a human can only keep a *limited* amount in their head at once. But the **paper is unlimited** — a human can always grab more paper.

### A worked mini-story: checking brackets
Problem: are the brackets in `(()(()))()` matched?
Strategy a person would use: scan right until you find a `)`. Cross it out. Walk left until you find a `(`. Cross that out too (they're a pair). Repeat. At the end, if everything is crossed out, they matched; if any `(` is left over, they didn't.

That's literally the machine. Three moods: *Looking for a closer*, *Looking for the opener*, *Checking nothing is left over*.

---

## 2. Stage 2 — The academic translation

### Vocabulary Bridge

| Plain English | Formal term |
|---|---|
| "Strip of paper with squares" | **Tape** (infinite, divided into **squares/cells**) |
| "Symbols you may write" | **Tape alphabet** (any finite set; binary is enough) |
| "Finger" | **Tape head** — reads, writes, moves **left or right** one square per step |
| "Mood" | **Machine state** (a number from a **finite** set) |
| "Rule book" | **Transition rules** / **transition table** / the "program" |
| "Mood + symbol under finger" | The **input of a rule** (current state, current symbol) |
| "Write / move / new mood" | The **output of a rule** (symbol to write, direction L/R/halt, next state) |
| "Stop" | **Halt** |
| "Can do anything any computer can" | **Universal computing machine** |
| "The picture of moods as circles with arrows" | **State graph / state diagram** (edges labelled `read/write, move`) |
| "Program as data" | A Turing machine's rules can be described as a string and fed to another TM (→ Chapter 12 universal TM) |
| "Mouse movement as numbers" | **Discretisation** of continuous input |

### The model, step by step (Evans's build-up)

1. A computer (Ch. 1) = **accept input → execute a mechanical procedure → produce output.**
2. **Input:** any discrete input → a **finite** sequence of bits (add **timestamps** if timing matters). Limitation: input must be finite, so the model is **not a good model for something like a web server that runs forever**; in practice you cap the running time.
3. **Output:** model only the **information content**, not the physical effect.
4. **Processing needs memory** (scratch paper). Babbage called it the **store** (1000 variables); the Apollo Guidance Computer used banks of **1024 words** of 15 bits (+1 error-correction bit); 32-bit x86 uses pages of **1024 32-bit words**. For the model: **infinite tape** (no real computer has one, but you can imagine adding memory as needed).
5. **One tape** for input, working storage and output.
6. **Machine state** is a number telling the machine what it's doing. It is **finite** (can't write rules for infinitely many states).
7. **Rules** map *(state, symbol)* → *(symbol to write, direction, new state)*. For each state there must be a rule for **each possible symbol**.

### Turing Machine facts
- Invented by **Alan Turing in 1936** — *before* modern computers existed. He designed it to model **what a human could do following mechanical rules**, not as a blueprint for an automatic computer.
- Tape alphabet can be **any finite set**; using only **0/1** doesn't reduce power. Proof idea: encode each symbol as a fixed-length bit string (16 symbols → 4 bits). Each original state needs extra states to **read 4 bits**, **write 4 bits**, and **move 4 squares**. Evans's count: about **12 states per original transition**. The simulation works but is bulkier.
- **Universal:** *every algorithm can be implemented by some Turing Machine.*
- **Robust:** nearly every computing machine ever imagined or built can be modelled by it. Any step on any computer using standard physics can be simulated with a **finite number of Turing Machine steps**, so *if you know how many steps a TM needs, any other machine takes at most some multiple of that.* This justifies using TM step counts as the cost model in Ch. 7.
- Caveat: real machines have finite memory, so can't produce arbitrarily big output (a trillion bits' output needs more than a trillion bits of storage).

### Example 6.1 — Balancing parentheses (rules from Figure 6.5)

Input: parentheses string with **`#` at both ends**. Output: **1** on the tape if balanced, **0** if not. Three states: **LookForClosing** (start), **LookForOpen**, **CheckTape**.

| State | Read | Next State | Write | Move |
|---|---|---|---|---|
| LookForClosing | `)` | LookForOpen | X | ← |
| LookForClosing | `(` | LookForClosing | `(` | → |
| LookForClosing | X | LookForClosing | X | → |
| LookForClosing | `#` | CheckTape | `#` | ← |
| LookForOpen | `)` | – | X | Error (shouldn't happen) |
| LookForOpen | `(` | LookForClosing | X | → |
| LookForOpen | X | LookForOpen | X | ← |
| LookForOpen | `#` | – | 0 | Halt (reached beginning: unmatched `)`) |
| CheckTape | `)` | – | 0 | Error (shouldn't happen) |
| CheckTape | `(` | – | 0 | Halt (unbalanced open) |
| CheckTape | X | CheckTape | X | ← |
| CheckTape | `#` | – | 1 | Halt (finished: balanced) |

**Why it works:** a closing parenthesis always matches the *first open parenthesis to its left*; cross out both with `X`.

### A fresh worked trace (my example — Evans's Exercise 6.10 uses different inputs)
Input `(()`, tape = `# ( ( ) #`, head starts on the first `(`. This trace was produced by running the rules and then checked by hand:

```
step state            read  -> next state       write move   tape after
1    LookForClosing   (        LookForClosing   (     →      # ( ( ) #
2    LookForClosing   (        LookForClosing   (     →      # ( ( ) #
3    LookForClosing   )        LookForOpen      X     ←      # ( ( X #
4    LookForOpen      (        LookForClosing   X     →      # ( X X #
5    LookForClosing   X        LookForClosing   X     →      # ( X X #
6    LookForClosing   #        CheckTape        #     ←      # ( X X #
7    CheckTape        X        CheckTape        X     ←      # ( X X #
8    CheckTape        X        CheckTape        X     ←      # ( X X #
9    CheckTape        (        HALT             0     —      # 0 X X #
```
Result **0** (not balanced) after **9 steps** — one `(` is left uncrossed.

### State-graph notation
Each **state** is a node; each rule is an **edge** from its state to the next state, labelled `read/write, direction` (e.g. `)/X,←`). If there is no outgoing edge for the current symbol, execution **terminates with an error**.

### Python simulator (verified; it gives the results above and 48 steps for `(()(()))()`, 18 for `(()))(()`)
```python
# Rules: (state, symbol read) -> (next state, symbol to write, move)  move: -1 left, +1 right, 0 halt
RULES = {
    ("LookForClosing", ")"): ("LookForOpen",     "X", -1),   # found a closer: cross it out, go left
    ("LookForClosing", "("): ("LookForClosing",  "(", +1),   # keep looking right
    ("LookForClosing", "X"): ("LookForClosing",  "X", +1),
    ("LookForClosing", "#"): ("CheckTape",       "#", -1),   # end of tape: verify nothing left
    ("LookForOpen",    "("): ("LookForClosing",  "X", +1),   # matched pair crossed out
    ("LookForOpen",    "X"): ("LookForOpen",     "X", -1),
    ("LookForOpen",    "#"): ("HALT",            "0",  0),   # a ')' had no '(' -> unbalanced
    ("CheckTape",      "("): ("HALT",            "0",  0),   # leftover '(' -> unbalanced
    ("CheckTape",      "X"): ("CheckTape",       "X", -1),
    ("CheckTape",      "#"): ("HALT",            "1",  0),   # everything matched
}

def run(text):
    tape = list("#" + text + "#")   # input with end markers
    head, state, steps = 1, "LookForClosing", 0
    while state != "HALT":
        key = (state, tape[head])
        if key not in RULES:        # no rule = error (e.g. ')' in LookForOpen)
            return "ERROR", steps
        state, write, move = RULES[key]
        tape[head] = write          # write
        head += move                # move
        steps += 1                  # one TM step = read+write+state change+move
    return tape[head], steps

print(run("(()(()))()"))   # ('1', 48) balanced
print(run("(()"))          # ('0', 9)  unbalanced
```

### Profile: Alan Turing (facts examiners like)
- Born **London, 1912**; developed the model at **Cambridge** in the 1930s; published **1936**.
- Aim: solve **Hilbert's Entscheidungsproblem** (1928) — "is there an algorithm to decide whether any mathematical statement is true?" Turing defined an **algorithm as any Turing Machine guaranteed to eventually halt on every input** and showed that **some problems cannot be solved by any algorithm** (revisited in Ch. 12).
- Studied under **Alonzo Church** at **Princeton** (Church invented the **lambda calculus**, on which **Scheme is based**).
- WWII: **Bletchley Park**; instrumental in breaking **Enigma**; designed the **bombe**.
- Post-war: general-purpose machine design; paper *Intelligent Machinery*; the **Turing Test**.
- Died **1954**, aged 41. Context: Evans reports his 1952 conviction and the treatment he was forced to accept; a UK government apology came in **September 2009**. (Know this as history; exam questions focus on the model.)

---

## 3. What to remember (must-know list)

- Computer = **input → mechanical procedure → output.**
- Turing machine parts: **tape (infinite), tape head, state (finite), transition rules.** Each step: **read, write, move one square (L/R) or halt, change state.**
- Rule input = **(current state, current symbol)**; rule output = **(symbol to write, direction, next state).**
- **Invented 1936** by Alan Turing to model a human following mechanical rules, to solve Hilbert's **Entscheidungsproblem**.
- **Tape alphabet** = any finite set; **binary suffices** (no loss of power).
- **Universal**: every algorithm can be implemented by some TM; a TM can simulate any other reasonable computer.
- Turing's definition of algorithm: **a Turing Machine guaranteed to halt on any input.**
- **Model limits:** input must be **finite** → poor model of a never-ending server; real machines have finite memory.
- **Why TMs matter for the course:** they give a precise definition of a **step** used in cost analysis (Ch. 7).
- **Balanced-parentheses TM:** 3 states, `#` end markers, `X` crossing out, output **1/0**.
- Figure 6.6 **state graph** notation `read/write, move`; **missing edge = error**.
- Names: **Church** (lambda calculus → Scheme), **Hilbert** (Entscheidungsproblem), **Bletchley Park/Enigma/bombe**.

## 4. Exam pitfalls

- **Pitfall 1: Saying a TM has an infinite number of states.** *Tape* is infinite; **states are finite**.
- **Pitfall 2: Saying a TM can only use 0/1.** Any **finite** alphabet is allowed; binary is *sufficient*, not *required*.
- **Pitfall 3: Saying Turing built it to model electronic computers.** He modelled **human computation** (1936, pre-electronic).
- **Pitfall 4: Forgetting "halt".** The move is **left, right, or halt**.
- **Pitfall 5: Forgetting a rule is needed for every (state, symbol) combination that can occur** — otherwise the machine errors.
- **Pitfall 6: Claiming a real computer is a TM.** Real computers have **finite memory**; the TM is an **abstract model**.
- **Pitfall 7: Mixing up input/output tape.** In Evans's model there is **one tape** for input, work and output; whatever is on the tape (or under the head, in Example 6.1) at the end is the output.
- **Pitfall 8: Trace errors.** Write the state, the symbol read, and the new tape on **every** step; never skip.

## 5. Connections to other sections

- **6.1** — Turing supplied the theory of program-as-data (1930s) before Manchester 1948.
- **6.2** — complex operations (multiplication, addition) are *built from simple logical operations*, which is why the TM only needs read/write/move.
- **Ch. 7.3.2** — the "step" for running time is one Turing Machine step: read, write, change state, move.
- **Ch. 7.3.1** — input size = number of tape symbols needed to write the input.
- **Ch. 12 (Halting Problem, Universality, Non-computability)** — builds directly on Turing's results.
- **Unit 1 §2 study question** "What are the properties used to measure the power of a computing machine?" — Evans §1.2 names **two**: **(1) how much information it can process** and **(2) how fast it can process**. Ch. 7 (Cost) is where "how fast" is developed.
- **Unit 3 — Interpreters/compilers** — a universal machine is the conceptual ancestor of an interpreter: one machine that reads a description of another.
- **Reading 1 (Zhang) §1.1** — mentions Turing's 1936 Turing Machine "formalized the principles of computation."

## 6. Practice questions (ungraded)

> Not from the official guide (it wasn't uploaded). My own practice items; not graded or assigned work.

### Model-answer structure for "describe a model/machine" questions
1. **Definition** — what it is, who/when, why invented.
2. **Components** — name each part and its role, with an example.
3. **How it operates** — one step, then a trace.
4. **Significance / limitations** — why it matters; where it's unrealistic.

### Q1. Describe the Turing Machine model of computation.

**Model answer.**
*Definition.* The **Turing Machine** is an abstract model of computation invented by **Alan Turing in 1936** to model what a human could do by following mechanical rules; it is a **universal computing machine**.
*Components.*
1. **Tape** — infinitely long, divided into squares each holding one symbol from a finite **alphabet**; used for input, working storage and output.
2. **Tape head** — at each step it **reads** the current square, **writes** a symbol, and **moves** one square left or right (or halts).
3. **Machine state** — a number from a **finite** set recording what the machine is doing.
4. **Rules** — a table mapping **(state, symbol read)** to **(symbol written, direction, next state)**; e.g. in the parentheses machine *(LookForClosing, `)`)* → *(LookForOpen, X, left)*.
*Operation.* Repeat read → write → move → change state until the halt rule.
*Conclusion.* Every algorithm can be implemented by some TM and a TM can simulate any standard computer in a finite number of steps (a constant-factor overhead), so TMs are the standard model used to define a *step* and to reason about computational cost.

### Q2. Why is it acceptable for the model to have an infinite tape when real computers are finite?

**Model answer.** The infinite tape means the *model* places no arbitrary limit on working storage. Any real computation uses finitely much memory, and we can imagine adding memory as needed to solve bigger problems. The model therefore captures **what is computable in principle**, while acknowledging a real machine cannot produce output larger than its memory (e.g. a trillion-bit output needs more than a trillion bits of storage).

### Q3. (Worked, *new* example.) Show that the machine in Figure 6.5 rejects `)(`.
Tape `# ) ( #`. Step 1: LookForClosing reads `)` → write X, move ←, state LookForOpen. Step 2: head now on `#`; LookForOpen reads `#` → write **0**, **halt**. Output **0** (unbalanced: a closing paren with no opener to its left).

## 7. Active-recall question

**In your own words, explain why a Turing Machine can have an *infinite tape* but only a *finite number of states*. Then say what would go wrong, for the person writing the rules, if the number of states were infinite.**
