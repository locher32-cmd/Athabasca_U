# Unit 3 · Evans Chapter 10 — Objects (Object-Oriented Programming)

**Source:** David Evans, *Introduction to Computing*, Ch. 10 (pp. 195–210). **Errata:** on p. 199, before `(ask counter 'adjust! 5)` you must first `(define counter (make-adjustable-counter))`.
**Why it matters:** this is the Unit 3 "Objects and Object-Oriented Programming (OOP)" topic. Expect: define OOP terms, explain encapsulation and inheritance, history (Whirlwind → Sketchpad → Simula → Smalltalk).

---

## Stage 1 — Plain-English mental model (no jargon)

Last chapter's problem: lots of loose jars (data) and lots of loose recipes (procedures) that can reach into any jar. If you want **two** counters you need two jars and two copies of the recipe, and anyone can reach into a jar and mess with it.

**Fix: build a little machine with a sealed lid.** Inside the sealed machine are the jar (the count) and the buttons that work on it ("add one", "reset", "tell me the number"). The only way to touch the jar is to press a button. Want another counter? Build another machine from the same blueprint; each has its **own** private jar.

You press buttons by **sending a message**: "next!", "get-count", "reset!".

Now suppose you want a *fancier* machine, say a counter that can also jump by any amount. Don't redraw the whole blueprint: say "**it's the same as the counter machine, plus one extra button**." If you press a button the fancy machine doesn't have, it **passes the request down** to the plain counter's buttons. That is **reuse by inheritance**: family tree of machines, each only describing what's *different* about it.

The fancy machine can also **replace** a button's behavior (e.g. a counter that refuses to go below zero). When it does, anything that was built on top of that button (like "previous!" which uses "adjust!" which uses "set-count!") automatically gets the new behavior, because machines always look up the button on **themselves first**. That is both the superpower and the danger of this idea: you can't know exactly what a button does in a blueprint without knowing every fancy child blueprint that might replace the buttons it uses.

---

## Stage 2 — Academic & technical translation

### Vocabulary Bridge

