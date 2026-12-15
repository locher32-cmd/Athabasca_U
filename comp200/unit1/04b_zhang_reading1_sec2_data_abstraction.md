# Section 4 (part b) - Zhang, Reading 1, Section 2: Data and Abstraction

**Source:** Zhang, *Introduction to Computer Science*, Reading 1, Section 2 (pp. 6-14). Study Guide Section 4.

**Guide objectives:** describe the roles of abstraction; define and analyze ADTs; define/analyze ADT behaviour with pseudocode; validate the behaviour of **Stack** and **Array** ADTs with case analysis.

---

## 1. Stage 1 - Plain-English mental model

**Abstraction = using something without knowing how it works inside.** A music-player has Play, Pause, Next. You never see how files are found, how sound is decoded, or how the speaker is driven. The buttons are a *simple front* over a *complicated back*. A **name** ("Play") is the handle that lets you use the complicated thing.

**Why it matters (the four payoffs):**
- **Manageable:** your head can only hold so much, so you stack simple fronts on top of complicated backs, layer on layer.
- **Swappable (modularity/maintainability):** a mechanic can replace the engine without changing the steering wheel.
- **Reusable:** the same front can be used in many cars (software libraries).
- **Safer (security):** details you can't see, you can't poke at.

**Three kinds of hiding:**
1. Hide *how data is stored* (data abstraction).
2. Hide *how a task is carried out* (procedure abstraction - a named recipe).
3. Hide *how the flow of steps is arranged* (control abstraction - `if`, `for`, `while`, `sort()`, map/filter).

**Stack = a pile of plates.** You can only add to the top and take from the top. The last plate you put on is the first one you take off. A stack is defined *by what you can do* (put on, take off, look at the top, ask "is it empty?", ask "how many?"), not by *what it is built from* (a spring-loaded dispenser or a neat pile - from outside they behave the same).

**Array = a row of numbered lockers.** Same-size lockers in a row; each has a number (starting at **0**). You can go straight to locker 3 because the position is computed from the number. Operations: create the row, put something in locker i, read locker i, ask how many lockers.

**ADT = a "menu of operations" with a promise about what each does, and no mention of how the kitchen makes it.**

---

## 2. Stage 2 - Academic & technical translation

### 2.1 Abstraction (Zhang 2.1)

- **Abstraction** = a fundamental concept for **managing complexity**, letting programmers focus on high-level functionality without being bogged down in details. It applies to **data types** and **procedures**; in programming it means creating **functions, data structures or models that encapsulate core functionality without revealing unnecessary details**.
- **Example:** a smartphone **music player** - Play, Pause, Next, Previous hide file access, audio decoding, and hardware use.
- **Two definitional sentences to memorise:**
  - *"Abstraction is a way of hiding details by giving things names."*
  - *"We use abstraction to manage complexity."*
- **Layers of abstraction:** each layer relies on lower-level details without exposing them; reduces **cognitive load**. Example: a database abstraction layer with simple `query`/`update` functions hides connection protocols.
- **Good abstractions** hide unnecessary details so they can be used to build complex systems without understanding all details at once; they **reveal only what is required for immediate use**.
- **Roles of data abstraction** (the "roles of abstraction" objective): **modularity, maintainability, reusability, security.**
  - *Modularity:* systems easier to manage, develop, scale.
  - *Maintainability:* implementation changes (data structure/algorithm) don't affect dependent modules.
  - *Reusability:* abstract interfaces -> reusable components (**software libraries**).
  - *Security:* hiding internal details limits exposure of vulnerabilities.

### 2.2 Fundamental abstractions in programming languages (Zhang 2.2)

**Data abstraction** (definition): separating the **abstract properties** of a data type from the **concrete details of its implementation**; focusing on **what** an operation does rather than **how**. Mechanisms: **ADTs, classes, interfaces, APIs**.

**Multilevel view of how data abstraction is implemented:**

