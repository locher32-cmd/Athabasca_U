# Section 2 (part a) - Evans Chapter 1: Computing

**Source:** David Evans, *Introduction to Computing: Explorations in Language, Logic, and Machines*, Chapter 1 (pp. 1-18). Study Guide Section 2 ("Problems, Algorithms, and Procedures").

**Guide objectives this chapter serves:** explain the binary number system and use binary numbers to represent data; explain procedures and mechanical procedures for computing.

---

## 1. Stage 1 - Plain-English mental model

**Process vs. instructions.** Baking a cake is *a thing that happens*. The recipe card is *a description of that thing*. Computer science cares about the cake-baking in its purest form: steps that only move around *information* (like a sorted list or a total), not sugar and dirt.

**The "no common sense" problem.** If you tell a friend "add the coffee," they know you mean the *grounds*, that the machine must be plugged in, and that water comes from a tap. A machine knows none of this. So instructions for a machine must be so complete and so literal that **no thinking is needed to follow them**. A recipe that works even for someone who is totally mindless is called *mechanical*. If following it is also guaranteed to *end*, it is a proper "algorithm".

**What is a computer?** A box with three jobs: *take something in*, *grind through mindless steps*, *hand something out*.

**Measuring "how powerful" is a computer?** You can't use horsepower (a computer using more electricity isn't more useful). Ask two questions: **How much can it hold in its head? How fast can it work?**

**What is information?** Think of the game "20 Questions." Each yes/no answer *cuts your list of possibilities in half*. The amount of information is basically "how many fair yes/no questions did it take to pin the answer down?" One fair yes/no question = **one bit**.

- A coin flip (heads/tails): one question -> one bit.
- A die (6 outcomes): you can't do it with one question. Ask "is it 4 or more?" (splits 3 vs 3), then narrow down; you need **3** questions. Why not 2? Two questions only separate 4 possibilities (2 x 2); three separate 8 (2 x 2 x 2).
- **Doubling rule:** every extra yes/no question *doubles* how many things you can tell apart.

**Writing the answers down.** If you write "No" as 0 and "Yes" as 1, a path through the question-tree becomes a short string of 0s and 1s. That is just a **number written with only two digits** - binary. Our usual numbers use ten digits; each place is worth 10 times the one to its right. Binary has two digits; each place is worth **2** times the one to its right.

