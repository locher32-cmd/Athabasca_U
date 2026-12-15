# Section 2 (part b) - Evans Chapter 2: Language

**Source:** Evans, *Introduction to Computing*, Chapter 2 (pp. 19-33). Study Guide Section 2.

**Guide objectives this chapter serves:** explain the concept of a recursive transition network (RTN); use RTNs to model computing procedures. (Study Question 4: "How can you use RTNs to define and analyze recursive procedures?")

---

## 1. Stage 1 - Plain-English mental model

**What is a language?** A language is just a *deal* between two sides: "when I show you *this* mark or sound, it means *that*." A traffic light is a tiny language: green = go, yellow = caution, red = stop.

**Why a list isn't enough.** You could write the deal as a table, one row per message. But a table has a fixed number of rows, so it can never say anything *new*. A real language can say *endlessly many* things (you've said sentences nobody has ever said before). So the language needs **rules for building new messages out of old pieces**, not a bigger table.

**Three ingredients of any rich language:**
1. **Smallest meaningful bits** (the Lego bricks): can't be split into smaller bits that still carry meaning.
2. **Ways to snap bricks together** (the connecting rules): from bricks you get words, from words you get sentences.
3. **Ways to give something a short nickname** (like "it", "they"): lets you refer to something long without repeating it.

**RTN = a subway map for sentences.** Picture a map of stations joined by one-way tracks. Each track has a word printed on it. You start at the "Start" station and ride until you reach a "Final" station, reading out every word on the tracks you took. Whatever you read out is a legal sentence. Add *a track that loops back to an earlier station* ("and") and now you can ride around the loop as many times as you like, so the map generates **infinitely many** sentences from a tiny drawing.

**Sub-maps.** Instead of printing a word on a track, you can print the *name of another map* ("Noun"). When you ride that track you hop onto the Noun map, ride it to its end, then hop **back** to where you were. To remember where to hop back to - when maps can contain maps containing maps - you keep a **stack of sticky notes** (like a pile of cafeteria trays): you only ever touch the top one.

**Grammar = a "swap" rulebook.** Another way to say the same thing: start with the word "Sentence." Then follow rules like "you may swap *Sentence* for *Noun Verb*," "you may swap *Noun* for *Alice* or *Bob*." Keep swapping until nothing swappable is left. What remains is a legal sentence. Writing the swap rules is shorter than drawing a map and it is exactly as powerful.

**The stopping rule.** A swap rule that says "swap *MoreDigits* for *Digit MoreDigits*" forever would never end. You also need a rule that allows swapping it for *nothing*. That one rule is what makes a repeating definition **useful** instead of **circular**.

---

## 2. Stage 2 - Academic & technical translation

### 2.1 Surface forms and meanings (Evans 2.1)

- **Language** = a set of **surface forms** and **meanings**, plus a **mapping** between them. Surface forms can be anything perceivable (sounds, drum beats, gestures, pictures, text).
- **Natural language** = spoken by humans (English, Swahili); very complex, evolved over thousands of years. Evans focuses on **designed languages** (e.g., for expressing procedures to be executed by computers).
- **Textual language:** surface forms are linear sequences of characters. **String** = a sequence of zero or more characters. **Alphabet** = the finite set of symbols characters are drawn from.
- **Table of <Symbol, Meaning> pairs** works only for **trivial** systems (e.g., traffic lights): number of meanings is limited by the table, and you can't express new meanings.
- **Languages and infinity:** a useful language must express **infinitely many meanings**, so it must be able to **generate new surface forms** with a **finite** description. Repeating patterns like "1, 2, 3, ..." do this. The natural numbers can encode any countable set of meanings (Ch. 1), but the mapping is too unnatural to be a useful language.

### 2.2 Language construction (Evans 2.2) - the three components

