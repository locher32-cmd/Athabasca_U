# Evans Ch. 6.2 — Mechanizing Logic (AND, OR, NOT, NAND, and adding numbers)

**Unit 2 · Source:** Evans, *Introduction to Computing*, §6.2 (pp. 108–116), incl. 6.2.1 Implementing Logic, 6.2.2 Composing Operations, 6.2.3 Arithmetic.
**Errata to know:** the book's one-bit-adder formula for r0 on p. 114/130 was corrected: *"The right output bit (r0) is 1 when exactly one of the input bits is a 1"* — that is **xor**, i.e. `(or (and (not A) B) (and A (not B)))`. (Evans's errata sheet, uploaded in the project.)

---

## 1. Stage 1 — The plain-English mental model (no jargon)

### The wine machine
Forget electronics. Imagine plumbing with **wine bottles**.

- **Full bottle = YES. Empty bottle = NO.**
- **The AND machine:** pour both input bottles into one basin. The output tap sits at the "one full bottle" mark. You only get a full bottle out if **both** inputs were poured (two bottles' worth). One bottle poured? Not enough wine reaches the tap. Answer: NO.
- **The OR machine:** same basin, but the tap is at the **bottom**. Any wine at all flows out. Answer: YES if **either** input was poured.
- **The NOT machine** is trickier. It must *flip* NO into YES, which means **making wine from nothing**. So it needs a **wine tap that is always connected (the source)** and a **clock**. A float lifts and blocks the tap if the input was YES; if input was NO the float is down and wine flows out. Output flips.

### Problem: spills and fuzzy bottles
Real wine spills. What does a ¾-full bottle mean? Half-full? The fix is a **rule of thumb: more than half = YES, less than half = NO.** We *agree to ignore the exact amount.* We give up detail but gain **reliability**.

### Building bigger things from small things
- Need a 3-way AND? Chain two 2-way ANDs: the first two inputs go into AND #1; its answer and the third input go into AND #2.
- Need "exactly one of the two is YES"? Build it from the parts you already have: "(either is YES) **and** (not both are YES)".

### One magic building block
There is **one single gadget** which, if you have enough copies, can build **every other** gadget: the one that says **"NO only when both inputs are YES"** (the "not-both" gadget). Think of it like a single type of Lego brick that can make every shape.

### Adding numbers with these gadgets
School addition: write numbers one under the other, add column by column from the right, **carry** a 1 to the next column when the column's total is too big. Each column is a **tiny question with only a few possible answers**, so a small cluster of gadgets can answer it. Chain one cluster per column, passing the carry along. That's a calculator built from wine bottles.

---

## 2. Stage 2 — The academic translation

### Vocabulary Bridge

| Plain English | Formal term |
|---|---|
| "Full bottle = YES / empty = NO" | **Boolean values** `true`/`false` (1/0). Named for **George Boole** (1854, *Laws of Thought*). |
| "Ignore exactly how full it is; only above/below half matters" | **Digital abstraction** — maps a continuous range to **discrete** values |
| "The list of answers for each input combination" | **Truth table** |
| "Gadget that says YES only if both are YES" | **AND** (conjunction) |
| "Gadget that says YES if any is YES" | **OR** (disjunction) |
| "Flip" | **NOT** (negation) — needs a **source current** and a **clock** in the wine machine |
| "Exactly one is YES" | **XOR** (exclusive or) |
| "NO only when both are YES" | **NAND** (= NOT + AND) |
| "One brick builds everything" | **Functional completeness / universality of NAND** |
| "Chain gadgets so one's output feeds another's input" | **Composition** (e.g. `(and (and A B) C)` = **and3**) |
| "Carry the 1" | **Carry bit** c_k |
| "Cluster of gadgets for one column" | **Full adder** (one-bit adder with carry-in) |
| "Chain of clusters, right to left" | **Ripple-carry adder** (term from wider CS; Evans just describes the algorithm) |

### Truth tables you must be able to write from memory

| A | B | AND | OR | XOR | NAND |
|---|---|---|---|---|---|
| F | F | F | F | F | **T** |
| T | F | F | T | T | **T** |
| F | T | F | T | T | **T** |
| T | T | T | T | **F** | **F** |

NOT: T→F, F→T.

### Key results

1. **Truth tables work for Boolean functions** because there are only **2^k rows** for k inputs. They don't work for integer addition (infinitely many inputs).
2. **Digital abstraction**: choose a threshold (e.g. half-full). *Everything* above is "true," everything below is "false." We lose information but gain simplicity and reliability. **Nearly all machines today use it.**
3. **Composition**: you can compose any pair of functions where the outputs of the first are consistent with the inputs of the second.
   - `and3`: `(and (and A B) C)`
   - `xor`: `(and (or A B) (not (and A B)))`
4. **NAND is universal.** All Boolean functions can be built from NAND alone:
   - `(not A) ≡ (nand A A)`
   - `(and A B) ≡ (not (nand A B))`
   - `(or A B) ≡ (nand (not A) (not B))`
   Evans notes **trillions of NAND gates are produced in silicon every day**. (Note he *shows* not/and/or and says the rest are "left as exercises" — he does not complete the proof.)
5. **Amplifier**: after many compositions values get "fuzzy" (¾ → 1½ basin → …). An **amplifier** restores a value to full strength (full or empty). This is the idea behind *signal restoration* in real circuits.
6. **Why electrons?** Small (more than 10³¹ fit in a grain of sand), fast (near speed of light), cheap. The *medium* doesn't matter, only that we can represent values and do simple logic.

### The addition algorithm (Evans's version)

Elementary-school algorithm, for digit positions k = 0…n, with carry **c₀ = 0**:
1. `v1 v0 = a_k + b_k + c_k`
2. `r_k = v0`
3. `c_{k+1} = v1`

In **binary**:
- **Result bit:** `r_k = (xor (xor a_k b_k) c_k)`
- **Carry-out:** `c_{k+1} = (or (and a_k b_k) (and a_k c_k) (and b_k c_k))` — carry is 1 when **any two** of the three bits are 1.

**One-bit adder (no carry-in):**

| A | + | B | = | r1 | r0 |
|---|---|---|---|---|---|
| 0 | + | 0 | = | 0 | 0 |
| 0 | + | 1 | = | 0 | 1 |
| 1 | + | 0 | = | 0 | 1 |
| 1 | + | 1 | = | 1 | 0 |

`r0 = (xor A B)`, `r1 = (and A B)`.

**Big conclusion:** since we can build and/or/xor/not from NAND, **addition of any length binary numbers can be done with NAND only** — and so can subtraction, multiplication, division.

**Observation that pays off in Ch. 7:** the addition algorithm does a *constant* amount of work per digit, so adding two d-digit numbers is **linear** in d.

### Python illustration (verified by running it)
```python
def nand(a, b): return not (a and b)        # the ONE primitive brick

def not_(a):    return nand(a, a)           # NOT from NAND
def and_(a, b): return not_(nand(a, b))     # AND from NAND
def or_(a, b):  return nand(not_(a), not_(b))   # OR from NAND (invert both inputs)
def xor(a, b):  return and_(or_(a, b), nand(a, b))  # "either, but not both"

def full_add(a, b, carry_in):
    result = xor(xor(a, b), carry_in)                          # r_k
    carry_out = or_(or_(and_(a, b), and_(a, carry_in)),        # any two bits are 1
                    and_(b, carry_in))
    return result, carry_out

def add_bits(a_bits, b_bits):               # bit lists, LEAST-significant bit first
    n = max(len(a_bits), len(b_bits))
    a_bits = a_bits + [0] * (n - len(a_bits))   # pad with zeros ("if no digit, use 0")
    b_bits = b_bits + [0] * (n - len(b_bits))
    carry, out = False, []                      # c0 = 0
    for a, b in zip(a_bits, b_bits):            # right-to-left, like school addition
        r, carry = full_add(bool(a), bool(b), carry)
        out.append(int(r))
    return out + [int(carry)]                   # final carry becomes the top bit

# 1011 (=11, written LSB-first as [1,1,0,1]) + 0101 (=5 -> [1,0,1,0]) = 10000 (=16)
print(add_bits([1, 1, 0, 1], [1, 0, 1, 0]))     # [0, 0, 0, 0, 1]
```

---

## 3. What to remember (must-know list)

- **Boolean logic**: two values; named for **George Boole**, **1854**.
- **Truth table** = a table listing the output for every possible input combination. A k-input function has **2^k** rows.
- **Digital abstraction** definition + *why* it's used (reliability and simplicity at the cost of information).
- Truth tables for **AND, OR, NOT, XOR, NAND** (above).
- **Composition** examples: `and3 = (and (and A B) C)`; `xor = (and (or A B) (not (and A B)))`.
- **NAND universality** identities (3 lines above). **Not/and/or were demonstrated; the rest left as exercises.**
- **Not requires a source and a clock** in the wine machine (NOT must *create* "true" from "false").
- **Amplifier**: restores weakened values.
- **Binary addition formulas** for r_k and c_{k+1}. Carry = 1 when **at least two** of a_k, b_k, c_k are 1.
- **One-bit adder**: r0 = xor, r1 = and.
- You can implement **addition, subtraction, multiplication, division** with only NAND.
- Scheme special forms `and`/`or` **don't evaluate the second input if the first decides the answer** (footnotes 2–3) — they're *special forms*, not ordinary procedures.

## 4. Exam pitfalls

- **Pitfall 1: Mixing up NAND and XOR.** NAND is false only for (T,T). XOR is false for (T,T) **and (F,F)**.
- **Pitfall 2: "NAND = 'not and'" misread as "and of the nots".** NAND = **not (A and B)**.
- **Pitfall 3: Forgetting that NOT needs a source** (extra energy/wine). It's the only gate in Evans's examples that must *create* a signal.
- **Pitfall 4: Claiming truth tables can define addition.** They only work with finitely many inputs.
- **Pitfall 5: Writing `or` from NAND as `(nand A B)`.** You must **invert both inputs first**: `(nand (not A) (not B))`.
- **Pitfall 6: Carry logic.** Carry is *not* just `a AND b`; once there's a carry-in you need **any-two-of-three**.
- **Pitfall 7: Dropping the answer's "why".** Questions on digital abstraction expect: continuous → discrete, threshold, trade information for reliability.

## 5. Connections to other sections

- **6.1** — logic machines are the "calculating" part of those historical machines.
- **6.3** — Evans says complex operations (like multiplication) are *not* modelled directly in the Turing machine; they're built from simple operations "as shown in the previous section."
- **Ch. 7.4.2** — the **elementary addition algorithm is linear** in digit count; the odometer analysis relies on this.
- **Ch. 1 (Unit 1 §2)** — bits represent numbers, so binary arithmetic = logic on bits.
- **Ch. 3 / 4** — Scheme `if`, `and`, `or`; logical-and defined as `(if a b false)`.
- **Unit 3** — hardware is a **virtual machine layer** below software; logic gates are the bottom layer (see Zhang Reading 3 §1.1 abstract view of a computer system).

## 6. Practice questions (ungraded)

> The official Unit 2 study-guide questions weren't in the uploads, so these are **my own practice items**; not graded or assigned work.

### Model-answer structure for "explain how X can be built/implemented from Y" questions
1. **State the claim** (definition).
2. **Show the building blocks** with a small example or table.
3. **Show the composition/derivation step by step.**
4. **State the significance / limitation.**

### Q1. Explain why NAND is called a "universal" gate. Show how to build NOT and AND from it.

**Model answer.**
*Definition.* A set of gates is **universal** if every Boolean function can be built by composing gates from the set. **NAND** (not-and: false only when both inputs are true) is universal.
*Components.*
1. **NOT:** feed the same input into both inputs: `(not A) ≡ (nand A A)`. Check: A=T gives nand(T,T)=F; A=F gives nand(F,F)=T. ✔
2. **AND:** invert NAND's output: `(and A B) ≡ (not (nand A B))`. ✔
3. **OR:** invert both inputs first, then NAND: `(or A B) ≡ (nand (not A) (not B))`.
4. Since **and, or, not** together can express all Boolean functions (including xor and the adder logic), NAND alone suffices.
*Conclusion.* Because one gate type can build everything, manufacturers can mass-produce NAND gates (Evans: trillions per day in silicon) and compose them into any circuit — including adders for arithmetic.

### Q2. Describe the digital abstraction and why computers use it.

**Model answer.** *Definition:* the digital abstraction maps an (infinite) set of continuous physical values onto just two discrete values by using a threshold. *Components:* (a) wine example: more than half full = true, less = false; (b) electronics: voltage present/absent; (c) trade-off: we throw away information but get simplicity and robustness against noise and spillage; (d) repeated use needs **amplifiers** to restore full-strength values. *Conclusion:* nearly all modern computing machines are built on this abstraction.

### Q3 (worked trace — a *new* example, not from the book). Add 6 + 3 in binary with the algorithm.
6 = `110`, 3 = `011`. LSB-first: a = [0,1,1], b = [1,1,0]. c₀=0.
- k=0: 0+1+0 → r0 = xor(xor(0,1),0)=1; c1 = any two of (0,1,0)? No → 0.
- k=1: 1+1+0 → r1 = xor(xor(1,1),0)=0; c2 = (1 and 1) = 1.
- k=2: 1+0+1 → r2 = xor(xor(1,0),1)=0; c3 = (1 and 1) = 1.
- Final carry 1 → top bit.
Result bits LSB-first [1,0,0,1] = `1001` = **9** ✔.

## 7. Active-recall question

**A NOR gate is true only when *both* inputs are false. Write NOR using `and`, `or`, `not`, then rewrite it using only NAND, and check your answer with a four-row truth table.**
