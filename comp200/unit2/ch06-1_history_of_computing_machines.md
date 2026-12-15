# Evans Ch. 6.1 — History of Computing Machines

**Unit 2 · Source:** Evans, *Introduction to Computing*, Chapter 6 "Machines", §6.1 (pp. 106–108) and the chapter intro (pp. 105–106).
**Study order:** this file → 6.2 (logic) → 6.3 (Turing machines).

---

## 1. Stage 1 — The plain-English mental model (no jargon)

**The big idea: machines slowly learned to "hold ideas" instead of just "doing chores."**

Think of it as a staircase with five steps. Each step is a new *trick* that made machines more useful.

1. **Chore machines.** The first machines helped with physical work. A cotton gin takes in messy cotton and spits out cleaned cotton. Real stuff in, real stuff out.
2. **Machines that hold a number.** Someone realised a *thing* can stand for a *number*. A shepherd keeps one pebble in the hand for each sheep. The pebble is not interesting as a pebble. It is interesting because of what it *means*. Now the machine's output is valuable as *information*.
3. **Machines that crank out answers.** Beads on rods (abacus) need a human to push every bead. Later machines (Pascal's, Leibniz's) had gears, so you set the inputs, turned a crank, and the answer appeared. But you could only do **one kind of sum at a time**. After each sum, a person wrote down the answer and reset the machine.
4. **Machines you can "give instructions to."** The real leap: let the *inputs* decide not only **which numbers** to work on but **which operation** to do. Think of a music box. A cylinder with pins decides which notes play. Change the cylinder and you get a different song, and the machine itself never changes. Babbage dreamed of this with punched cards. Ada Lovelace saw that such a machine could do far more than arithmetic.
5. **Machines that treat their own instructions like any other data.** Imagine the music box could *write a new cylinder for itself*. That is the final leap. The instruction list is stored in the same place as the numbers, so the machine can change its own instructions. All of today's computers work this way.

**The one-sentence version:** *Counting aids → crank-calculators → machines that follow instructions → machines whose instructions are just more data.*

### Why does this matter for the exam?
Because the course keeps asking "what makes a computer different from other machines?" The answer is steps 4 and 5: **programmability** and **stored programs**.

---

## 2. Stage 2 — The academic translation

### Vocabulary Bridge

