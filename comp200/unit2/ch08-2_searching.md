# Evans Ch. 8.2–8.3 — Searching (Linear, Binary, Indexed) & the Web-Search Exploration

**Unit 2 · Source:** Evans, *Introduction to Computing*, §8.2 Searching: 8.2.1 Unstructured Search, 8.2.2 Binary Search, 8.2.3 Indexed Search, Exploration 8.1 "Searching the Web", §8.3 Summary (pp. 167–178).

---

## 1. Stage 1 — The plain-English mental model (no jargon)

### Three ways to find a name
1. **Messy drawer (unstructured):** nothing is organised, so you must open every envelope until you hit the right one. A drawer twice as big takes twice as long. Nothing cleverer is possible *because you know nothing about how the stuff is arranged.*
2. **Phone-book method (sorted):** open the book in the middle; if your name comes earlier, throw away the second half; otherwise throw away the first half. Repeat. Each question **halves** what remains. A book with a million names needs about **20** questions; double the book and you need just **one more**.
3. **Library catalogue card (index):** instead of reading every book to find where "mathematics" is mentioned, someone read all the books **once** and wrote a **sorted word list**: "mathematics → book X, page 26917…". Now looking something up means searching the *word list*, not the books. Building it is slow; **using** it is nearly instant — and it doesn't matter how many books there are, only how many *different words* the list has.

### Why organising first pays off
Sorting/indexing is like tidying a workshop: a one-time cost that makes every later search cheap.

### The two extra problems of a web search engine
- **Finding the pages:** send a "spider" from some starting pages and follow every link, then the links on those pages, and so on (**crawler**).
- **Deciding the order of results:** a page is important if **lots of important pages link to it**. That is circular ("important because linked from important pages"), so you start by giving everyone the same score and **keep re-scoring** until the numbers settle down.

---

## 2. Stage 2 — The academic translation

### Vocabulary Bridge

