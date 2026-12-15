# Section 3 – Databases and Big Data
*Reading 3, Section 3 (3.1–3.2)*

---
## 1. Stage 1 – Plain-English mental model

**A database is a very well-organised filing room, and the DBMS is the clerk.** You never walk into the room yourself; you hand the clerk a request ("all customers in Calgary who bought last month") and the clerk fetches, adds, changes or removes records safely, even if fifty people ask at once.

**Ways to organise the room:**
- **Spreadsheets that point at each other** (tables of rows and columns; a unique ID on each row; a column in one sheet holds the ID of a row in another to link them). This is the most common.
- **Family tree** (each item has exactly one parent, many children). Fast, but rigid.
- **Web of links** (items can have several parents). Flexible, but messy to manage.
- **Boxes of "things"** (each thing carries its own data and behaviour; can hold pictures, audio, video).
- **Folders of flexible documents** (each document can have lists and sub-lists inside; no fixed shape).

**Asking questions:** different filing rooms speak different "request languages". The common one is for spreadsheet-style rooms. Others are for tagged-text files, and for rooms made of three-word facts ("Alice – works-at – Acme").

**Safety rules for the clerk ("a bank transfer must not half-happen"):** all-or-nothing, never leave the room broken, don't let two jobs scramble each other, and once confirmed, never lose it even in a power cut. Also: keep **copies in several places** and keep **frequently used files on the desk** for speed.

**Big data** is when the room becomes a *warehouse the size of a city*: so much, arriving so fast, in so many shapes (tables, tweets, videos) that the single clerk can't cope. You need **many clerks working in parallel** across many buildings, and you must also ask "can I trust this stuff?"

---
## 2. Stage 2 – Academic translation

### 3.1 Databases and DBMS
- **Database** = an organised collection of data, stored and accessed electronically. Formally: a set of related data accessed using a **Database Management System (DBMS)**.
- **DBMS** = integrated software that lets users interact with one or more databases: entry, storage, retrieval of large quantities of information, and management of how it is organised; it also provides administration facilities. **Database system** = database + DBMS + associated applications.

**Data models** (how the logical structure is modelled):
| Model | Key idea | Notes |
|---|---|---|
| **Relational** | **Tables (relations)** of columns and rows; unique **key** identifies each row; rows = **records/tuples**; relationships through **foreign keys** | Queried with **SQL** |
| **Hierarchical** | Tree: parent/child; each child has **one** parent | Fast (relationships defined by system architecture) |
| **Network** | Like hierarchical but a record can have **multiple parents** (many-to-many) | More flexible but more complex to manage |
| **Object-oriented** | Information stored as **objects** (as in OOP) | Handles images, complex documents, audio and video |
| **Document** | Document-like structures with nested lists and maps | Common in **NoSQL** (e.g. **MongoDB**) for large distributed data |

**Query methods:** **SQL** (standard language for querying/manipulating relational databases: query, update, schema evolution); **XQuery** (queries collections of **XML** data; XML = markup language/file format for storing, transmitting and reconstructing data, human- and machine-readable; strong **Unicode** support); **SPARQL** (query language for **RDF** data, a **triple store** of **subject–predicate–object**; RDF is a major component of the W3C **Semantic Web**).

**Technology/structure:** **Storage engine** (stores/retrieves/manages data; e.g. InnoDB, MyISAM for MySQL; WiredTiger for MongoDB); **Transaction processing** (integrity; **ACID** = **A**tomicity, **C**onsistency, **I**solation, **D**urability); **Replication** (copies across nodes/locations for availability, redundancy, fault tolerance); **Caching** (stores frequently accessed data to speed retrieval).
**Impact:** banking, social networks, e-commerce, reservations, healthcare; AI/ML for predictive analytics and automation.

### 3.2 Big Data
- **Big Data** = extremely large, complex data sets that traditional data-processing software cannot handle; combine **structured, unstructured and semi-structured** data from transactions, social media, devices, video etc.; used to derive actionable insights. It is about the *framework* for analysing data to reveal patterns, trends and associations (especially about human behaviour), not just size.
- **Three Vs:** **Volume** (scale), **Velocity** (speed of generation/movement; real-time processing), **Variety** (structured plus unstructured: text, video, audio; requires preprocessing and metadata). Some add a fourth, **Veracity** (quality and accuracy).
- **Storage technologies:** **NoSQL** (MongoDB, Cassandra, Couchbase; many servers, no predefined schema); **Data warehouses** (Amazon Redshift, Google BigQuery; structured, optimised for fast retrieval and business intelligence).
- **Processing frameworks:** **Hadoop** (open-source; distributed processing across clusters with simple programming models; scales from one server to thousands); **Apache Spark** (real-time streaming; up to **100× faster than Hadoop MapReduce** for certain applications; supports SQL, streaming, ML, graph processing).
- **ML/AI tools:** TensorFlow, Apache Mahout. **Cloud:** AWS, Azure, Google Cloud provide scalable big-data services.
- **Society:** better decisions in healthcare, urban planning, finance, marketing; **privacy concerns** where useful data blurs into personal data → need policies/regulation.

