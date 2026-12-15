# Evans Ch. 8.1 — Sorting (Best-First, Insertion, Tree Sort, Quicksort)

**Unit 2 · Source:** Evans, *Introduction to Computing*, Chapter 8 intro and §8.1 Sorting: 8.1.1 Best-First Sort, 8.1.2 Insertion Sort, 8.1.3 Quicker Sorting, 8.1.4 Binary Trees, 8.1.5 Quicksort (pp. 153–167).

---

## 1. Stage 1 — The plain-English mental model (no jargon)

### The problem
You have a messy pile of cards and a rule for "which of two cards goes first." Produce the neat pile.

### Strategy A — "Pick the winner each time" (best-first)
Scan the whole pile to find the best card; put it first. Scan the **remaining** pile for the next best; put it second. Repeat. Every scan re-reads almost the entire pile and throws away what it learned. With *n* cards you do about *n* scans, each of length ~*n*: **n × n**.

### Strategy B — "Build a neat pile as you go" (insertion)
Take cards one at a time and slide each into the right place within the already-neat pile. Each slide may walk past many cards. Still about *n* slides × ~*n* walking: **n × n**. (Slightly smarter than A, but the same family.)

### Why A and B are stuck
Both handle **one card at a time** and each needs a long walk. To do better, each step must make **big** progress: **cut the job in half**.

### Strategy C — "Sort into two piles by a pivot" (quicksort)
Pick a card (the pivot). Make a "comes before it" pile and a "comes after it" pile. Now the two piles can be sorted **separately** and just glued together with the pivot in the middle. If each split is about even, you only split about **log n** times (halve 1,000,000 about 20 times), and each "level" of splitting touches every card once: **n × log n**. Far better than n × n.

### Strategy D — "Filing system as a family tree" (tree sort)
Keep a **sorted decision tree**: smaller things go on the left branch, bigger on the right. To insert, ask one question per level ("smaller than the top? go left; else go right"). A balanced tree is shallow, so each insert costs about **log n** questions. Insert all n cards: **n log n**. Then read the tree left-to-right to get the sorted list.

### The catch
Both C and D rely on splits being **roughly even**. If your pile is **already sorted**, every split is lopsided (one pile gets everything), the tree becomes a **stick**, and you're back to n × n.

### The speed limit
There is a proven barrier: **no general sorting method can be asymptotically faster than n log n.** So C and D are about as good as it gets in terms of growth rate.

---

## 2. Stage 2 — The academic translation

### Vocabulary Bridge

| Plain English | Formal term |
|---|---|
| "Rule for which goes first" | **Comparison function** `cf`; must be **transitive** |
| "Pick the winner each time" | **Best-first sort** (≈ selection sort) — `list-sort-best-first` |
| "Slide into the neat pile" | **Insertion sort** — `list-sort-insert`, `list-insert-one` |
| "Cut the job in half" | **Divide and conquer** (recursion on balanced halves) |
| "Pivot pile / glue" | **Partition**; **Quicksort** (C. A. R. Hoare, 1959) |
| "Family-tree filing" | **Sorted binary tree** / **binary search tree** |
| "Branches from the top to the farthest card" | **Depth** of a tree |
| "Both sides roughly even" | **Well-balanced** tree |
| "Stick-shaped tree" | **Unbalanced** (pathological) tree |
| "How many halvings?" | **Logarithm** (log₂ n); "doubling input adds one step" |
| "Typical vs. awful input" | **Expected (random-input)** vs. **worst-case** running time |
| "Reuse a computed answer" | **`let` expression** (avoids duplicate evaluation) |
| "Read tree left-to-right" | **In-order traversal** — `tree-extract-elements` |

### The sorting problem (definition to memorise)
**Input:** a list of elements and a comparison procedure. **Output:** a list containing the same elements ordered according to the comparison procedure. For `<`, output is least→greatest.

**Transitivity requirement:** `cf` is **transitive** if (cf a b) and (cf b c) ⇒ (cf a c). Without it there may be no sorted order, so *all* of Evans's sorts require a transitive comparison.

### 8.1.1 Best-first sort
- **list-find-best**: best of list = better of (first element, best of rest); base case: one element. **Θ(n)** (n−1 recursive calls). Uses `pick-better`: `(if (cf p1 p2) p1 p2)`.
- **list-delete** (removes first element equal to value; uses `equal?`): worst case no match ⇒ **Θ(n)**.
- **list-sort-best-first**: n recursive applications; each does 2×find-best + 1×delete on average ≈ n/2 length ⇒ Θ(n) each ⇒ total **Θ(n²)**. *Doubling the list quadruples the time* (e.g. 2000 elements ≈ 4× the time for 1000).
- **`let` special form** (Evaluation Rule 6) avoids evaluating `(list-find-best cf p)` twice. It's equivalent to `((lambda (Name…) body) Expr…)`. It **improves the actual running time but not the asymptotic class**: duplicate work is "hidden in the constant factor". *This is the textbook demonstration that constants don't change Θ.*