| Plain English | Formal term |
|---|---|
| "Open every envelope" | **Linear search** / **unstructured search** — `list-search` |
| "Match test" | **Matching function** `ef` (equality-like predicate) |
| "Throw away half each time" | **Binary search** — `binary-tree-search` (on a **sorted binary tree**) |
| "Questions needed ∝ halvings" | **Θ(log n)** |
| "Sorted word list with where each word occurs" | **Index** (inverted index): word → list of (document, position) |
| "Read all books once to build the list" | **Indexing** (done **once**) |
| "Each place the word occurs" | **Position** (characters before the word) |
| "Web address" | **URL** — Uniform Resource Locator; `http://Domain/Path` |
| "Page-fetching rules" | **HTTP** — HyperText Transfer Protocol (client–server rules) |
| "Spider" | **Web crawler**, **seed URLs** |
| "Scoring pages" | **Page ranking** (Page's patent: US 6,285,999, 2001, Stanford) |
| "Keep re-scoring until stable" | **Relaxation** (iterative approximation) |
| "Lowercase everything so KING = king" | **Normalisation** (`char-downcase`) |
| "Word order dictionary-style" | **Lexicographic ordering** (`string<?`) |

### 8.2.1 Unstructured search
`list-search ef p`: returns the first element satisfying `ef`, or `false` if none. **Worst case: no match ⇒ n recursive calls ⇒ Θ(n).** "Without imposing more structure on the input … there is no more efficient search procedure." Footnote caveat: if `false` is itself a list element you can't tell "not found" from "found false."

### 8.2.2 Binary search
Input: a **sorted binary tree**, an equality-like procedure `ef` and a comparison `cf` that says "go left." One comparison **excludes about half the elements**.
```
binary-tree-search ef cf tree:
   null tree → false
   ef(root) → return root
   cf(root) true → search left subtree
   otherwise      → search right subtree
```
- For a **well-balanced** tree, each call halves the tree ⇒ ≈ log₂ n calls ⇒ **Θ(log n)**, n = number of elements. This equals the **depth**: one path from root to a node or to null.
- *Doubling the input adds only a constant amount of work* (vs doubling for linear).
- **Caveat:** if the tree is badly unbalanced (e.g. all in the right branch), binary search degrades to linear (**Θ(n)**) like `list-search`.

### 8.2.3 Indexed search — Evans's search-engine pipeline
Problem: find all pages containing a word. Linear search over 1 trillion words at 1 ms per word ≈ **over 30 years** (10⁹ s ≈ 31.7 years).
Solution: **Build an index once; store it as a sorted binary tree; search it with binary search.**

**Strings:** built-in datatype; procedures `string=?`, `string<?` (lexicographic), `string->list`, `list->string`. Using the built-ins avoids tricky lexicographic code.

**Building the index** (pipeline):
1. **`text-to-word-positions`** — turn a document string into a list of **(word . position)** pairs. A word = a run of **alphabetic** characters; non-alphabetic characters (spaces, numbers, punctuation) **separate** words; letters are **lowercased**.
2. **`insert-into-index`** — add a pair to the **sorted binary tree** (keyed by word, using `string=?`/`string<?`); if the word exists, **append the position** to its list; else create a new entry.
3. **`index-document url text`** — add the URL to each position (so each location = **(URL . position)**), then `insert-all-wps`.
4. **`merge-indexes d1 d2`** — convert both trees to **sorted lists** (`tree-extract-elements`), **merge the two sorted lists in lock-step** (equal words ⇒ append position lists; otherwise take the smaller by `string<?`), then rebuild a tree with `list-to-sorted-tree`.
5. **`web-get url`** — fetch a page's text: `string->url`, `get-pure-port`, `read-char` repeatedly until `eof-object?`, `list->string`.
6. **`index-pages`** — recursively index each page and **merge** with the index of the remaining pages.

**URL grammar (from Evans, simplified):** `URL ::⇒ http:// Domain OptPath`; `Domain ::⇒ Name SubDomains`; `SubDomains ::⇒ . Domain | ε`; `OptPath ::⇒ Path | ε`; `Path ::⇒ / Name OptPath`. Example: `http://www.whitehouse.gov/index.html` — **http** = protocol, **www.whitehouse.gov** = domain, **/index.html** = path (default page on most servers).

**Shakespeare demo:** index of all plays (from shakespeare.mit.edu): **22,949 distinct words, over 1.6 million word occurrences**, **~2.5 hours** to build (lots of new lists and trees; mutable data structures in Ch. 9 would help). The index only needs to be built **once**.

**Searching:** `search-in-index` = `binary-tree-search` with `string=?` / `string<?`.
- Expected **Θ(log d)** where d = **number of distinct words** — **independent of the number and size of documents** (this is why a search engine can answer quickly over billions of pages).
- More carefully, `string=?`/`string<?` cost Θ(w) (w = length of the word) so the cost is **Θ(w log d)**; assume bounded word length ⇒ Θ(log d).
- Footnote/Exercise 8.17: the real index tree built by `merge-indexes` is **not well balanced**, so the claimed Θ(log) isn't actually achieved — a deliberate teaching point about the *balanced-tree assumption*. (Finding the fix is Evans's exercise — try it yourself.)

**Histogram:** `index-histogram` maps each word to the count of its positions and sorts with **`list-quicksort`** on counts; Shakespeare examples include "should" 1557, "father" 1086, "exeunt" 1061; (page-formatting words "blockquote" 63,345 and "speech" 31,099 appear because the HTML is indexed too).

### Exploration 8.1 — Searching the web
Two problems beyond fast indexed search: **(1) find documents to index** — a **web crawler** starts from **seed URLs** and recursively follows links (needs `extract-links` using anchor tags `<a href=target>`, `crawl-page`, `crawl-web` with a maximum depth); **(2) rank results**.
**Ranking idea:** *a page is highly ranked if many highly-ranked pages link to it.* Google's formula (Evans):

> **R(u) = Σ_{v ∈ L_u} R(v) / L(v)**

where L_u = the set of pages that link to u, and L(v) = the **number of links on page v** (a link from a page with many links is worth less). **Problem:** it's **circular — no base case**. **Fix: relaxation** — start with every page's rank = 1, evaluate R(u) for all pages using current ranks, repeat until values change by less than a **threshold** (or for a fixed number of iterations); no guarantee how fast it converges.
Other ranking factors: text on the page, whether the word is in the title, how recently updated. Patent: **US 6,285,999 (2001), Lawrence Page, Stanford University**.

