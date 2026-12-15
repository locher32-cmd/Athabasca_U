# Section 1 - Introduction to Computer Science

**Sources:** Study Guide Section 1; Zhang, *Introduction to Computer Science*, Reading 1, Section 1 (pp. 1-6); Wing, "Computational Thinking" (**not in your uploads - see note in Part 2**).

**Section objectives (from the guide):** describe the history of computers; explain the features of core areas of CS and its applications; describe the interdisciplinary nature of CS; explain the basic skills needed for success.

---

## 1. Stage 1 - Plain-English mental model

**What is computer science?** Imagine a kitchen. A *cook* follows a recipe; a *recipe writer* invents the recipe so that anyone, even someone who has never cooked, gets the same dish. Computer science is mostly the recipe-writer's job: working out *exact instructions* so a machine that has no common sense can do something useful, quickly and reliably. The computer is the tireless cook. We are the recipe writers.

**Why does it touch everything?** Almost every job involves taking some information in, doing something to it, and giving something out. Banks, hospitals, music apps and weather forecasts all do this. So the "recipe-writing" skill gets used everywhere, and it borrows ideas from maths (counting, patterns), logic (is this argument valid?), and engineering (build it so it works under real limits).

**The history in one picture.** Think of a staircase:
- People first needed to *count and calculate* (pebbles, abacus).
- Then people built *mechanical calculators* and dreamed up a machine you could give different instructions to (Babbage).
- Then someone worked out, on paper, exactly *what "computing" even means* (Turing) and how to *measure information* (Shannon).
- Then the hardware shrank and sped up (vacuum tubes -> transistors -> chips).
- Then we made *languages* so humans didn't write raw numbers (FORTRAN, COBOL).
- Then computers moved into homes, then got connected (internet), and now they learn from data and live in the cloud.

**What are the main "rooms" of the house?** Think of CS as a house with rooms: one room studies *recipes and how to store ingredients* (algorithms/data structures), one studies *the language you write recipes in* (programming languages), one studies *the stove itself* (architecture), one *teaches machines to learn* (AI/ML), one is the *pantry and filing system* (databases), one is *how to build the whole restaurant properly* (software engineering), one is *how customers use the menu and counter* (HCI), one is *the locks and alarms* (cybersecurity), and one asks *what can never be cooked at all* (theory).

**What is "computational thinking"?** It is the *mindset* of a recipe writer, and you can use it with no computer in sight. Four moves:
1. **Cut it up** - big problem -> small pieces.
2. **Spot the repeats** - "I've seen this kind of piece before."
3. **Ignore what doesn't matter** - keep only the details that affect the answer.
4. **Write exact steps** - so anyone (or any machine) could follow them.

---

## 2. Stage 2 - Academic & technical translation

> **Note on Wing's article.** Jeannette M. Wing's "Computational Thinking" is a required reading for this section but was not uploaded. From general background (not from your files, so check it against the article): Wing argues that computational thinking is a fundamental skill for *everyone*, not only computer scientists, "a way humans solve problems, not trying to get humans to think like computers," drawing on concepts such as abstraction and decomposition. Zhang's Section 1.5 covers the same ground and is what is summarised below.

**Definition (Zhang, 1):** *Computer science* is the study of computers and computational systems, focusing on the **theory, development, and application of software and algorithms** that enable computers to perform specific tasks. It is **interdisciplinary**, blending principles from **mathematics, logic, and engineering**.

### 2.1 Historical overview (Zhang 1.1) - the timeline to memorise

| Era | Milestone | Why it mattered |
|---|---|---|
| Ancient | Mathematical counting techniques; **abacus**, early mechanical calculators | Foundations of computation |
| 19th century | **Charles Babbage** designs the **Analytical Engine** | Precursor to the modern computer |
| **1936** | **Alan Turing** introduces the **Turing Machine** ("father of computer science") | Formalised the principles of computation |
| Mid-20th century | **Claude Shannon**'s **information theory** | Mathematical foundation for data processing |
| (Hardware) | **Vacuum tubes -> transistors -> integrated circuits** | Rapid growth in computing power; electronic computers |
| **1950s** | Early programming languages **FORTRAN** and **COBOL** | Paved the way for modern software |
| 1970s-80s | **Personal computers**, then the **internet** | Computing reaches homes and businesses |
| Today | **AI, quantum computing, cloud computing** | Continue to redefine the field |