| Component | Definition | Natural-language example | Programming example (coming in Ch 3) |
|---|---|---|---|
| **Primitives** | The smallest units of meaning; cannot be broken into smaller parts whose meanings combine to give the unit's meaning (in natural languages, **morphemes**) | *anti*, *freeze* | numbers, `true`, `+` |
| **Means of combination** | Rules for building new elements from simpler ones | adding *anti-* to *freeze* -> *antifreeze* | application expressions `( + 1 2 )` |
| **Means of abstraction** | Give a simple name to a complex entity | pronouns: *she, it, they* | `define` (Ch 3) |

- Primitives are about **meaning, not surface form**: *anti* has four letters and two syllables, but those parts carry no meaning; so *anti* is a primitive.
- Natural-language abstraction (pronouns) is **limited and ambiguous** ("it" in a sentence can be unclear); programming languages need means of abstraction that are **powerful and unambiguous**.

### 2.3 Recursive Transition Networks - RTNs (Evans 2.3)

**Definition.** An **RTN** is a **graph of nodes and edges**.
- Edges are labelled with **output symbols** (the **primitives**); the node/edge structure is the **means of combination**.
- One node is the **start node** (arrow pointing in); one or more are **final nodes** (inner circle).
- A string is **in the language** if **there exists some path from the start node to a final node** whose edge labels produce the string.

**Examples from the chapter:**
- Fig 2.1: Noun --(Alice | Bob)--> Verb --(jumps | runs)--> S(final). Four paths -> four strings: "Alice jumps", "Alice runs", "Bob jumps", "Bob runs".
- RTNs are more efficient than listing strings; adding one edge ("Colleen") adds **two** new strings (Colleen jumps, Colleen runs) because it multiplies with the two verbs.
- **Cycles = infinite languages.** Fig 2.2 adds an "and" edge from the final node back to Noun, allowing "Alice runs and Bob jumps and Alice jumps ..." - **this is where "recursive" comes from**: once a graph has a cycle, there are infinitely many paths.

**Subnetworks.**
- Edge labels can be **terminals** (just output the symbol) or the **name of a subnetwork**, identified by the name of its **starting node**.
- Following a subnetwork edge: **jump** to the subnetwork's start node, follow any path to a final node, then **jump back** to complete the original edge.
- Fig 2.3 describes the same language as Fig 2.1, using subnetworks for Noun and Verb. Fig 2.4 gives an **alternate Noun subnetwork** where the Noun network itself contains an edge labelled **Noun** (recursion!), producing "Alice and Bob" or "Alice and Bob and Alice."

**Tracking paths with a stack.** With subnetworks you must remember where to return, possibly through many nested levels, so a **stack** is used (cafeteria-tray analogy): **push** a tray on top; **pop** the top tray off; only the top is accessible. The top of the stack is the **next node to process**.

**The RTN traversal procedure (Evans 2.3; memorise the shape):**
1. Initially **push the start node** on the stack.
2. If the **stack is empty, stop**. Otherwise **pop** a node N.
3. If N is a **final node**, return to step 2.
4. **Select an edge** starting from N; call its destination **D** and its output symbol **s**.
5. **Push D** on the stack.
6. If **s is a subnetwork, push node s** on the stack. Otherwise **output s** (a terminal).
7. Go back to step 2.

**Worked trace - generating "Alice runs" with Fig 2.3** (stack shown top-first):

| Step | Pop (N) | Action | Stack after | Output |
|---|---|---|---|---|
| 1 | - | push Sentence | [Sentence] | |
| 2 | Sentence | edge labelled Noun -> D = S1; push S1, then push Noun (subnetwork) | [Noun, S1] | |
| 3 | Noun | choose edge "Alice" -> D = EndNoun; push EndNoun; output Alice | [EndNoun, S1] | Alice |
| 4 | EndNoun | final node -> nothing to push | [S1] | |
| 5 | S1 | edge labelled Verb -> D = EndSentence; push EndSentence, then Verb | [Verb, EndSentence] | |
| 6 | Verb | edge "runs" -> EndVerb; push EndVerb; output runs | [EndVerb, EndSentence] | Alice runs |
| 7 | EndVerb | final | [EndSentence] | |
| 8 | EndSentence | final | [] | |
| 9 | stack empty | **stop** | | |

