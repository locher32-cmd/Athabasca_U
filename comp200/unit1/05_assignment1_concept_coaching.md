# Assignment 1 - Concept Coaching (no answers)

Assignment 1 is graded (100 marks, 15% of the course grade), and the submission is final. **These notes deliberately give you a method and point to the right readings; they do not write any part of your answer.** Write every answer yourself, in your own words, and stay within the 250-word limits.

| Part | Marks | What it tests | Read first | Method (how to build your answer) |
|---|---|---|---|---|
| **I.1** binary tree of depth *n* | 10 | Evans Ch 1, binary trees, Fig 1.1 | `02a` section 2.2 | State what the tree *is* (questions at nodes, answers on branches). Choose one specific tree from the chapter. Reason level by level: what happens to the number of possible paths each time you add one level? Then generalise to depth *n*. Use "root, leaf, depth, path", and tie a path to a bit string. |
| **I.2** why higher-level abstraction | 10 | Ch 1.2.2 summary, 1.3 (engineering), abstraction | `02a` section 6 coaching prompts | Use the 5-part structure given there. Aim for 3-4 distinct reasons, each with a short example. |
| **II.1** edges for an RTN with exactly 8 strings | 10 | Evans Ex. 2.7, RTNs | `02b` sections 2.3 and the string-counting rule in the practice problems | Understand how strings are counted in an RTN (parallel edges add choices, stages multiply). Try small cases first (2, 4 strings), look for the *fewest edges* layout, and explain *why* you cannot do better. Draw it. |
| **II.2** parse tree + evaluation | 10 | Ch 3.4, application expressions | `02c` section 2.4 | Follow the grammar rules level by level, then evaluate innermost-first. Practise on `(- (* 3 4) (+ 1 1))` first. |
| **II.3** why procedure / recursive definition / abstraction matter | 10 | Ch 1 (three themes), Ch 1.4 and 5.7 | `02a` section 2.6, `04a` section 2.7 | Define each of the three, give one example of each, then argue *why each is essential* and how they depend on each other. Structure: definitions -> examples -> importance -> conclusion. |
| **III.1** pseudocode for a price-with-tax procedure | 15 | Ch 3 procedures, Section 3 pseudocode Q4 | `02c` sections 2.6-2.7; `03` Q4 | Name, parameters, body, return value; comment each line ("side notes"); verify against the example given in the question by hand. Note Evans' Exercise 3.6 is the same task in Scheme. |
| **III.2** higher-order version to avoid repeating the rate | 10 | Higher-order procedures, `make-adder` (Evans Example 3.2) | `02c` 2.6, `03` 2.2, `04b` Q2 | Study how `make-adder` fixes one input and returns a procedure waiting for the other. Ask yourself which input of your procedure is "fixed for many calls" and what the returned procedure would take. Discuss the benefit (reuse, fewer errors, abstraction). |
| **IV** Stack with an extra operation | 25 | Zhang 2.3 Stack ADT and pseudocode | `04b` sections 2.3 and Q3 | Step 1: describe in words what the *before* and *after* stack should look like. Step 2: decide which existing operations you can use (and what to do if the stack has fewer than two items - edge cases). Step 3: write the method in the same style as Figure 1.2 with comments. Step 4: trace it on an example. Step 5: think of *at least two different ways* to implement the same behaviour and compare them (extra work done, use of the public interface vs direct access to the array, readability, error handling, efficiency). |

## General rules for marks

- **Stay under 250 words** per answer in Parts I-II; count them.
- **Define, then apply, then conclude.** Use the vocabulary from the "Vocabulary Bridge" tables.
- **Include a diagram** when asked (parse tree, RTN, tree) - label every node and edge.
- **Pseudocode:** comment every significant line, handle edge cases, and include a worked example showing it gives the expected result.
- **File name:** `<course shortname>_<assignment#>_<lastname><firstname>_<studentID>`, e.g. `COMP200_Assignment1_DoeJane_1234567` (the template in the assignment page).
- **Only submit once.** Proofread first; resubmission needs your instructor's permission.
- Ask me to **review your finished draft** and I'll give feedback on structure, clarity and gaps, without rewriting it for you.