### 8.1.2 Insertion sort
- **list-insert-one** (requires the list already sorted): worst case inserts at the end ⇒ **Θ(n)**.
- **list-sort-insert**: n recursive applications; insert-one on lists of length n−1,…,0 (average ≈ n/2) ⇒ **Θ(n²)** (worst case).
- Evans leaves the *best-case* analyses and the empirical comparison of best-first vs insertion as **exercises (8.1, 8.5, 8.6)** — do those yourself as practice; I deliberately don't answer textbook exercises here.

### 8.1.3 Quicker sorting — why one-at-a-time can't beat n²
> Any procedure that considers **one element at a time** and puts it in sorted position has running time in **Ω(n²)**, since there are n elements and finding each one's place takes Ω(n) with a list.

To do better: (a) fewer recursive applications (each sorts more than one element), or (b) less time per application. Approach: **divide the list into two roughly equal parts so that all elements of the first are < all of the second.**

*Attempt that fails — `list-insert-one-split`*: splits the list into halves using `list-extract`/`list-first-half`/`list-second-half`, recursing on one half. Recursive calls are **Θ(log n)** (list halves each time), **but** each call needs `list-append`, `first-half`, `second-half` which are **Θ(n)** (you must `cdr` down the list). Result: still **Θ(n²)** overall and slower in practice.
> **Lesson:** you can't get to the middle of a list quickly; a list only gives constant-time access to the *first* element and the *rest*. To exploit halving you need a **different data structure**.

**Logarithms:** log_b n = x where b^x = n. Doubling n adds **1** to log₂ n (log₂ 2n = 1 + log₂ n). Base is irrelevant in Θ (constant factor), so write **Θ(log n)**.

### 8.1.4 Binary trees
- **Definition:** *A Tree is either (1) null or (2) a triple whose first and third parts are both Trees* — Tree ::⇒ null | (make-tree Tree Element Tree). Like a list, **a recursive data structure**.
- Constant-time operations: **tree-element** (root), **tree-left**, **tree-right**, **make-tree**. Compare with list: first, rest, cons.
- **Sorted binary tree rule:** all elements in the **left** subtree come **before** the root (cf true); all elements in the **right** subtree are ≥ root (cf false). Evans's example (cf = `<`, 6 elements): root **7**; left child **5** with children **1** and **6**; right child **12** whose left subtree is null and right child is **17**. Depth 2, so any element is reachable in ≤ 2 branches (a 6-element list would need up to 5 `cdr`s).
- **Depth** = largest number of steps from the root to any node. A tree of depth **d** holds at most **2^(d+1) − 1** nodes (levels double). So a **well-balanced** tree of n nodes has depth ≈ **log₂ n**.
- **tree-insert-one:** one comparison per level ⇒ **Θ(log n)** (balanced).
- **list-to-sorted-tree:** insert n elements ⇒ **Θ(n log n)** expected.
- **tree-extract-elements** (left subtree, then root, then right subtree): total work **Θ(n)** (all `list-append`s together add n elements; between n and 3n applications).
- **list-sort-tree = tree-extract-elements ∘ list-to-sorted-tree:** **Θ(n log n)** + **Θ(n)** ⇒ **Θ(n log n)** expected.
- Perspective: for n = 10⁶, n² is **> 50,000×** n log₂ n; for n = 10⁹ it's **> 33 million×** (log₂ 10⁹ ≈ 30).
- **Optimality statement:** *"There is no general sorting procedure that has expected running time better than Θ(n log n)"* (provable).
- **Unbalanced trees:** if the input is **already sorted** (or reverse sorted) every new element goes to the same side ⇒ the tree degenerates into a list (depth up to n−1). Then insert is **Θ(n)** and the **worst-case sort is Θ(n²)**. For random input the halves are expected to be about equal ⇒ Θ(n log n).

### 8.1.5 Quicksort
**Idea:** use the first element as **pivot**; `list-filter` the rest into "before pivot" and "not before pivot"; sort each recursively; append with pivot in the middle. *"Divide the list into halves by value, instead of by position."* Avoids building trees.
- **Expected (random order):** each call halves the problem ⇒ ≈ log n levels; at each level the total list length processed is **n** ⇒ **Θ(n log n)**.
- **Worst case:** all elements land on one side ⇒ **Θ(n²)**.
- **History:** invented by **Sir C. A. R. (Tony) Hoare** in **1959** as an exchange student at **Moscow State University** (working on Russian→English machine translation; dictionary on magnetic tape → sort words first). He won the **1980 Turing Award**. *"It remains the most widely used sorting algorithm."* (Also see his quote about two ways to build software: so simple there are *obviously* no deficiencies, or so complicated there are no *obvious* deficiencies.)
- **Evans exercises 8.10–8.13** (estimate time for a million elements, best-case input, etc.) are for your own practice.