| What we said in plain English | Formal term |
|---|---|
| "A thing that stands for a number" (pebbles, knots, beads) | **Representation** of information; a **symbol** |
| "Chore machine" | A machine with **physical** inputs and outputs (e.g. cotton gin) |
| "Crank-calculator" | **Automatic calculating machine** (Pascaline, Leibniz's machine) |
| "Inputs choose the operation, not just the numbers" | **Programmability** |
| "Music-box cylinder / punch cards" | **Program** (Analytical Engine used **punch cards** borrowed from **Jacquard looms**) |
| "Scratch paper inside the machine" | **The store** (Babbage's term for memory) |
| "Jump to a different instruction depending on a lever" | **Conditional jump** (early form of `if`) |
| "Machine feeds its output back in to keep going" | **Feedback / iteration** (cycling outputs back through the machine) |
| "Instructions kept in the same place as numbers" | **Stored-program computer** |
| "First person to write a program" | **Ada Lovelace** — first computer programmer |

### Timeline you must be able to reproduce

| When | Who / what | Why it matters |
|---|---|---|
| Prehistory | Fingers, **stones** (shepherds) | Physical object represents a quantity. Base ten comes from ten fingers. Mayan/Basque used **base twenty**. |
| Ancient | **Khipu** (Inca knotted strings); **abaci** (Mesopotamians, Romans); Chinese **suan pan** | Tracking thousands of items (taxes); human moves the parts |
| 1640s | **Pascaline** — Blaise Pascal, aged 19 | First widely demonstrated *automatic* calculator. Five wheels, one per digit, gears do **addition with carries**. |
| 1694 | **Leibniz** | First machine to do **all four** arithmetic operations fully mechanically |
| 1822 → | **Difference Engine** — Charles Babbage | Steam-powered; computes polynomial tables using Newton's method of successive differences. Never completed. |
| 1833–1844 | **Analytical Engine** — Babbage | First **general-purpose** computer *envisioned*. Punch cards, a store of **1000 variables × 50 decimal digits**, conditional jumps. Never completed. |
| 1842–43 | **Ada Lovelace** | Translated Menabrea's article and added notes including a program for **Bernoulli numbers** — first detailed program ever described |
| 1930s | **Alan Turing** | Theory of treating the program as data (Turing Machine, see 6.3) |
| 1948 | **Manchester Small-Scale Experimental Machine** (Victoria University of Manchester) | First *implementation* of the stored-program idea |

### Key definition (memorise word-for-word)

> **A machine is programmable if its inputs not only control the values it operates on, but the operations it performs.**

### Why Babbage's machine was *not* a stored-program computer
In the Analytical Engine the program was a **stack of cards** and the data were **numbers in the store**. They lived in different places, so **the machine could not alter its own program**. In a modern computer the program sits in memory alongside data, so the computer can **create new programs by writing into its own memory**. That is "what makes stored-program computers so versatile."

### Chapter-intro facts worth a line each
- Two ways a computer differs from other machines: **(1)** it amplifies *mental* abilities (others amplify *physical* ones); **(2)** it can be **programmed** to do many tasks rather than a few fixed ones.
- Evans's rough claim: a typical laptop ≈ "every living human on the planet working for you without ever making a mistake or needing a break."
- Evans's goal for Ch. 6 is *not* to teach hardware design. It is to learn the **properties nearly all computing machines share** so we can **predict costs** (Ch. 7) and later reason about what can't be computed (Ch. 12).

### Short Python illustration: "program as data"
```python
# A "machine" whose operation is chosen by its INPUT -> programmable
def machine(instruction, a, b):
    ops = {"ADD": a + b, "SUB": a - b, "MUL": a * b}   # table of operations the machine knows
    return ops[instruction]                            # the INPUT picks the operation

print(machine("ADD", 6, 3))   # 9  -> same machine...
print(machine("MUL", 6, 3))   # 18 -> ...different behaviour, chosen by input

# Stored-program idea: the program is just a list (data) that can itself be changed
program = [("ADD", 2, 3), ("MUL", 4, 5)]
program.append(("SUB", 9, 1))          # the "program" was modified like any data
print([machine(*step) for step in program])  # [5, 20, 8]
```

---

## 3. What to remember (must-know list)

- **Definition of programmable** (above). Learn it verbatim.
- **Pascaline** = Blaise Pascal, age **19**, **five wheels**, **addition with carries**.
- **Leibniz, 1694** = first machine for **all four** basic operations, fully mechanical.
- **Difference Engine** (1822, Babbage) = polynomial tables, **never finished**.
- **Analytical Engine** (designed **1833–1844**) = **first general-purpose computer envisioned**; **punch cards** from **Jacquard looms**; **store** with **1000 variables of 50 digits** (Evans's Exercise 6.1 is about computing its capacity in bits — try it yourself).
- **Conditional jump** ≈ the `if` expression.
- **Ada Lovelace** = **first computer programmer**; program for **Bernoulli numbers**.
- **Alan Turing** worked out the *program-as-data* idea in the **1930s**; first built in **1948** at **Manchester**.
- Stored program ⇒ computer can **write its own programs into memory**.
- Computers differ from other machines in **two ways**: amplify mental abilities; programmable for many tasks.

## 4. Exam pitfalls

- **Pitfall 1: Calling Babbage's engine a "stored-program computer."** It is *programmable* (punch cards) but the program is **not stored in the same memory as data**. Be precise.
- **Pitfall 2: Confusing the Difference Engine and Analytical Engine.** *Difference* = one job (polynomial tables). *Analytical* = general-purpose.
- **Pitfall 3: Saying Babbage "built" it.** Neither engine was completed.
- **Pitfall 4: Saying Turing built the first stored-program machine.** He supplied the *theory* (1930s). The *first implementation* was Manchester, **1948**.
- **Pitfall 5: Mixing up "automatic" and "programmable."** Pascal's machine is automatic (no manual bead pushing) but *not* programmable.
- **Pitfall 6: Dates.** Give approximate dates with the right century. Don't write "1940s" for Babbage.

## 5. Connections to other sections

- **Unit 1 §2 / Ch. 1** — Evans defines a computer as a machine that **accepts input, executes a mechanical procedure, and produces output**. 6.3 uses exactly those three parts to build the Turing Machine model.
- **Ch. 6.3** — Turing's model is the formalisation of "programmable."
- **Ch. 12 (Universality, Halting Problem)** — "universal computer" = can run any algorithm. Appears again later in the course.
- **Reading 1 (Zhang) §1.1** — also gives a short history (abacus, Babbage, Turing 1936, Shannon). Your answer to any "history of computing" question should blend both sources.
- **Unit 3 (Interpreters & compilers, paradigms)** — programs as data is why an interpreter can exist: it is a program that reads another program as input.

## 6. Practice questions (ungraded)

> **Note:** The official Unit 2 study guide HTML was *not* in the uploaded files, so I could not copy the guide's own study questions. These are **my own practice questions** on the same material. They are **not** graded work and are not assignment/exam questions. When you upload the Unit 2 guide I will add the official ones.

### Model-answer structure for "explain/describe/trace the history…" questions
1. **Definition / thesis sentence** — one sentence stating the main idea.
2. **Components** — 3–5 labelled points, each with a *name, date, and example*.
3. **Link/Significance** — why each step mattered.
4. **Conclusion** — one sentence returning to the thesis.

### Q1. Explain what makes a machine *programmable* and why this was the "big breakthrough" in the history of computing machines.

**Model answer.**
*Definition.* A machine is **programmable** if its inputs control not only the values it operates on but also the operations it performs.
*Components.*
1. **Before programmability** — early automatic calculators (e.g. the **Pascaline**, 1640s; **Leibniz's machine**, 1694) could perform arithmetic, but only **one operation at a time**; a human had to set up each operation, record the result and reset the machine, which was tedious and error-prone.
2. **Babbage's Analytical Engine** (designed 1833–1844) introduced programmability with **punch cards** (from Jacquard looms): cards loaded numbers into the **store**, performed arithmetic, and made **conditional jumps** (essentially an `if`). Feeding outputs back into inputs allowed an arbitrary number of steps.
3. **Ada Lovelace** wrote the first program (for **Bernoulli numbers**) and recognised machines could do more than numeric calculation.
4. **Stored programs** (theory by **Turing**, 1930s; first built in the **Manchester SSEM**, **1948**) go one step further: the program is data in memory so the machine can modify its own program.
*Conclusion.* Programmability turns a one-job calculator into a general-purpose machine whose behaviour is controlled by its input, which is why computers can be reprogrammed for many tasks.

### Q2. Distinguish a *programmable* machine from a *stored-program* computer, using the Analytical Engine as your example.

**Model answer (shorter).** The Analytical Engine was **programmable** because punch cards chose the operations. It was **not stored-program** because the program (the cards) and the data (numbers in the store) lived in separate places, so the machine **could not alter its own program**. A stored-program computer holds both in the same memory, so it can write new programs into its own memory.

## 7. Active-recall question (answer in your own words before moving on)

**In two or three sentences, without looking above: what exactly was missing from Pascal's and Leibniz's machines that Babbage's Analytical Engine added, and what was *still* missing from Babbage's design that the 1948 Manchester machine added?**