| Level | Idea | Detail |
|---|---|---|
| **Abstract Data Types (ADTs)** | **Mathematical models of a data structure that define operations on data without specifying how they are implemented** | Examples: **Stacks, Queues, Lists, Trees** |
| **Classes and objects (OOP)** | A **class** is a **blueprint**; **objects** are instances; **encapsulation** bundles data + methods and hides internal state behind a defined interface | See Unit 3 |
| **Interfaces and APIs** | **API = Application Programming Interface.** "Application" = any software with a distinct function; an interface = a **contract of service** between two applications defining how they communicate using **requests and responses** | Abstract the functionality of a component |

**Three structural abstractions:**

1. **Data abstraction** - define complex data via simpler representations and operations. Parts: **encapsulation** (bundle data and operations, restrict access), **ADTs** (e.g., stack: push/pop/peek without revealing array vs linked list), **classes and objects**.
2. **Procedure abstraction** - a sequence of instructions encapsulated as a **procedure/function/method**. Key aspects: **function signature** (name, input parameters, return type - tells what it does and how to use it, hides how), **reusability**, **modularity**.
3. **Control abstraction** - define and use control mechanisms without specifying how they work in detail.
   - **Functions and procedures** (e.g., calling `sort()` hides the algorithm - sorting is covered in later chapters).
   - **Conditional and iterative constructs** (`if`, `for`, `while`) express branching/repetition without writing low-level jumps.
   - **Higher-order functions** = functions that take functions as arguments or return functions. Evans Section 3.6 introduces them with Scheme. Example: **MapReduce** - a programming model for processing big data sets with a parallel, distributed algorithm on a cluster; a program = a **map** procedure (filtering/sorting; applies an operation to each item) + a **reduce** method (summary/aggregation); **Filter** removes unwanted data by criteria.

### 2.3 Case analysis of data abstraction: the Stack ADT (Zhang 2.3)

- **Stack** = collection following **Last In, First Out (LIFO)**. Items are **pushed** onto the top and **popped** from the top. In Fig 1-1, items 1, 2, 3, 4 are pushed; **4 was pushed last so is popped first**.

**Core operations:**

| Operation | Behaviour |
|---|---|
| **Push** | Add an item to the top |
| **Pop** | Remove **and return** the top item |
| **Peek (Top)** | Return the top item **without removing** it |
| **IsEmpty** | True if the stack has no items |
| **Size** | Number of items |

**Pseudocode (Figure 1-2: stack implemented with an array)** - read it carefully, it is the template for your pseudocode answers:
```
Class Stack
  Private:
    items = []                      // array that stores stack items
  Method push(item)
    items.append(item)              // adds to END of array = TOP of stack
  Method pop()
    if this.isEmpty()
      return "Stack is empty"       // error/exception handling for empty stack
    else
      return items.pop()            // removes and returns last item (top)
  Method peek()
    if this.isEmpty()
      return "Stack is empty"
    else
      return items[-1]              // returns last item without removing it
  Method isEmpty()
    return len(items) == 0          // True if no items
  Method size()
    return len(items)               // number of items
End Class
```
**Reading the template:** (a) `Private:` data is hidden (**encapsulation**); (b) each method is one ADT operation; (c) **empty-stack case** is handled in `pop` and `peek` (error/exception handling = **defensive programming**); (d) the comments tell *what* each line achieves.