### 2.2 The nine core areas (Zhang 1.2)

| # | Core area | One-line definition | Examples named in the reading |
|---|---|---|---|
| 1 | **Algorithms and Data Structures** | Algorithms = step-by-step procedures; data structures organise/store data efficiently | QuickSort, MergeSort; arrays, linked lists, trees |
| 2 | **Programming Languages** | Let developers write instructions; each language has features tailored to applications | Python (data science/AI), Java, C++, JavaScript (web) |
| 3 | **Computer Architecture** | Design of hardware: processors, memory, storage | Instruction sets, parallel computing, hardware optimisation |
| 4 | **AI and Machine Learning** | AI = systems with human-like intelligence tasks; **ML is a subset of AI** that learns from data without explicit programming | Siri (AI), Netflix recommendations (ML) |
| 5 | **Databases and Information Systems** | Store, manage, retrieve data efficiently | Relational (MySQL), NoSQL (MongoDB) |
| 6 | **Software Engineering** | Design, develop, test, maintain software; reliable, scalable, maintainable | - |
| 7 | **Human-Computer Interaction (HCI)** | How humans interact with computers; usability and accessibility | User-friendly interfaces |
| 8 | **Cybersecurity** | Protect systems/networks from unauthorised access, attacks, breaches | Encryption, firewalls, ethical hacking |
| 9 | **Theoretical Computer Science** | Mathematical foundations of computation; limits of what computers can solve | Computational complexity |

### 2.3 Applications (Zhang 1.3)

| Domain | Examples named |
|---|---|
| Healthcare | Medical imaging, electronic health records, diagnostic algorithms, **IBM Watson** |
| Finance | Online banking, algorithmic trading, fraud detection, **blockchain** (Bitcoin) |
| Education | **Khan Academy, Coursera**; VR and gamification |
| Entertainment | Video games, movie effects, streaming; **Spotify, YouTube** recommendations |
| Transportation | Autonomous vehicles, traffic management, **Google Maps**, **Uber** matching |
| Scientific research | Computational biology, climate modelling, particle physics; genomics, astrophysics |

### 2.4 The six skills for success (Zhang 1.4)

Technical, analytical **and interpersonal**:
1. **Problem-solving** (break complex problems into manageable components)
2. **Programming proficiency** (multiple languages and paradigms)
3. **Mathematical foundations** (discrete math, calculus, linear algebra)
4. **Critical thinking** (design algorithms, debug, optimise)
5. **Collaboration and communication** (teamwork)
6. **Adaptability** (willingness to keep learning as technology changes)

### 2.5 Computational thinking (Zhang 1.5)

*Definition:* CT is "the cognitive process of formulating problems and designing solutions in a way that can be carried out by a computer or a human," emphasising **logical reasoning, abstraction, decomposition, and algorithmic thinking**.

**The four foundations (also in the Unit One intro page of the guide):**

| Foundation | Meaning | Programming example |
|---|---|---|
| **Decomposition** | Break a complex problem/system into smaller manageable parts | Big task -> functions/classes; system -> front end, back end, database; video game -> character design, physics, sound, UI |
| **Pattern recognition** | Find similarities within parts of a problem to build general solutions and cut redundancy | Repeated logic or data structures |
| **Abstraction** | Focus on important details, ignore irrelevant ones | Ride-share app: ignore engine type; keep user location, ride availability, payment |
| **Algorithm design** | Develop a step-by-step solution, optimised for efficiency and clarity | Sorting with QuickSort/MergeSort |