| Plain English | Formal term |
|---|---|
| "The sealed machine" | **Object** (an entity that packages **state** and **procedures**) |
| "The private jar inside" | **Instance variable** (state variable stored in the object's application environment) |
| "The buttons" | **Methods** (procedures that are part of an object) |
| "Buttons that just read" / "buttons that change the jar" | **Observers** / **Mutators** |
| "Sealing the lid" | **Encapsulation** (protecting state so it's only manipulated in controlled ways) |
| "Press a button" | **Invoke a method** by **sending a message** to the object |
| "The blueprint" | **Class** (a kind of object; defines possible values and operations) |
| "Machine that builds machines from a blueprint" | **Constructor** (by convention `make-<class>`) |
| "Machine built from a blueprint" | **Instance** of the class |
| "Child blueprint / parent blueprint" | **Subclass / superclass** |
| "Use the parent's buttons" | **Inheritance** (subclass *inherits from* superclass) |
| "Replace a button's behavior" | **Overriding** a method |
| "'This very machine I'm pressing buttons on'" | **self** (called **this** in some languages) |
| "Always start looking on the actual machine" | **Dynamic dispatch** |
| "Style of building programs from machines" | **Object-oriented programming (OOP)** |

### The chapter's framing (opening)
Two problem-solving approaches so far: **functional programming** (decompose into procedures that compose) and **data-centric programming** (model the data, write procedures to manipulate it; extended by mutation). Weakness of both: **data and procedures are separate**. OOP **packages procedures and data together**. Scheme has no built-in objects, so the book **builds an object system from the stateful evaluation rules**; Python gets language support in Ch. 11.

### 10.1 Packaging procedures and state

**10.1.1 Encapsulation.** With a global `counter`, you can only have one counter. A procedure that *creates* an environment gives each call a private variable:

```scheme
(define (make-counter)
  (let ((count 0))
    (lambda () (set! count (+ 1 count)) count)))
```
Each `(make-counter)` creates a new application environment with its own `count` place (Figure 10.1: two counters, separate `count` places). Only the returned procedure can reach it. In Python:

```python
def make_counter():
    count = 0                  # private: lives in this call's own environment
    def next_():
        nonlocal count         # "the count of the enclosing call", like set! on an outer place
        count += 1
        return count
    return next_

c1 = make_counter(); c2 = make_counter()
c1(); c1()
print(c1(), c2())              # 3 1   <- independent private state (encapsulation)
```

**10.1.2 Messages.** Give the object a `message` parameter and select behaviour with `cond` on **Symbols** (`'next!`, `'reset!`, `'get-count`). Symbols are compared with `eq?` in **constant time** (represented internally as small numbers), so they're more efficient than strings and more readable than numbers for choosing behaviors.
* **`cond`** = a compact chain of `if`s; evaluation rule is **recursive** (transformed into an `if` whose alternate is the rest of the `cond`; empty `(cond)` has no value). `else` means `true` in the last clause.
* **`ask`**: `(define (ask object message) (object message))` — makes it *look* like sending a message.
* **Messages with parameters:** the dispatch returns a *method* (a procedure), e.g. `adjust!` takes one value. To pass any number of arguments: `(define (ask object message . args) (apply (object message) args))`. A dot-parameter collects the **remaining operands into a list**; `apply` applies a procedure to a list of values.

**10.1.3 Object terminology** (very testable — see Vocabulary Bridge). Observers: `get-count`. Mutators: `reset!`, `next!`. The constructor `make-counter`; an *instance* of the counter class is what it returns.

```python
# Python gives us classes directly (the book's own Python counter, cleaned up)
class Counter:
    def __init__(self):           # constructor (the book writes __init__)
        self._count = 0           # instance variable (underscore = "private by convention")
    def reset(self):              # mutator
        self._count = 0
    def next(self):               # mutator
        self._count = self._count + 1
    def current(self):            # observer
        return self._count
c = Counter()
c.next(); c.next()
print(c.current())                # 2   ("invoke method" = send message 'current to c)
```
`self` is passed as the first parameter of every method, "similarly to the object system we developed for Scheme."

### 10.2 Inheritance
**Motivation:** a university-simulation game with places, things, people (students, professors). All objects have a name and location; some move or talk. Defining each class from scratch duplicates code and makes global changes painful. So: a **student is a kind of person**; student reuses person's methods and adds its own (choose a major, graduate). **Subclass** = more specialised (student), **superclass** = reused class (person). A class can have **many subclasses but only one superclass** in this book's system (C++ allows several; the book says that can be ambiguous). A class may be both a subclass and a superclass (person is a subclass of movable-object and a superclass of student and professor; Figure 10.2). If a method isn't defined by the subclass, the **superclass's** is used, continuing **up the chain** (student → person → movable-object → sim-object).

**10.2.1 Implementing subclasses.**
```scheme
(define (make-sub-object super subproc)
  (lambda (message)
    (let ((method (subproc message)))
      (if method method (super message)))))
```
Ask the subclass first; if it returns *false* (no such method), ask the superclass.
* **self:** `(define (ask object message . args) (apply (object message) object args))` → **every method takes the `self` object as first parameter** so the object stays itself as the request moves up the chain.
* Subclass code can't see the superclass's instance variables, so the counter provides **`set-count!`** and everyone uses it instead of `set!` on `count` directly (the "reasons that will become clear later").
* **Counter hierarchy (Figure 10.3):** `counter` (get-count, set-count!, reset!, next!) → `adjustable-counter` (adjust!) → `reversible-counter` (previous!) → `positive-counter` (overrides set-count!).

**10.2.2 Overriding.** A subclass method **replaces** the superclass's: `positive-counter` overrides `set-count!` to raise "Negative count" if the value `< 0`. To still call the original, add a **`get-super`** message returning the superclass object: `(ask (ask self 'get-super) 'set-count! val)`.

**Trace of `(ask poscount 'previous!)`** (the book's key example): `positive-counter` has no `previous!` → asks `reversible-counter`, which defines it as `(ask self 'adjust! -1)` — and `self` is the **positive-counter** → `adjust!` found in `adjustable-counter` → calls `(ask self 'set-count! ...)` → `set-count!` found **first in positive-counter** (the override!) → error "Negative count" when value would be −1.

**Dynamic dispatch** = *which method runs depends on the actual `self` object*, not on where the calling code is written. **Benefit:** same code, many behaviours (expressiveness). **Danger:** you cannot say what `previous!` in `reversible-counter` does without knowing what `adjust!` does in **all possible subclasses**.

```python
class Counter:                      # superclass
    def __init__(self): self._count = 0
    def get_count(self): return self._count
    def set_count(self, v): self._count = v
    def next(self): self.set_count(self.get_count() + 1)   # always goes through set_count

class AdjustableCounter(Counter):   # inherits everything from Counter
    def adjust(self, v): self.set_count(self.get_count() + v)

class ReversibleCounter(AdjustableCounter):
    def previous(self): self.adjust(-1)

class PositiveCounter(ReversibleCounter):
    def set_count(self, v):         # OVERRIDES the superclass method
        if v < 0:
            raise ValueError("Negative count")
        super().set_count(v)        # like (ask (ask self 'get-super) 'set-count! v)

p = PositiveCounter()
p.next()          # next() is found in Counter, but its set_count call dispatches to PositiveCounter's (dynamic dispatch)
p.previous()      # count 1 -> 0, allowed
try:
    p.previous()  # would be -1 -> the OVERRIDDEN set_count raises the error
except ValueError as e:
    print(e, p.get_count())   # Negative count 0
```

### 10.3 Object-oriented programming — history (this is the "names and dates" part)
| Who / what | When | Why it matters |
|---|---|---|
| **US Navy / Project Whirlwind** (MIT) | WWII idea; first Whirlwind designed **1947**, operational by **1950** | Wanted a general **flight simulator**; led by **Jay Forrester** to use a programmable **digital** (not analog) computer; needed **interactive** use, whereas before all digital computers were **batch processors** (punch cards). Forrester invented **magnetic-core memory** (stores a bit using magnetic polarity) because vacuum-tube electrostatic memory was too slow/unreliable. |
| ENIAC | operational **1946** | Learned about by Forrester |
| **Ken Olsen** | after Whirlwind | Led transistor version → **TX-2**; founded **Digital Equipment Corporation (DEC)** (later bought by Compaq) |
| **Ivan Sutherland** | **1963** thesis | **Sketchpad**: first program with an **interactive graphical interface**, light pen, designed around **objects** and operations on them; on the TX-2 |
| **Douglas Engelbart** | **1968** | "Mother of all demos" (networked, graphical, interactive system); with Bill English invented the **mouse** |
| **Simula** — Kristen Nygaard and Ole-Johan Dahl (Norway) | **1960s** | **First language to support objects**; designed for **simulations**; packaged data + procedures; **subclasses via inheritance** |
| **Alan Kay** | grad school at Utah **1966** | Saw Simula's structures were like Sketchpad instances → "divide it up into little computers"; designed **Smalltalk** at **Xerox PARC**, a hand-held learning computer for children (**Dynabook**, 1972 paper) |
| **Smalltalk** | — | First widely used OO language; **everything is an object; all computation is sending messages** (`1 + 2` = send message `+ 2` to object `1`) |

Today nearly all widely used languages support OOP in some form (e.g. Python's `class`). Quote to recall (Kay): *"The best way to predict the future is to invent it."*

### 10.4 Summary (the chapter's thesis)
An **object** packages state with the procedures that manipulate it; this lets us **encapsulate** state. **Inheritance** lets one class reuse or override another's methods. Programming by modelling the problem with objects and inheritance is **OOP**.

---

## What to remember

1. **Object** = packages **state + procedures**. **Instance variables** = state; **methods** = procedures; **observers** read, **mutators** change.
2. **Encapsulation** = protecting state so it can only be manipulated in controlled ways (via the object's methods).
3. **Message passing**: you *invoke a method* by sending the object a **message**. `ask` does this.
4. **Class** = a kind of object (like a data type); **constructor** = procedure creating instances (`make-<class>`).
5. **Inheritance**: subclass reuses (and may extend/override) superclass methods. **Subclass** more specialised; **superclass** reused. This system: **one superclass per class**, many subclasses.
6. **Overriding** = subclass replaces a superclass method. `get-super` lets overridden code call the original.
7. **self** (this): the object a method was invoked on; passed to every method.
8. **Dynamic dispatch**: method used depends on the actual self object; powerful but makes reasoning hard.
9. **OOP**: solving problems by modelling with objects; solves the separate-data-and-procedures weakness of functional & data-centric styles.
10. **History**: Whirlwind (1947/1950, Jay Forrester, interactive, magnetic-core memory) → **Sketchpad** (Sutherland) → Engelbart's 1968 demo → **Simula** (Nygaard & Dahl, first OO language) → **Smalltalk** (Alan Kay, Xerox PARC; everything's an object).
11. Symbols: compared in **constant time** with `eq?`; better than strings or numbers for message names.
12. Methods in Scheme object system take **self first**; counter subclasses must go through **set-count!**.

## Exam pitfalls

* **Class vs. object.** Class = blueprint/kind; object (instance) = the thing built. Constructors build instances.
* **Encapsulation ≠ inheritance.** Encapsulation = hiding/protecting state; inheritance = reusing/extending behaviour. Define both separately and give an example of each.
* **Overriding vs. overloading.** Overriding is replacing an inherited method in a subclass (this chapter). Don't call it overloading.
* **Direction of arrows / terms.** Subclass **inherits from** superclass; arrows in Figure 10.2 point from subclass to superclass.
* **Which class's method runs?** Start at the **actual object's class** and go **up**; first definition found wins (dynamic dispatch).
* **Simula vs. Smalltalk.** Simula = first language with objects (simulation, Norway); Smalltalk = first *widely used* OO language, everything is an object (Alan Kay).
* **Mixing Whirlwind's role.** Whirlwind was about an interactive flight simulator and magnetic-core memory, not OOP itself; the link to OOP is through interactivity → Sketchpad → Simula/Smalltalk.
* **Subclass can't access superclass instance variables directly** in this system → use getter/setter methods; this is why `set-count!` exists.
* **Reading 2 says OOP languages (C#, VB, C++, Java) were designed primarily for imperative/procedural programming** — don't classify OOP as declarative.

## Connections to other sections

* **Ch. 9 Mutation:** objects are built *on* mutation + environments; they tame mutation's complexity by limiting who can touch state.
* **Reading 2:** OOP is an imperative-style technique; Python supports classes, objects, inheritance, polymorphism.
* **Ch. 11:** Python's `class` is used to implement `Environment`, `Procedure`, and `Thunk` objects; the interpreter's frames are the same environments you traced here.
* **Unit 1 Data & Abstraction:** classes are the OOP form of **abstraction** — hide details, expose an interface; **ADTs** are the abstract-data-type view of the same idea.
* **Unit 4 Graphics / GUIs:** windows, files, folders, games are classic OOP modelling domains (the chapter's examples).

## Study questions (UNGRADED practice only)

> My own practice questions (official Unit 3 guide not uploaded). For learning only — not graded work.

### Q1. Explain encapsulation and how an object achieves it. Give an example.
**Model answer.** *Definition:* encapsulation is protecting state so that it can be manipulated only in controlled ways. *Components with example:* (i) the state (instance variable `count`) is stored in an environment created when the object is built; (ii) only the methods (`next!`, `reset!`, `get-count`) defined inside that environment can access it; (iii) each object has its own copy, so two counters don't interfere. Contrast: a global `counter` can be changed by any code. *Conclusion:* encapsulation makes programs more robust and manageable by hiding implementation details behind a method interface.

### Q2. What is inheritance? Explain subclass, superclass, overriding and dynamic dispatch using the counter hierarchy.
**Model answer.** *Definition:* inheritance lets a subclass reuse the methods of a superclass. *Components:* `adjustable-counter` is a subclass of `counter` (adds `adjust!`); `reversible-counter` adds `previous!`; `positive-counter` **overrides** `set-count!` to forbid negatives and calls the original through `get-super`; **dynamic dispatch** means `previous!` calling `(ask self 'adjust! -1)` ends up using positive-counter's overridden `set-count!` because `self` is a positive-counter. *Conclusion:* inheritance gives a lot of behaviour with little code, but dynamic dispatch means a method can't be fully understood without knowing all subclasses.

### Q3. Define OOP and trace its historical development.
**Model answer.** *Definition:* programming style where programs are broken into objects that combine state and procedures, used to model a problem or simulated world. *History:* Whirlwind (interactive, 1947/1950, Forrester, magnetic-core memory) → TX-2 → Sketchpad (Sutherland, 1963, first interactive graphical program, object-based) → Simula (Nygaard & Dahl, 1960s, first language with objects and inheritance) → Alan Kay's Smalltalk (Xerox PARC; everything is an object, messages). *Conclusion:* now built into nearly all major languages.

### Q4. Why are objects an improvement over functional and data-centric approaches?
**Model answer.** Both earlier approaches separate data from procedures. Objects package them (state + methods), hide state (encapsulation) and reuse behavior (inheritance), which helps manage the complexity that mutation introduced.

---

## Active-recall question

Using the Python `Counter` / `AdjustableCounter` / `PositiveCounter` code above: suppose you create `p = PositiveCounter()` and call `p.next()` once. In your own words, list **in order** every method that runs (and in which class each one is defined), and explain which step is an example of **dynamic dispatch**.