Remember that the stack holds **"the rest of the journey"**: the node we will continue from *after* finishing the current subnetwork.

**Footnote to remember:** the simple procedure assumes we **stop whenever a final node is reached**; RTNs *can* have edges leaving final nodes (as in Fig 2.2), where it is possible to either stop or continue.

### 2.4 Replacement grammars and BNF (Evans 2.4)

- **Grammar** = a set of rules for generating all strings in the language. Evans uses **Backus-Naur Form (BNF)**, "the most common way languages are defined by computer scientists today." **BNF grammars are exactly as powerful as RTNs**, but easier to write.
- **BNF** was invented by **John Backus** in the **late 1950s**; Backus led the **IBM Fortran** effort. His team's ad hoc English descriptions of Fortran were often misinterpreted, motivating a precise notation.
- **Rule form:** `nonterminal ::=> replacement`.
  - **Left side:** always a single **nonterminal** (can never appear in the final string).
  - **Right side:** one or more symbols - **nonterminals** (to be replaced further) and/or **terminals** (output symbols that never appear on the left). Terminals are the **primitives**; the rules are the **means of combination**.
- **Generating a string:** start at the **start symbol**; repeatedly **replace a nonterminal** with the right side of a rule whose left side matches; done when **no nonterminals remain**.
- **Example grammar (same language as Fig 2.1):**
  1. Sentence ::=> Noun Verb
  2. Noun ::=> Alice
  3. Noun ::=> Bob
  4. Verb ::=> jumps
  5. Verb ::=> runs
- **Derivation** = the step-by-step record of how a grammar generates a string:
  `Sentence ::=> Noun Verb (Rule 1) ::=> Alice Verb (Rule 2) ::=> Alice runs (Rule 5)`.
- **Parse tree** = the derivation drawn as a tree: **root = start nonterminal**, **leaves = terminals** forming the sentence.
- **Recursive grammar:** contains a nonterminal that can produce a production containing **itself**. Adding `Sentence ::=> Sentence and Sentence` gives **infinitely many** sentences (same language as the "and" RTN).

**Example 2.1 - the whole numbers (leading zeros allowed):**
```
Number     ::=> Digit MoreDigits
MoreDigits ::=> e              (e = empty: "replace with nothing")
MoreDigits ::=> Number
Digit      ::=> 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9
```
Parse tree for **37**: Number -> (Digit -> 3) and (MoreDigits -> Number -> (Digit -> 7) and (MoreDigits -> e)).

- **Circular vs recursive definitions:** without `MoreDigits ::=> e`, `MoreDigits` would produce `Digit MoreDigits` forever and **no string could ever be produced** - a **circular** definition. The **base case** (a rule that produces a terminal / nothing) turns it into a meaningful **recursive** definition.
- **Condensed notation:** the vertical bar `|` separates alternatives.
- *(The "e" symbol is shown as epsilon in the printed text.)*

### 2.5 Exploration 2.1 - comparing the power of language systems (optional but testable)