### Python illustration (verified)
```python
import re

def linear_search(match, items):                # Θ(n): look at items one by one
    steps = 0
    for x in items:
        steps += 1
        if match(x): return x, steps
    return False, steps                         # worst case: examined all n

def binary_search(sorted_words, target):        # Θ(log n): halve the range each time
    lo, hi, steps = 0, len(sorted_words) - 1, 0
    while lo <= hi:
        steps += 1
        mid = (lo + hi) // 2
        if sorted_words[mid] == target: return True, steps
        if target < sorted_words[mid]: hi = mid - 1      # "cf true": go left
        else: lo = mid + 1                               # otherwise go right
    return False, steps

print(binary_search(list(range(1_000_000)), 999_999))    # (True, 20): ~log2(10^6) steps!

def index_document(url, text, index=None):      # build index ONCE: word -> [(url, position), ...]
    index = {} if index is None else index
    for m in re.finditer(r"[A-Za-z]+", text):             # words = alphabetic runs
        index.setdefault(m.group().lower(), []).append((url, m.start()))
    return index

idx = index_document("a.html", "The King, the KING and a queen")
print(idx["king"])          # [('a.html', 4), ('a.html', 14)]
print(idx.get("procedure", False))     # False (not present)
# NOTE: Python's dict is a hash table; Evans's index is a sorted binary tree. Same idea, different structure.

# Relaxation for page rank on a tiny web:  A->B,C ; B->C ; C->A
links = {"A": ["B", "C"], "B": ["C"], "C": ["A"]}
R = {u: 1.0 for u in links}                     # start: every page has rank 1
for _ in range(50):                             # repeat until values settle
    R = {u: sum(R[v] / len(links[v]) for v in links if u in links[v]) for u in links}
print({k: round(v, 2) for k, v in R.items()})   # {'A': 1.2, 'B': 0.6, 'C': 1.2}
```

### 8.3 Summary & the big picture
Evans's chapter intro: sorting and searching are "two extended examples that use the programming techniques from Chapters 2–5 and analysis ideas from Chapters 6–7." Searching is general: *"nearly all problems can be thought of as search problems"* — define the space of possible solutions and search it (e.g. the pegboard puzzle), but for most interesting problems the space is far too large to enumerate.

---

## 3. What to remember (must-know list)

| Search type | Needs | Cost (worst/expected) |
|---|---|---|
| **Unstructured (list-search)** | nothing | **Θ(n)** |
| **Binary search (sorted binary tree)** | sorted + well-balanced | **Θ(log n)** |
| **Indexed search** | prebuilt index (sorted tree of words) | **Θ(log d)**, d = distinct words (ignores corpus size) |

- **Why searching unstructured data can't beat linear:** no information to exclude elements.
- **Binary search** excludes ≈ **half** the elements per comparison; needs the data **sorted** by the same `cf`.
- **Index entry** = (word . list of (URL . position)); stored in a **sorted binary tree**; built **once**.
- **Steps to build:** text → word-positions → insert into index → add URL → merge sorted lists → tree.
- **Words** are alphabetic runs, lowercased.
- **Merging sorted lists is done in lock-step (linear), without searching.**
- **Shakespeare:** 22,949 distinct words; > 1.6 million occurrences; ~2.5 hours to build.
- **URL = http:// + domain + path**; **HTTP** = protocol between browser (client) and server.
- **Crawler:** seed URLs → follow links recursively (max depth).
- **PageRank-style formula** R(u) = Σ R(v)/L(v); circular ⇒ **relaxation** (start at 1, iterate until change < threshold).
- Linear search over 10¹² words at 1 ms ≈ **30+ years**.
- Search time depends on **log of the number of distinct words**, **not on the number of documents.**

## 4. Exam pitfalls