### Vocabulary Bridge
| Plain-English | Formal term |
|---|---|
| Filing room | **Database** |
| The clerk | **DBMS** |
| Spreadsheet-style room | **Relational model (tables, rows/records/tuples, columns)** |
| ID on each row | **Primary/unique key** |
| Column that points at another sheet | **Foreign key** |
| Family tree room | **Hierarchical model** |
| Web of links room | **Network model** |
| Boxes of things room | **Object-oriented model** |
| Flexible folders room | **Document model / NoSQL** |
| Request language | **Query language (SQL, XQuery, SPARQL)** |
| Three-word facts | **RDF triples (subject–predicate–object)** |
| All-or-nothing, never broken, no scrambling, never lost | **ACID** |
| Copies in many places | **Replication** |
| Frequent files on the desk | **Caching** |
| City-sized warehouse | **Big data** |
| How much / how fast / how varied / how trustworthy | **Volume / Velocity / Variety / Veracity** |
| Many clerks in parallel | **Hadoop / Spark (distributed processing)** |

### Python snippet (relational model + SQL + ACID transaction)
```python
import sqlite3                                   # a small relational DBMS built into Python
db = sqlite3.connect(":memory:")                 # temporary in-RAM database
c = db.cursor()

c.execute("CREATE TABLE customer (id INTEGER PRIMARY KEY, name TEXT)")          # table + primary key
c.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, "
          "customer_id INTEGER REFERENCES customer(id), total REAL)")           # foreign key link

c.execute("INSERT INTO customer VALUES (1, 'Ana')")
try:
    c.execute("INSERT INTO orders VALUES (1, 1, 25.0)")
    # ... imagine a crash or an error HERE, after the first insert but before the commit ...
    c.execute("INSERT INTO orders VALUES (2, 1, 40.0)")
    db.commit()                                  # Atomicity+Durability: make ALL changes permanent
except Exception:
    db.rollback()                                # undo ALL changes: all-or-nothing

# SQL query joining two tables through the foreign key
for row in c.execute("SELECT name, total FROM customer JOIN orders "
                     "ON customer.id = orders.customer_id"):
    print(row)
```

---
## 3. What to remember
- Database vs. DBMS vs. database system (database + DBMS + applications).
- **5 data models:** relational, hierarchical, network, object-oriented, document. Key features of each (relational = tables + keys + foreign keys + SQL; hierarchical = one parent; network = many parents; document = nested, NoSQL, MongoDB).
- **3 query languages:** SQL, XQuery (XML), SPARQL (RDF triples).
- **ACID** = Atomicity, Consistency, Isolation, Durability.
- **Replication** (availability/fault tolerance); **caching** (speed); **storage engines** (InnoDB, MyISAM, WiredTiger).
- **Big data = 3 Vs** (Volume, Velocity, Variety) **+ Veracity**.
- **Tech:** NoSQL (MongoDB, Cassandra, Couchbase); warehouses (Redshift, BigQuery); Hadoop; Spark (up to 100× faster than MapReduce); TensorFlow, Mahout; cloud.
- **Societal:** better decisions vs. privacy concerns.

## 4. Exam pitfalls
- Don't write "ACID" without spelling out all four words and one line for each.
- "Three Vs" are Volume, Velocity, Variety; **Veracity is the optional fourth.** Don't invent "Value" unless you note it isn't in the reading.
- Hierarchical (one parent) vs. network (multiple parents): easily swapped.
- Foreign key ≠ primary key: the foreign key is the column that *references* another table's key.
- **Hadoop** distributes processing across clusters; **Spark** is known for real-time streaming and speed. Don't claim Spark is *always* 100× faster; the reading says "up to ... for certain applications".
- NoSQL means *no predefined schema*; not "no query language at all".
- Big data isn't only about size; mention variety and analysis for insight.

## 5. Connections
- **← Section 2:** cloud storage/computing hosts databases and big data; replication links to distributed systems.
- **→ Section 4:** privacy (data anonymisation, k-anonymity), access control on data.
- **→ Section 6:** e-commerce data mining, recommenders, personalisation use big data.
- **→ Section 7:** ML needs big data; GPUs/clouds.
- **→ Section 8:** privacy vs. utility of big data.
- **← Unit 1:** data abstraction/ADTs; the relational model is an abstraction over storage details.

## 6. Practice questions (UNGRADED PRACTICE – my own wording)
**Structure:** define → list components/types with example → compare/limit → conclude.

**Q1. Define a database and a DBMS and compare the main data models.**
*Model answer.* A database is an organised collection of data stored and accessed electronically; a DBMS is the software that lets users and applications capture, store, retrieve and administer it; together with applications they form a database system. Data models define the logical structure. The relational model uses tables of rows (records/tuples) and columns, with unique keys and foreign keys linking tables, queried by SQL. The hierarchical model is a tree in which each child has one parent, fast but rigid. The network model allows multiple parents (many-to-many), more flexible but harder to manage. The object-oriented model stores objects, able to hold images, audio and video. The document model stores nested documents and is common in NoSQL systems such as MongoDB. In conclusion, the choice depends on the data's shape and the required flexibility versus simplicity.

**Q2. What is Big Data? Describe its characteristics and key technologies.**
*Model answer.* Big Data is data so voluminous and complex that traditional software cannot process it, combining structured, unstructured and semi-structured sources to derive insights. Its characteristics are volume, velocity and variety, with veracity as a common fourth. Technologies: NoSQL databases and data warehouses for storage; Hadoop and Spark for distributed processing; TensorFlow and Mahout for ML; and cloud platforms for scalable storage. Benefits include better healthcare, planning and marketing decisions; the risk is privacy. Conclusion: big data changes how we process information but demands regulation.

## 7. Active-recall question
*Without looking:* A bank transfer subtracts $100 from account A and adds $100 to account B, and the power fails between the two steps. Which **ACID property** protects you, what should the database do, and which property guarantees that the confirmed transfer survives a later crash?