- **System A is more powerful than system B** if A can define **every** language B can define **and** there is some language only A can define. Three scenarios (Fig 2.6): A more powerful (B's set is a **proper subset**); **equal power**; **not comparable**.
- Counting languages doesn't help (both can define infinitely many). We compare the **sets of languages** each can define.
- **Claim: BNF and RTN are equally powerful.** Evans proves "every BNF language has an RTN" by **proof by construction**: give an algorithm that converts any BNF grammar into an RTN:
  1. For each nonterminal X create nodes **StartX** and **EndX** (EndX final). The grammar's start nonterminal's StartX is the RTN start node.
  2. For each rule X ::=> R0 R1 ... Rn build a path: empty replacement -> make StartX a **final** node; one element -> an edge StartX->EndX labelled R0; otherwise chain edges through new intermediate nodes.
  - The reverse direction is left as an (ambitious) exercise.

### Vocabulary Bridge

| Plain-English phrase | Formal term |
|---|---|
| "The deal between two sides" | **Language** (surface forms + meanings + mapping) |
| "The marks/sounds you use" | **Surface forms** |
| "Smallest Lego brick" | **Primitive** (e.g., morpheme) |
| "Snapping bricks together" | **Means of combination** |
| "Short nickname for something long" | **Means of abstraction** (e.g., pronoun) |
| "Subway map for sentences" | **Recursive transition network (RTN)** |
| "Station you start at / where you may stop" | **Start node / final node** |
| "Word printed on the track" | **Edge label = terminal (output symbol)** |
| "Track that loops back" | **Cycle** (source of recursion/infinite language) |
| "A map that is a stop on another map" | **Subnetwork** |
| "Pile of cafeteria trays" | **Stack** (push, pop, top) |
| "Swap rulebook" | **Replacement grammar / BNF** |
| "Placeholder you must swap out" | **Nonterminal** |
| "Final word that stays put" | **Terminal** |
| "Record of the swaps" | **Derivation** |
| "The swaps drawn as a tree" | **Parse tree** |
| "Rule that lets a repeat end" | **Base case** (`MoreDigits ::=> e`) |
| "Rule that never ends" | **Circular definition** |
| "Prove it by building it" | **Proof by construction** |

### Commented Python snippet - a BNF grammar as a generator (with the stopping rule)

```python
import random

# Grammar for whole numbers, mirroring Evans' Example 2.1.
# Each nonterminal maps to a list of alternative replacements (the "|" choices).
grammar = {
    "Number":     [["Digit", "MoreDigits"]],
    "MoreDigits": [[], ["Number"]],            # [] is the empty replacement "e" = BASE CASE
    "Digit":      [[d] for d in "0123456789"], # ten terminal alternatives
}

def generate(symbol):
    if symbol not in grammar:          # TERMINAL: nothing to replace, just output it
        return symbol
    rule = random.choice(grammar[symbol])          # pick ONE replacement rule
    return "".join(generate(s) for s in rule)      # recursively expand each piece

print(generate("Number"))   # e.g. '4081' - any string of digits, any length
# Without the [] option for MoreDigits this would recurse forever (circular definition).
```

---

## 3. What to remember

- **Language = surface forms + meanings + mapping.** A **table** can't express infinite meanings; we need **rules**.
- **3 components:** **primitives**, **means of combination**, **means of abstraction**.
- **RTN:** graph; **start node**, **final node(s)**, edges labelled with **terminals** or **subnetwork names**; string is in the language **if some path from start to a final node produces it**. **Cycles -> infinite languages.**
- **RTN with subnetworks needs a stack**; the 7-step traversal procedure (push start; pop; if final continue; choose edge; push destination; if subnetwork push it, else output; repeat).
- **BNF:** `nonterminal ::=> replacement`; terminals = primitives; rules = means of combination; `|` for alternatives; `e` for empty.
- **Derivation**, **parse tree** (root = start symbol, leaves = terminals).
- **Recursive grammar** = nonterminal producing itself. **Base case** needed or the definition is **circular**.
- **BNF = RTN in power.** Proved by **construction**: StartX/EndX nodes per nonterminal.
- **John Backus, late 1950s, IBM, Fortran.**
- **More powerful** = can define everything the other can **and** something it can't.

## 4. Exam pitfalls

- **Mixing up terminals and nonterminals.** Nonterminals appear on the **left** of a rule and get *replaced*; terminals are *output* and never replaced.
- **Forgetting the base case.** If your recursive grammar has no way to stop, no string is ever generated (circular, not recursive).
- **Treating the stack's top as the bottom** when tracing: the **top** is the next node you process; push order matters (push the **destination D first, then the subnetwork**).
- **Saying an RTN "loops forever."** A cycle gives infinitely many *possible* paths, but each particular string uses a finite path.
- **Describing "recursive" in RTN as just "repeats."** It means the structure can **refer back to itself** (cycle or subnetwork that includes itself).
- **Confusing the language with meaning.** An RTN/BNF defines only which **strings** are in the language, not what they mean.
- **Claiming BNF is "more powerful" than RTN.** They are **equally** powerful; BNF is just easier to write.
- **Drawing a parse tree with nonterminals at the leaves.** Leaves must be terminals.

## 5. Connections

- **Chapter 1** raised "natural languages are ambiguous"; Chapter 2 supplies the precise tools. The **countability** idea explains why numbers alone are a poor language.
- **Chapter 3:** Scheme's grammar is *given in BNF* (Expression ::=> ...), and parse trees are used to evaluate expressions.
- **Chapter 4 (Section 3 of the guide):** the "swap with itself plus a base case" structure of `MoreDigits` is the same structure as a **recursive procedure** (recursive case + base case).
- **Section 4 / Chapter 5:** **stack** appears again as an **abstract data type** (Zhang Reading 1, Section 2.3: Push/Pop/Peek, LIFO).
- **Unit 3:** interpreters/compilers *parse* programs using exactly these grammars.

## 6. Study questions - ungraded practice

### Study Q4. "How can you use RTNs to define and analyze recursive procedures?"

**Answer structure:** Define RTN -> show how recursion enters (cycles, subnetworks) -> *use* (define: draw/describe one) -> *analyze* (trace with a stack) -> conclusion.

**Model answer.**
A recursive transition network (RTN) is a graph of nodes and edges whose edges are labelled with terminals (output symbols) or the names of subnetworks; it has a start node and one or more final nodes, and a string belongs to the language exactly when some path from the start node to a final node produces it.

*Defining recursion with RTNs.* Recursion appears in two ways. First, a **cycle** in the graph (for example an "and" edge from the final node back to Noun) lets a path repeat the same structure, producing infinitely many strings from a finite diagram. Second, a **subnetwork** may contain an edge labelled with its own name (the alternate Noun network contains an edge labelled Noun), so the definition of Noun uses Noun. In both cases the network defines a procedure for generating strings in terms of a smaller instance of itself, with a path that avoids the loop acting as the base case. For instance, the whole-number language is "a digit, followed by either nothing or a whole number."

*Analyzing with a stack.* Because subnetworks can be nested to any depth, we track the traversal with a **stack** of nodes: push the start node; repeatedly pop a node, stop if it is final (or the stack is empty), choose an outgoing edge, push its destination, then either output the terminal or push the subnetwork's start node. The sequence of stacks shows exactly where the procedure is, what output it has produced, and how deep the recursion is. For "Alice and Bob and Alice runs" the stack grows each time the Noun subnetwork calls itself and shrinks as each call reaches its final node.

In conclusion, RTNs let us define recursive procedures compactly through cycles and self-referencing subnetworks, and the stack-based traversal lets us analyze them step by step, including how much "memory" (stack depth) a string needs.

### Practice problems of the type that appears on quizzes (worked for you, with different data)

**(a) Draw-an-RTN style.** Language: strings "ab", "abab", "ababab", ... (one or more "ab"). *RTN:* three nodes: Start, X, and F (final). Edges: Start -a-> X, X -b-> F, and F -a-> X. Reading "ab" takes Start->X->F; reading "abab" goes on around F->X->F again. F is final, and the cycle X->F->X is what makes the language infinite.

**(b) BNF style.** Same language: `S ::=> a b | a b S`. Derivation of "abab": `S => a b S => a b a b`. Parse tree root S with children a, b, S; the child S has children a, b. The base case is the first rule.

**(c) Counting strings.** Noun (Alice | Bob | Colleen) -> Verb (jumps | runs) -> Adverb (quickly | slowly): 3 x 2 x 2 = **12** strings. (Rule: strings multiply across stages, add across parallel edges.)

## 7. Active-recall question

> **Trace it yourself.** Using the grammar `Number ::=> Digit MoreDigits`, `MoreDigits ::=> e | Number`, `Digit ::=> 0|1|...|9`, write a **derivation** (with the rule used at each step) for the string **"58"**, then draw its **parse tree**. Finally, in two sentences explain what would go wrong if the `MoreDigits ::=> e` rule were deleted.