- **Pitfall 1: Saying binary search works on any list.** The data must be **sorted** (by the comparison used) — in Evans, a **sorted binary tree**.
- **Pitfall 2: Saying binary search is Θ(log n) without "well-balanced".** Unbalanced trees degrade to Θ(n).
- **Pitfall 3: Mixing up the cost of *building* an index and *using* it.** Build: expensive, once. Query: Θ(log d).
- **Pitfall 4: Saying search time grows with the number of documents.** It grows with the **log of distinct words** (given the index).
- **Pitfall 5: Forgetting that string comparison isn't constant time** (Θ(w)); say "assuming bounded word length".
- **Pitfall 6: Saying the page-rank formula is a base-case recursion.** It's **circular**; solved approximately by **relaxation**.
- **Pitfall 7: Confusing a URL with HTTP.** URL = *address*; HTTP = *communication rules*.
- **Pitfall 8: Claiming log₂ vs log₁₀ matters.** Base is a constant factor, hidden in Θ.
- **Pitfall 9: Assuming `false` result always means "absent."** If `false` can be a stored value, ambiguity (Evans footnote).

## 5. Connections to other sections

- **8.1** — sorted binary trees (`make-tree`, `tree-insert-one`, `list-to-sorted-tree`, `tree-extract-elements`) are reused; `list-quicksort` used for the histogram.
- **7.2 & 7.4** — log n vs n: the payoff of Θ analysis.
- **Ch. 5 data abstraction** — an index is a layered data abstraction (tree of (word . list-of-(url . pos))).
- **Ch. 9 (Mutation)** — Evans says mutable structures would shorten the 2.5-hour index build.
- **Unit 4 — Networks, Internet & Web (Reading 3 §2):** URL, HTTP, web servers, clients.
- **Unit 4 — Databases & Big Data (Reading 3 §3):** indexing for fast queries is the same idea.
- **Unit 4 — AI/Generative AI:** ranking and retrieval of information.

## 6. Practice questions (ungraded)

> Not from the official guide (not uploaded), not assignment/exam questions; my own practice items.

### Model-answer structure for "explain how X works and its efficiency" questions
1. **Definition of the problem/technique.**
2. **Components/steps** (numbered, each with example).
3. **Efficiency** (Θ, assumptions).
4. **Conclusion** (when to use, limits).

### Q1. Explain how an index makes searching a large collection of documents efficient.

**Model answer.**
*Definition.* An **index** maps each word to the list of places (document and position) where it occurs, and is stored in a sorted binary tree keyed by the word.
*Components.*
1. **Without an index** a search must examine every word of every document: Θ(n) in the total number of words (e.g. 10¹² words at 1 ms ≈ 30 years).
2. **Building** the index (once): split each document into words, lowercase them, insert each (word . position) into the tree; merge indexes of several documents by merging sorted lists.
3. **Searching:** binary search on the tree: one comparison halves the remaining words ⇒ **Θ(log d)**, d = distinct words, assuming a balanced tree and bounded word length.
4. **Independence of corpus size:** the cost depends on distinct words, not documents; that is why Google-scale search responds quickly.
*Conclusion.* We pay a one-time indexing cost to turn every later query from linear to logarithmic.

### Q2. Compare linear search and binary search.

**Model answer.** *Linear search* (`list-search`) needs no structure and checks elements in order: worst case Θ(n); doubling the data doubles the time. *Binary search* needs sorted data (a sorted, well-balanced binary tree): each comparison eliminates about half the elements: Θ(log n); doubling the data adds one comparison. Example: for a million items linear search may need 10⁶ checks, binary search ≈ 20. If the tree is unbalanced, binary search degrades to Θ(n).

### Q3. Why is the page-rank formula circular and how is it resolved?

**Model answer.** R(u) depends on the ranks R(v) of pages linking to u, which in turn depend on their in-links, so there is no base case. Relaxation: give every page rank 1, recompute all R(u) from the current values, repeat until the changes are below a threshold or for a fixed number of iterations — approximating the solution. (My toy run on A→B,C; B→C; C→A converges to A=1.2, B=0.6, C=1.2.)

### Q4 (new worked example). How many comparisons does binary search need on a balanced tree of 1,000,000 elements, and on 2,000,000?
Depth ≈ log₂ 1,000,000 ≈ **20** comparisons; doubling to 2,000,000 adds just one: ≈ **21**. A linear search could need 1,000,000 vs 2,000,000.

## 7. Active-recall question

**An index of 50 documents has 10,000 distinct words. A new document is added that contains no new words. Does a search for one word get slower? Explain using Θ notation, and say what *would* make the search slower.**