**What can you store this way?** Anything you can *number*: letters (give each letter a number), pictures (chop into tiny squares, number each square's colour), music (sample the sound many times a second). You can number anything that you can put in a (possibly endless) *list*. Things that are *smooth* and infinitely fine (like every possible shade of every wavelength) can't be numbered exactly, only approximated - but our eyes and ears can't tell the difference past a point, so "close enough" is good enough.

**Why does a computer keep getting stronger?** Because the number of tiny switches you can fit on a chip for the same price doubled over and over (every 1-2 years). That repeated doubling is *Moore's Law*.

**Is computer science science, engineering, or art?** All three: *science* (finding general truths), *engineering* (building useful things under limits), and a *liberal art* (language, logic, number, space, patterns).

---

## 2. Stage 2 - Academic & technical translation

### 2.1 Processes, procedures, computers (Evans 1.1)

- **Computer science** = the study of **information processes**.
- **Process** = a sequence of steps; each step changes the state of the world a little, and the result reaches a **goal state**. (Baking a cake is a process but not a *pure information* process because it involves physical things.)
- **Procedure** = a *description* of a process. *The list of steps is the procedure; following them is the process.*
- **Mechanical procedure** = a procedure that can be followed **without any thought**.
- **Algorithm** = a **mechanical procedure that is guaranteed to eventually finish** (terminate).
- **Limitations of natural language** for describing procedures: (1) imprecise/ambiguous (the US tax code is **3.4 million words** and is still argued over); (2) the description's size is proportional to the number of steps - fine for 8 coffee steps, useless for **trillions** of steps on a computer. So we need languages that are **precise and succinct**.
- **Computer** = a machine that can (1) **accept input**, (2) **execute a mechanical procedure**, (3) **produce output**.
- **Universal computers** = computers that can perform **all possible mechanical computations on discrete inputs** (except practical limits on space and time). Explored in Chapters 6 and 12.

### 2.2 Measuring computing power (Evans 1.2)

Two properties measure the power of a computing machine:
1. **How much information it can process.**
2. **How fast it can process it** (deferred to Part II / Unit 2).

**Information and the bit.** Information is measured by how much it changes what is known. **One bit halves the uncertainty** - equivalent to answering a **binary question** (two possible, equally likely answers). Values are written 0 and 1.

**Binary trees.** A set of binary questions drawn as a tree: **root** at the top, **leaves** at the bottom, a unique path root->leaf. The **depth** is the length of the longest root-to-leaf path. **A tree of depth *d* distinguishes up to 2^d values.**

**Key formulas:**
- *n* bits distinguish **2^n** possibilities.
- Distinguishing among *k* values needs **log2(k)** bits (round **up** to a whole number of questions). Die: log2(6) ~ 2.58 -> **3** bits.
- **1 byte = 8 bits** -> 2^8 = **256** values.
- Units scale by **2^10 = 1024**: 1 KB = 1024 bytes; 1 MB = 2^20 (~1 million) bytes; 1 GB = 2^30 (~1 billion) bytes; 1 TB = 2^40 (~1 trillion) bytes.

**Worked example 1 (die):** Bad question sequence "Is it 6? Is it 5? ..." needs up to **5** questions (3 1/3 on average) because the answers aren't equally likely. A good first question, "Is it >= 4?", splits 3/3 evenly. Total **3** bits. Note three bits can name 8 outcomes, so some capacity is unused (wasted) for a 6-sided die.

**Worked example 2 (similar to Exercise 1.1, for practice):** How many bits to distinguish the 12 months? log2(12) ~ 3.58, so **4 bits** (a depth-4 tree; 16 leaves, 4 unused). For 16 numbers (0-15): exactly **4 bits** (2^4 = 16).

### 2.3 Representing data (Evans 1.2.2)

**Numbers - the binary number system.** Encode "No"=0, "Yes"=1; the path to a leaf is the number. The *decimal* system uses base ten (positional values are powers of ten); *binary* uses **base two** (positional values are powers of two).

Worked conversion (from the text): **10010110**

| Bit | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|
| Place | 2^7 | 2^6 | 2^5 | 2^4 | 2^3 | 2^2 | 2^1 | 2^0 |
| Value | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |

128 + 16 + 4 + 2 = **150**. (Method: add the place values wherever there is a 1.)

**Decimal -> binary (reverse):** repeatedly find the largest power of two that fits. 37 = 32 + 4 + 1 -> 100101.

**Discrete values and countable sets.**
- A set is **countable** if there is a way to assign a **unique natural number** to each element. All finite sets are countable; *some* infinite sets are countable.
- The **integers** are countable even though they look "twice as big" as the naturals: enumerate 0, 1, -1, 2, -2, 3, -3, ...
- The **real numbers** are **uncountable**. **Georg Cantor** proved this using **diagonalization**: assume you've listed all reals in (0,1); build a new number whose k-th digit differs from the k-th digit of the k-th number; it can't be anywhere on the list - **proof by contradiction**.
- **Digital computers** operate on **discrete** values; **continuous** values can only be **approximated**. (An *analog* computer operates on continuous values.) The fact that there are more reals than naturals matters later for what is **not computable** (Chapter 12).

**Text.** Text (any finite sequence of characters) is a **countable** set, so it can be represented **exactly**. Evans' example: 57 symbols (26 lowercase + 26 uppercase + 5 punctuation: space, comma, period, newline, semicolon) -> **6 bits** per symbol (2^6 = 64 >= 57; 7 values unused). "CS" = 011100 101100. Text of length n costs **6n bits**. Real systems use **ASCII** (**7 bits**, 128 symbols).

**Rich data (pictures, audio, video).**
- A simple black-and-white picture: divide into **pixels**, one bit per pixel (1 = black, 0 = white). 16x16 = **256 bits**.
- Colour is **continuous** (infinitely many wavelengths), so exact representation is impossible, but **human perception is limited** (only a few million distinguishable colours) so the distinguishable set is finite -> countable -> representable. Common method: record **red, green, blue** intensities.
- Pictures: sample the average colour of small regions; smaller regions + more bits per colour = more detail.

**Summary statement (appears on exams in several forms):** Sequences of bits can represent any natural number exactly, hence any member of a **countable set**; with *n* bits we get **2^n** values; rich data are approximated "adequately well" because human perception is limited. **Manipulating raw bit sequences is awkward, so we need ways of thinking about bit-level representations at higher levels of abstraction (-> Chapter 5).**

### 2.4 Growth of computing power (Evans 1.2.3)

- **Apollo Guidance Computer (AGC)**, early 1960s: ~1 cubic foot, 70 pounds, ~4000 integrated circuits (each ~$1000), **552,960 bits** of memory (only **61,440** modifiable). First computer built with integrated circuits; arguably the first personal computer (single real-time operator).
- A typical low-end laptop (2009): 2 GB RAM + 250 GB disk -> over **4 million times** the AGC's memory. 4 million ~ doubling just over **22** times -> roughly **doubling every two years**.
- **Moore's Law:** **Gordon Moore** (co-founder of Intel) observed in **1965** that the number of components per integrated circuit for the same cost was doubling about every year (revised to ~**18 months**). Exponential growth; "no law that it must continue forever."
- Why only 4 million, not 1 billion? The AGC was the most expensive small computer of its time; compared by *cost*, the improvement is well over a billion.
- **RAM** = fast memory near the processor that loses state when power is off; **hard disk** = slow, persistent.

### 2.5 Science, engineering, and the liberal arts (Evans 1.3)

| View | Idea | Key points |
|---|---|---|
| **Science** | Understand nature through observation; general, predictive theories | CS studies **artificial things** (numbers, graphs, functions, lists), so it is more like **mathematics** than a natural science; but computing pervades nature (e.g., **DNA is a program, not a blueprint**) |
| **Engineering** | Making useful things; "**design under constraint**" (Wulf & Fisher) | CS lacks physical constraints (programs are massless) but faces the **limit of the human mind**; the main tool for managing complexity is **abstraction** |
| **Liberal arts** | Education for expanding the intellect | **Trivium** (grammar, rhetoric, logic) + **Quadrivium** (arithmetic, geometry, music, astronomy). CS touches all but astronomy; CS is also an "illiberal art" because it has economic benefits |

### 2.6 Summary and roadmap (Evans 1.4) - the book's four parts and three themes

- A computer scientist thinks of a problem as a **mapping between inputs and desired outputs**, develops a **systematic sequence of steps for any possible input**, and considers **how the number of steps scales as input size grows**.
- **Part I** Defining Procedures (Ch 2-5); **Part II** Analyzing Procedures (Ch 6-8); **Part III** Improving Expressiveness (Ch 9-11); **Part IV** The Limits of Computing (Ch 12).
- **Three themes:** **(1) Recursive definitions** (define a thing in terms of smaller instances of itself; e.g., your ancestors = your parents + the ancestors of your ancestors); **(2) Universality** (behaviour changed by a program; procedures can be data; any machine that can do a few simple operations can perform any computation); **(3) Abstraction** ("hiding details by giving things names").

### Vocabulary Bridge

| Plain-English phrase | Formal term |
|---|---|
| "The recipe card" | **Procedure** |
| "Following the recipe" | **Process** |
| "So literal no thinking is needed" | **Mechanical procedure** |
| "...and it's guaranteed to stop" | **Algorithm** |
| "Box that takes in, grinds, hands out" | **Computer** (input -> mechanical procedure -> output) |
| "One fair yes/no question" | **Bit** (binary question) |
| "Each answer halves the list" | **Reduces uncertainty by half** |
| "The question flowchart drawn upside down" | **Binary tree** (root, leaves, depth) |
| "Number written with only 0 and 1" | **Binary number system (base 2)** |
| "A list you could in principle number 1,2,3..." | **Countable set** |
| "The 'dodge every row' proof" | **Cantor's diagonalization** |
| "Smooth, infinitely fine" | **Continuous** (vs. **discrete**) |
| "Tiny squares of a picture" | **Pixels** |
| "Doubling every ~2 years" | **Moore's Law** |
| "Hiding details by naming things" | **Abstraction** |

### Commented Python snippet - bits, trees and binary

```python
import math

# How many bits (binary questions) are needed to tell k possibilities apart?
def bits_needed(k):
    return math.ceil(math.log2(k))   # log2(k), rounded UP (can't ask 0.58 of a question)

print(bits_needed(6))    # 3  -> the six-sided die
print(bits_needed(12))   # 4  -> months of the year
print(bits_needed(16))   # 4  -> exactly 2**4 values

# Binary -> decimal using place values (powers of two), as in 10010110 = 150
def binary_to_decimal(bits):         # bits is a string like "10010110"
    total = 0
    for position, b in enumerate(reversed(bits)):   # rightmost bit is 2**0
        if b == "1":
            total += 2 ** position   # add the place value wherever there is a 1
    return total

print(binary_to_decimal("10010110"))   # 150
print(format(150, "b"))                # Python's built-in decimal -> binary: '10010110'
```

---

## 3. What to remember

- **Process** = steps changing the state of the world; **procedure** = description of a process; **mechanical procedure** = followable without thought; **algorithm** = mechanical procedure **guaranteed to finish**.
- **Computer** = accepts **input**, executes a **mechanical procedure**, produces **output**.
- **Two properties of computing power:** (1) **how much information it can process**, (2) **how fast**. *(Study Question 1: this is the answer's core.)*
- **Bit** = halves uncertainty = one equally-likely yes/no question. **n bits -> 2^n values; k values -> log2(k) bits.** Byte = 8 bits = 256 values. KB/MB/GB/TB scale by **1024 (2^10)**.
- **Binary tree** depth d -> up to 2^d values. Computer scientists draw trees **upside down** (root on top).
- **10010110 = 150.** Be able to convert both directions.
- **Countable** vs **uncountable**: finite sets countable; integers countable (0, 1, -1, 2, -2...); **reals uncountable (Cantor, diagonalization)**.
- **Digital** = discrete values; **analog** = continuous.
- **ASCII = 7 bits, 128 symbols.** Evans' toy text code = 6 bits for 57 symbols.
- **AGC:** 552,960 bits total, 61,440 modifiable. **Moore's Law:** Gordon Moore, 1965; doubling ~1 year -> ~18 months; Intel co-founder.
- **Science / engineering / liberal arts**; **Trivium** (grammar, rhetoric, logic) + **Quadrivium** (arithmetic, geometry, music, astronomy).
- **Three themes:** recursive definitions, universality, abstraction.
- **Evans' quote-worthy definition:** *Abstraction is a way of hiding details by giving things names.*

## 4. Exam pitfalls

- **Defining algorithm without "guaranteed to finish."** That phrase is what separates algorithm from mechanical procedure.
- **Saying 2n instead of 2^n** for the number of values; and **using log base 10** rather than **log base 2**.
- **Forgetting to round up** (2.58 questions -> 3).
- **Reading binary left-to-right with the wrong place values.** The *rightmost* bit is 2^0.
- **Claiming bits can represent *everything* exactly.** Only **countable** sets exactly; continuous things (images, sound) are **approximated**.
- **Stating that "powers" like KB = 1000 bytes.** In Evans, scaling is by **1024**.
- **Saying CS is a natural science.** Evans: it deals with *artificial* abstract things, so it is more like mathematics.
- **Confusing "procedure" and "process."** Procedure = the *description*; process = the *execution*.

## 5. Connections

- **Chapter 2** builds the *precise languages* that fix the ambiguity problem raised in 1.1.
- **Chapter 4** develops *recursive definitions* (theme 1) and procedural abstraction (theme 3); **Chapter 5** develops *data* abstraction (answering "manipulating bits is awkward").
- **Chapter 6 (Unit 2)** explains how machines compute (Turing machine, universality); **Chapter 7** measures *speed*, the second computing-power property; **Chapter 12** uses countability (Cantor) to show some problems are **not computable**.
- **Section 1 (Zhang):** Zhang's "algorithm" and "abstraction" are made precise here.

## 6. Study questions - ungraded practice

### Study Q1. "What are the properties used to measure the power of a computing machine?"

**Answer structure:** Opening claim -> property 1 (define, example) -> property 2 (define, example) -> why physical power measures fail -> conclusion.

**Model answer.**
Unlike physical machines, whose power is measured by the mechanical work done in a given time (horsepower, watts), a computing machine's power is measured by two properties. Energy consumed is a poor measure because the amount of computing achieved for the same energy varies greatly, and consuming energy is not the purpose of a computer.

*Property 1: how much information it can process.* Information is measured in **bits**, where one bit halves uncertainty (answers one equally likely yes/no question). *n* bits can distinguish 2^n possibilities, so the number of bits a computer can store gives an upper limit on the information it can process. For example, the Apollo Guidance Computer had 552,960 bits of memory, whereas a 2009 laptop had over 4 million times as much.

*Property 2: how fast it can process information.* Speed is how quickly the machine carries out the steps of a procedure, which Evans defers to Part II (analysis of procedures).

In conclusion, computing power is measured by the **amount of information** a machine can handle and the **speed** at which it handles it, and growth in both has followed an exponential pattern described by Moore's Law.

### Study Q2. "...why do we still need ways of thinking about bit-level representations of data at higher levels of abstraction?"

> **Coaching only - no model answer on purpose.** This question is word-for-word Part I, Question 2 of the graded Assignment 1, so I will not write the answer. Here is how to build your own from the notes above.

**Answer structure:** (1) restate in one sentence what bits CAN do (exact for natural numbers and countable sets; approximate for continuous data; 2^n values); (2) give your reasons why raw bits are not enough; (3) define *abstraction* in Evans' words and tie each reason to it; (4) a concrete example; (5) a one-sentence conclusion pointing to Chapter 5.

**Prompts to find your own reasons (answer each in a sentence, then pick the strongest 3-4):**
- Look at Evans' Summary at the end of 1.2.2: what does it say is *awkward*? What does it say Chapter 5 will do?
- Look at 1.3 (Engineering): what is the "primary constraint" on computer scientists, and what is the tool for it?
- A 16x16 picture is already how many bits? What does that suggest at real-world sizes?
- Can you tell from a bit string alone whether it is a number, a letter or a pixel? What additional thing do you need?
- If the representation changes later, what would you want to be unaffected?

## 7. Active-recall question

> **Trace it yourself:** (a) Convert the binary number **1011010** to decimal, showing the place values you added. (b) How many bits are needed to give a unique code to each of **40** students in a class, and how many codes are left unused? (c) In one sentence each, explain why the real numbers cannot be encoded in a finite bit sequence the way text can. Then check (a)-(c) against Part 2 of these notes.