**Case analysis (how to "validate the behaviour" - the guide's objective).** Test the ADT on representative **cases**:

| Case | Operation | Expected |
|---|---|---|
| Empty stack | `isEmpty()` | true; `size()` = 0 |
| Empty stack | `pop()` / `peek()` | error message "Stack is empty"; stack unchanged |
| Push 1, 2, 3 | `peek()` | 3; size 3; stack unchanged |
| After the pushes | `pop()` | 3 (then 2, then 1) - **LIFO order** |
| After popping all | `isEmpty()` | true |
| Push after pop | `push(9)`; `peek()` | 9 |
Each case checks one property; together they validate the LIFO behaviour, the empty-case handling, and that `peek` doesn't change state while `pop` does.

### 2.4 Case analysis: the one-dimensional Array ADT (Zhang 2.3)

- **Array** = data structure of a collection of elements of the **same memory size**, each identified by an **array index (key)**; the **position of an element is computed from its index by a mathematical formula**. Simplest = **linear (one-dimensional) array**.
- Indices start at **0** (Fig 1-3: five elements, each with an index and value).
- Scheme has no native arrays like C/Python, but has **vectors**, used to simulate them.

**Operations:** **Create** (specified size/initial value), **Set** (value at index), **Get** (value at index), **Length**.
```scheme
(define (create-array size initial-value) (make-vector size initial-value))
(define (set-array array index value)     (vector-set! array index value))
(define (get-array array index)           (vector-ref array index))
(define (array-length array)              (vector-length array))
```
Demo (Fig 1-5): create size 5 filled with 0; set indices 0-4 to 8, 5, 3, 9, 7; `(get-array my-array 3)` -> **9**; `(array-length my-array)` -> **5**.
**Key point (Zhang):** "Each function abstracts away the details of vector operations... This example showcases how **data abstraction and procedure abstraction** can be used to implement ADTs."

**Array case analysis:** create(5, 0) -> all zeros, length 5; set(2, 3) then get(2) -> 3 while others stay 0; get(index 3) after set(3, 9) -> 9; **boundary case:** index 5 on a length-5 array is out of range (indices are 0-4) - an ADT should specify what happens (error).

### Vocabulary Bridge

| Plain-English phrase | Formal term |
|---|---|
| "Simple front, complicated back" | **Abstraction / interface vs implementation** |
| "Handle you can use without knowing the inside" | **Name / function signature / interface** |
| "Layers of simple fronts" | **Layers of abstraction** |
| "Menu of operations, no kitchen details" | **Abstract Data Type (ADT)** |
| "Pile of plates" | **Stack (LIFO)** |
| "Put on / take off / look at top" | **Push / Pop / Peek** |
| "Row of numbered lockers" | **Array (index, element)** |
| "Hide the guts and allow only the buttons" | **Encapsulation** |
| "The contract between two programs" | **API (Application Programming Interface)** |
| "Recipe with a name" | **Procedure abstraction (function/method)** |
| "Flow-of-steps shortcuts" | **Control abstraction (`if`, `for`, `while`, higher-order functions)** |
| "Apply to each / keep some / summarise" | **Map / Filter / Reduce (MapReduce)** |
| "Run through typical scenarios to check" | **Case analysis / validation** |

### Commented Python snippet - a Stack ADT and an Array ADT

```python
class Stack:                              # ADT: only operations are public
    def __init__(self):
        self._items = []                  # private storage (array/list); callers don't touch it

    def push(self, item):                 # add to the top (END of the list)
        self._items.append(item)

    def is_empty(self):
        return len(self._items) == 0      # True when no items

    def pop(self):                        # remove AND return top
        if self.is_empty():
            return "Stack is empty"       # empty-case handling (as in Figure 1-2)
        return self._items.pop()

    def peek(self):                       # return top WITHOUT removing
        if self.is_empty():
            return "Stack is empty"
        return self._items[-1]

    def size(self):
        return len(self._items)

# Case analysis as tests of the ADT's behaviour
s = Stack()
assert s.is_empty() and s.size() == 0 and s.pop() == "Stack is empty"
for x in (1, 2, 3):
    s.push(x)
assert s.peek() == 3 and s.size() == 3    # peek does not change the stack
assert [s.pop(), s.pop(), s.pop()] == [3, 2, 1]   # LIFO order

# The same ADT could be rewritten with a linked list inside; the tests above still pass.
# That is exactly what "separating abstract properties from implementation" means.

# One-dimensional array ADT: create / set / get / length (indices start at 0)
def create_array(size, initial): return [initial] * size
def set_array(a, i, v):          a[i] = v
def get_array(a, i):             return a[i]
def array_length(a):             return len(a)
a = create_array(5, 0)
for i, v in enumerate([8, 5, 3, 9, 7]): set_array(a, i, v)
print(get_array(a, 3), array_length(a))   # 9 5
```

---

## 3. What to remember

- **Abstraction** = "hiding details by giving things names"; used "to manage complexity"; good abstractions reveal only what is needed.
- **Four roles/benefits of data abstraction:** modularity, maintainability, reusability, security.
- **Three fundamental abstractions in programming languages:** data, procedure, control.
- **Multilevel implementation of data abstraction:** ADTs -> classes/objects -> interfaces/APIs.
- **ADT** = mathematical model of a data structure defining operations without implementation. Examples: **Stacks, Queues, Lists, Trees**.
- **API** = Application Programming Interface = contract of service using requests and responses.
- **Procedure abstraction aspects:** function signature, reusability, modularity.
- **Control abstraction:** functions, `if`/`for`/`while`, higher-order functions (MapReduce: map, reduce, filter).
- **Stack:** LIFO; operations **Push, Pop, Peek (Top), IsEmpty, Size**; pop/peek on empty -> error handling.
- **Array:** same-size elements, **index starting at 0**, position computed by formula; operations **Create, Set, Get, Length**; simulated in Scheme by **vectors** (`make-vector`, `vector-set!`, `vector-ref`, `vector-length`).
- **Validation by case analysis:** empty, one item, many items, boundary/error cases.

## 4. Exam pitfalls

- **Defining an ADT by its implementation** ("a stack is an array"). An ADT is defined by its **operations and their behaviour**; array is just *one* implementation.
- **Mixing up pop and peek** (peek doesn't remove).
- **Saying FIFO for a stack** (that's a queue).
- **Forgetting empty-stack handling** in pseudocode, or forgetting to say what `pop` returns.
- **Off-by-one on arrays:** first index is **0**, last is length - 1.
- **Using "abstraction" and "encapsulation" as synonyms.** Encapsulation = bundling + hiding data; abstraction = presenting a simplified interface (encapsulation is one means to achieve it).
- **No example.** Always attach a concrete example (music player, stack, API).
- **Pseudocode with no comments or side notes.** The Athabasca pseudocode style annotates each line - match it.

## 5. Connections

- **Evans Ch 5:** lists/pairs, tagged lists and the `board-` procedures are data abstraction in practice; `list-map` / `list-filter` / `list-accumulate` = Map / Filter / Reduce.
- **Evans Ch 4:** higher-order procedures (`fcompose`); the **evaluation stack** is a Stack (LIFO) at work; the RTN **stack** from Ch 2 too.
- **Section 1:** abstraction is one of the four CT foundations; **Section 2** (Evans Ch 1): "abstraction is the primary tool for managing the limit of the human mind."
- **Unit 2:** efficiency of operations on stacks/arrays/lists; **Unit 3:** OOP (classes, encapsulation, inheritance); **Unit 4:** APIs, layers, virtual machines are abstraction layers (Reading 3, Fig 3-1).

## 6. Study questions - ungraded practice

### Q1. "What are the abstract data types (ADTs)?"

**Answer structure:** (1) definition; (2) key characteristics (operations defined, implementation hidden); (3) examples with their operations; (4) benefits; (5) relation to classes/APIs; (6) conclusion.

**Model answer.**
An abstract data type (ADT) is a mathematical model of a data structure that defines the operations that can be performed on the data, and the behaviour of those operations, without specifying how they will be implemented. It therefore separates the *abstract properties* of a data type from the *concrete details* of its implementation: programmers focus on what an operation does rather than how.

Common examples are stacks, queues, lists and trees. A stack, for instance, follows the Last-In-First-Out principle and supports push, pop, peek, isEmpty and size; it does not reveal whether it is stored in an array or a linked list. A one-dimensional array ADT supports create, set, get and length.

ADTs provide modularity (the implementation can change without affecting users), maintainability, reusability and security (internal details are hidden). They sit at the data-structure level of a multilevel view of data abstraction, beneath classes and objects (which bundle data and methods and hide internal state) and interfaces/APIs (contracts specifying how components interact).

In conclusion, an ADT specifies *what* a data structure does, not *how*, allowing programmers to use it without understanding its implementation.

### Q2. "How do you use pseudocode to define a higher-order procedure?"

**Answer structure:** (1) define higher-order procedure; (2) say what pseudocode must show: **name, parameters (including procedure-typed parameters), body, return value (possibly a procedure)**; (3) give a pseudocode example with side notes; (4) explain how it behaves for two different arguments; (5) benefit/conclusion.

**Model answer (worked on a different example from the graded assignment).**
A higher-order procedure takes one or more procedures as inputs or returns a procedure as its output. In pseudocode we define it exactly like any procedure, but one parameter (or the return value) is itself a procedure.

```
PROCEDURE APPLY-TWICE(f, x)          // f is a PROCEDURE passed in as an input
    first  <- f(x)                   // apply f once
    second <- f(first)               // apply f again to the result
    RETURN second
END PROCEDURE

PROCEDURE MAKE-ADDER(n)              // returns a PROCEDURE as its output
    PROCEDURE ADDER(y)               // inner procedure remembers n
        RETURN n + y
    END PROCEDURE
    RETURN ADDER
END PROCEDURE
```
*Side notes:* `APPLY-TWICE(DOUBLE, 3)` gives 12 while `APPLY-TWICE(INC, 3)` gives 5 - the same code behaves differently depending on the procedure supplied. `add3 <- MAKE-ADDER(3)` then `add3(4)` gives 7. In conclusion, pseudocode defines a higher-order procedure by naming it, listing its parameters (marking those that are procedures), describing the body step by step, and stating what it returns; the benefit is generality and reuse.

### Q3. "How do you use pseudocode to define an ADT function?"

**Answer structure:** (1) state the ADT and the operation's **purpose/behaviour**; (2) give the **signature** (name, inputs, output); (3) list **preconditions/edge cases** (e.g., empty); (4) write the pseudocode **inside the class** so the data stays private; (5) add **side notes** on each step; (6) validate with **case analysis**; (7) conclude (what is hidden, what is exposed).

**Model answer (worked on a different ADT - a Queue - so you can copy the *method*, not an answer).**
An ADT function is one operation of an abstract data type, specified by its behaviour and written inside a class that keeps the data private. For a Queue ADT (First-In-First-Out) we define `enqueue` and `dequeue`:

```
Class Queue
  Private:
    items = []                         // hidden storage

  Method enqueue(item)                 // behaviour: add item at the BACK
    items.append(item)

  Method dequeue()                     // behaviour: remove and return item at the FRONT
    if this.isEmpty()                  // edge case first
      return "Queue is empty"
    else
      return items.removeAt(0)         // front is index 0

  Method isEmpty()
    return len(items) == 0
End Class
```
*Side notes / case analysis:* enqueue 1, 2, 3 then dequeue gives 1 (FIFO, opposite of a stack's LIFO); dequeue on an empty queue returns the message and changes nothing; `isEmpty` is true again after three dequeues. Users call only `enqueue`, `dequeue` and `isEmpty`; whether `items` is an array or a linked list could change without affecting them. In conclusion, an ADT function is defined by its name and signature, an explicit specification of its behaviour including edge cases, and pseudocode with explanatory notes that hides the internal representation.

> **For the graded assignment (Assignment 1, Parts III-IV)** see `05_assignment1_concept_coaching.md`: it tells you which notes to use and gives *method*, not answers.

## 7. Active-recall question

> **Explain-back + trace.** (a) In three sentences, explain to a friend with no CS background what an ADT is, using the pile-of-plates analogy, then restate it formally. (b) A stack starts empty. Operations: push(5), push(7), pop(), push(2), peek(), size(). Give the value returned by each operation that returns something and the final contents of the stack from bottom to top. (c) Name one reason a programmer might replace an array-based stack with a linked-list-based stack, and say what part of the program should *not* need to change.