**Zhang's ten reasons CT matters** (list these - an exam answer on "why is CT important" can pick the best 4-5):
1. Breaks down complex problems (decomposition)
2. Encourages algorithmic thinking
3. Promotes abstraction
4. Improves debugging and logical reasoning
5. Builds resilience and creativity (iterate, try many approaches)
6. Prepares for interdisciplinary applications (biology, finance, social science, urban planning)
7. Enables systems thinking (how components interact; networking, cloud, load balancing)
8. Lays the foundation for AI and data science
9. Improves communication with machines (bridges human reasoning and machine execution; e.g., Alexa)
10. Prepares for future innovations (quantum computing - **Shor's algorithm**, blockchain, robotics)

### Vocabulary Bridge

| Plain-English phrase we used | Formal term to use in answers |
|---|---|
| "Recipe writer" job | **Algorithm design / software development** |
| "Cut it up" | **Decomposition** |
| "Spot the repeats" | **Pattern recognition** |
| "Ignore what doesn't matter" | **Abstraction** |
| "Exact steps anyone could follow" | **Algorithm / algorithmic thinking** |
| "The stove" | **Computer architecture (hardware)** |
| "Pantry and filing system" | **Databases / data structures** |
| "Locks and alarms" | **Cybersecurity** |
| "What can never be cooked" | **Theoretical CS: computability and complexity limits** |
| "Mindset not a machine" | **Computational thinking** |

### Commented Python snippet - the four foundations on one tiny problem

```python
# Problem: "Print a report card line for every student in a class."

# DECOMPOSITION: split the big task into small, named pieces
def average(marks):                 # piece 1: compute one average
    return sum(marks) / len(marks)  # ALGORITHM: add all, divide by how many

def letter(avg):                    # piece 2: convert a number to a grade
    if avg >= 80: return "A"
    if avg >= 65: return "B"
    return "C"

# ABSTRACTION: the caller only needs "report_line(name, marks)";
# it never needs to know how average() or letter() work inside.
def report_line(name, marks):
    return f"{name}: {letter(average(marks))}"

# PATTERN RECOGNITION: every student needs the SAME treatment,
# so one loop replaces writing the same code 30 times.
class_marks = {"Ana": [90, 85], "Ben": [60, 70]}
for name, marks in class_marks.items():
    print(report_line(name, marks))
```

---

## 3. What to remember (the cheat-sheet)

- **CS definition:** study of computers and computational systems - **theory, development, application of software and algorithms**. **Interdisciplinary** (maths, logic, engineering).
- **People/dates:** Babbage - **Analytical Engine** (19th c.); **Turing - Turing Machine, 1936**; **Shannon - information theory** (mid-20th c.); FORTRAN & COBOL **1950s**; PCs **1970s-80s**.
- **Hardware chain:** vacuum tubes -> transistors -> integrated circuits.
- **9 core areas:** Algorithms & Data Structures; Programming Languages; Computer Architecture; AI & ML; Databases & Information Systems; Software Engineering; HCI; Cybersecurity; Theoretical CS. *(Memory hook: "A P A A D S H C T".)*
- **ML is a subset of AI.**
- **6 skills:** problem-solving, programming proficiency, mathematical foundations, critical thinking, collaboration & communication, adaptability.
- **4 foundations of CT:** decomposition, pattern recognition, abstraction, algorithm design. Zhang's text emphasises "logical reasoning, abstraction, decomposition, algorithmic thinking."
- **CT is not just for programmers** - it applies to biology, finance, social sciences, traffic planning.
- **Applications:** healthcare, finance, education, entertainment, transportation, scientific research.

## 4. Exam pitfalls

- **Listing without explaining.** "Decomposition, abstraction..." with no definition and no example earns few marks. Always: *name -> define -> example*.
- **Confusing AI and ML.** ML is a *subset* of AI, not a synonym.
- **Calling CT "thinking like a computer."** It is a way of *humans* solving problems so that a computer **or a human** can carry out the solution.
- **Mixing up Turing and Babbage.** Babbage = 19th-century machine design; Turing = 1936 theoretical machine.
- **Forgetting the interpersonal skills.** The skills list includes communication, collaboration and adaptability, not just programming and maths.
- **Only describing "skills" as technical** on the first study question ("extended view") - the word *extended* invites you to go beyond the list (see model answer).

## 5. Connections

- **Section 2:** algorithms/procedures (Zhang's "algorithm design" becomes Evans' precise definition of procedure and algorithm); universality links back to Turing.
- **Section 3:** decomposition + pattern recognition are literally what *recursion* does (the guide's Unit One page says so explicitly).
- **Section 4:** abstraction gets its own full section (data abstraction, ADTs).
- **Later units:** the nine areas map onto Unit 2 (algorithms/efficiency, abstract machines), Unit 3 (programming languages), Unit 4 (architecture-ish VMs, networks, databases, security, AI, ethics).

## 6. Study questions - ungraded practice

> These are from the Section 1 study guide. The guide says answers are **not graded**. Use the structure, then write your own answer in your own words.

### Q1. "What is your extended view on the skills required for success in computer science?"

**Answer structure (use this for any "skills / factors / qualities" question):**
1. **Opening definition/claim** - one sentence saying what CS is and why skills matter.
2. **Components (3-6), each = name + what it is + why it matters + a concrete example.**
3. **"Extended view"** - go beyond the textbook list: connect skills to each other and to a context (e.g., how CT underlies them).
4. **Conclusion** - one sentence tying the skills to success.

**Model answer.**
Computer science is the study of computers and computational systems and the theory, development and application of software and algorithms. Because it is interdisciplinary, success depends on a blend of technical, analytical and interpersonal skills.

*Problem-solving* is the ability to break a complex problem into manageable components, for example splitting a video game into character design, physics, sound and interface. *Programming proficiency* means fluency in several languages and paradigms, since Python suits data science while JavaScript suits the web. *Mathematical foundations* (discrete mathematics, calculus, linear algebra) underpin algorithms, graphics and machine learning. *Critical thinking* is what lets us design algorithms, debug code and optimise performance, such as isolating a bug in a web application step by step. *Collaboration and communication* matter because software is built by teams and must be explained to non-experts. *Adaptability* matters because tools change quickly, so learning new ones continually is part of the job.

Extending this view, these skills are not separate boxes: computational thinking is the thread connecting them. Decomposition drives problem-solving, abstraction drives good design and communication, and algorithmic thinking drives programming. Resilience (trying many approaches), creativity and ethical awareness also matter, because modern CS work affects healthcare, finance and society.

In conclusion, success in computer science requires technical depth, analytical rigour and human skills together, with computational thinking as the common foundation.

### Q2. "What are the core components of computational thinking?"

**Answer structure (definition -> components with examples -> conclusion):**
1. Define CT.
2. For each component: **name, definition, example**.
3. Show how they work *together* (a short worked mini-example).
4. Conclude why CT matters.

**Model answer.**
Computational thinking (CT) is the cognitive process of formulating problems and designing solutions so that they can be carried out by a computer or a human, emphasising logical reasoning, abstraction, decomposition and algorithmic thinking.

Its core components are: **(1) Decomposition** - breaking a complex problem into smaller, manageable parts that can be solved separately, e.g., a game split into character design, physics, sound and interface. **(2) Pattern recognition** - finding similarities among the parts so one general solution can be reused, e.g., spotting repeated logic and replacing it with a single function. **(3) Abstraction** - focusing on essential details while ignoring irrelevant ones, e.g., a ride-sharing app tracks location, availability and payment but ignores the car's engine type. **(4) Algorithm design** - developing a clear step-by-step solution, e.g., choosing MergeSort to order a large list efficiently.

Used together: to build a report-card program, decompose it (average, grade, print), notice every student is processed the same way (pattern), abstract each student to a name and marks, and write the steps as an algorithm. In conclusion, these four components turn a messy real-world problem into a precise procedure.

## 7. Active-recall question

> **Without looking back:** A city wants an app that tells residents when their garbage truck is arriving. Name the four computational-thinking foundations and give **one concrete example of each** for this app. Then say which foundation you would argue is most important and why. (Write it as: definition -> four examples -> a one-sentence conclusion.)