### Python versions (all four verified to sort correctly)
```python
def sort_best_first(p, cf=lambda a, b: a < b):      # Θ(n²): repeatedly find & remove the best
    p, out = list(p), []
    while p:
        best = p[0]
        for x in p[1:]:                              # list-find-best: scan whole remainder
            if cf(x, best): best = x
        out.append(best)
        p.remove(best)                               # list-delete: another scan
    return out

def insert_one(cf, el, sorted_list):                 # Θ(n): walk until el fits
    for i, x in enumerate(sorted_list):
        if cf(el, x): return sorted_list[:i] + [el] + sorted_list[i:]
    return sorted_list + [el]

def sort_insert(p, cf=lambda a, b: a < b):           # Θ(n²): n inserts, each Θ(n)
    out = []
    for el in p: out = insert_one(cf, el, out)
    return out

def quicksort(p, cf=lambda a, b: a < b):             # expected Θ(n log n); worst Θ(n²)
    if not p: return []                              # base case
    pivot, rest = p[0], p[1:]
    before = [x for x in rest if cf(x, pivot)]       # list-filter: items before pivot
    after  = [x for x in rest if not cf(x, pivot)]   # items not before pivot
    return quicksort(before, cf) + [pivot] + quicksort(after, cf)

class Tree:                                          # sorted binary tree node
    def __init__(self, left, el, right): self.left, self.el, self.right = left, el, right

def tree_insert(cf, el, t):                          # Θ(log n) if balanced, Θ(n) if stick-shaped
    if t is None: return Tree(None, el, None)
    if cf(el, t.el): return Tree(tree_insert(cf, el, t.left), t.el, t.right)
    return Tree(t.left, t.el, tree_insert(cf, el, t.right))

def tree_elements(t):                                # in-order: left, root, right  -> Θ(n)
    return [] if t is None else tree_elements(t.left) + [t.el] + tree_elements(t.right)

def tree_sort(p, cf=lambda a, b: a < b):             # expected Θ(n log n)
    t = None
    for el in p: t = tree_insert(cf, el, t)
    return tree_elements(t)

data = [7, 1, 12, 5, 17, 6, 3]
print(quicksort(data), tree_sort(data))              # [1, 3, 5, 6, 7, 12, 17] twice
```
**Empirical check (my run, counting comparisons on random lists; yours will differ slightly):** insertion sort for n = 500 / 1,000 / 2,000 → ≈ 67k / 254k / 983k (×4 per doubling: quadratic). Quicksort → ≈ 9.7k / 21k / 47k (≈ ×2.2 per doubling: n log n). Quicksort on **already sorted** input → 249,500 / 999,000 / 3,998,000 = n(n−1)/2 (the worst case).

---

## 3. What to remember (must-know list)

- **Sorting problem definition** (list + comparison → ordered list); **comparison must be transitive**.
- **Four methods and their costs:**

| Method | Idea | Typical / worst |
|---|---|---|
| Best-first | find best, put first, repeat | **Θ(n²)** |
| Insertion | insert each element into sorted rest | **Θ(n²)** |
| Tree sort | build sorted binary tree, read out in order | expected **Θ(n log n)**, worst **Θ(n²)** |
| Quicksort | partition by pivot, sort halves | expected **Θ(n log n)**, worst **Θ(n²)** |

- **One-at-a-time strategies are Ω(n²).**
- **Splitting a list is Θ(n)** (list can't jump to the middle) → needed trees.
- **Tree facts:** definition; constant-time accessors; **depth d ⇒ ≤ 2^(d+1) − 1 nodes**; balanced ⇒ depth ≈ **log₂ n**; sorted-tree invariant (left before root; right not-before).
- **Worst case for tree sort & quicksort = already sorted / reverse-sorted input** (unbalanced tree / lopsided partitions).
- **No general sort better than Θ(n log n)** (expected).
- **`let` fixes duplicate work but not the asymptotic class.**
- **Hoare, 1959, Moscow; Turing Award 1980.**
- Logarithm: **doubling n adds 1 to log₂ n**; base irrelevant in Θ.

## 4. Exam pitfalls

- **Pitfall 1: Saying quicksort is always Θ(n log n).** It is **expected** Θ(n log n), **worst-case Θ(n²)**. State both.
- **Pitfall 2: Saying a binary tree always gives log n.** Only if **well-balanced**.
- **Pitfall 3: Forgetting the balance assumption** when analysing `tree-insert-one`.
- **Pitfall 4: Saying `let` makes the algorithm asymptotically faster.** It only improves the constant.
- **Pitfall 5: Confusing "Θ(n log n) is optimal" with "quicksort is always fastest."** The bound is about growth rate; constants/memory use differ.
- **Pitfall 6: Believing splitting a list in halves is cheap.** It costs Θ(n) with cdr-only access.
- **Pitfall 7: Mixing up best-first and insertion sort.** Best-first **searches for the best remaining item**; insertion **places each item into a sorted structure**.
- **Pitfall 8: Describing quicksort as splitting "by position."** It splits **by value** relative to the pivot.
- **Pitfall 9: Not including the extraction cost for tree sort.** Total = build Θ(n log n) + extract Θ(n).

## 5. Connections to other sections

- **7.2–7.4** — every result here is an application of Θ analysis; the `list-append` and recursive-call counting methods come straight from Ch. 7.
- **Ch. 5** — list-filter, list-append, pairs-as-lists, and **data abstraction** (trees built from pairs via `make-tree`, accessors).
- **8.2** — sorted binary trees power **binary search** and the **index**; `index-histogram` uses `list-quicksort`.
- **Unit 1 §3 recursion** — all four sorts are recursive; quicksort's *base case* is the empty list.
- **Reading 1 (Zhang) §1.2** — names **QuickSort and MergeSort** as example algorithms for organising large datasets, plus arrays, linked lists, trees (data structures).
- **Unit 4 — Databases & Big Data** — indexing and sorting underlie database query performance.

## 6. Practice questions (ungraded)

> Not from the official guide (not uploaded) and not assignment/exam questions; my own practice items.

### Model-answer structure for "compare algorithms" questions
1. **Define the problem** (inputs/outputs).
2. **For each algorithm:** idea → recursion/count → Θ (worst and expected).
3. **Compare** with a table and a numeric example.
4. **Conclusion** with the trade-offs (assumptions such as balance).

### Q1. Compare best-first sort and quicksort.

**Model answer.**
*Definition.* Both solve the sorting problem: given a list and a transitive comparison function, output the elements in order.
*Components.*
1. **Best-first** repeatedly finds the best element (Θ(n)) and removes it (Θ(n)); n repetitions on lists averaging n/2 long ⇒ **Θ(n²)**. Doubling the input ≈ quadruples the time.
2. **Quicksort** picks a pivot, partitions the rest into "before" and "not before" with `list-filter` (Θ(m) for m elements), recursively sorts both parts, and appends. With random input each split is about even ⇒ ≈ log n levels, each doing Θ(n) total filtering ⇒ **expected Θ(n log n)**. If the input is already sorted every split is lopsided ⇒ **worst case Θ(n²)**.
3. **Numbers:** n = 10⁶ ⇒ n² = 10¹² vs n log₂ n ≈ 2×10⁷ (a factor of about 50,000).
*Conclusion.* Quicksort is asymptotically better in expectation, but depends on balanced partitions; best-first is simple but quadratic.

### Q2. Why can't insertion sort on lists be made faster by splitting the list in half?

**Model answer.** Splitting would make the number of recursive calls Θ(log n), but lists only allow constant-time access to the first element and the rest, so reaching the middle needs ≈ n/2 `cdr`s, and `list-append` must walk the first half; each call costs Θ(n). Total remains Θ(n²) (and is slower in practice). To benefit from halving we need a structure with constant-time access to both halves — a **binary tree** — or we split by *value* using `list-filter` as in quicksort.

### Q3. Explain how an unbalanced tree arises and what it does to tree sort.

**Model answer.** If the input list is already sorted (or reverse sorted), each new element is larger (or smaller) than everything in the tree, so it is always inserted on the same side. The tree becomes a chain with depth n−1, like a list. `tree-insert-one` becomes Θ(n) and tree sort Θ(n²). For random input each element is equally likely to go left or right, so the tree is expected to be approximately balanced and tree sort is Θ(n log n).

### Q4 (new worked trace). Insert 4 into the tree above (root 7; 5 → (1, 6); 12 → (null, 17)), using `<`.
*Method:* (cf 4 7) true → go left. (cf 4 5) true → go left. (cf 4 1) false → go right; that subtree is null, so 4 becomes the right child of 1. *Count:* 3 comparisons = depth of the path (log n for a balanced tree).

## 7. Active-recall question

**An already-sorted list of 1,000 numbers is given to `list-sort-tree`. (a) Describe the shape of the tree that gets built, (b) give the Θ running time, (c) say which single change to the *input* would restore Θ(n log n) behaviour, and why.**
