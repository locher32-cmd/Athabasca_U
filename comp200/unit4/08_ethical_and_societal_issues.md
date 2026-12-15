# Section 8 – Ethical and Societal Issues in Computing and Information Systems
*Reading 3, Section 8 (8.1–8.2)*

---
## 1. Stage 1 – Plain-English mental model

**Every powerful tool brings "should we?" questions along with "can we?".** Think of a town that suddenly gets a super-powered library, a super-fast road network and a super-clever robot clerk. Wonderful, but:

1. **Privacy:** the robot clerk notes everything about you. Who gets to read the notes? Did you agree?
2. **Security:** burglars get cleverer as the locks do. How do you stay safe without turning the town into a prison?
3. **Fairness (bias):** if the clerk learned from a town's old habits, it may repeat old unfairness, quietly and at speed.
4. **Responsibility and openness:** when the robot makes a bad call, who answers for it? And if nobody, even its builders, can explain *why* it decided that, how can you question it? (a sealed "black box").
5. **Jobs:** if robots do more jobs, people need new ways to earn a living and retrain.
6. **Access gap:** some families have the fast road and the library; others don't, so the gap between them grows.

**What can we do about it?** Write clear rules of thumb for builders, have governments set laws, teach both builders and the public, bring in people from many fields (not just engineers), and make sure those who'll be affected get a voice.

---
## 2. Stage 2 – Academic translation

### 8.1 Six core issues
| Issue | Key content from the reading |
|---|---|
| **Privacy and data protection** | Right to privacy: how personal info is collected, stored, used, shared. Tension between big-data utility and individual privacy; companies may exploit data for profit without transparent consent; challenge = strong protection without hindering technology |
| **Security** | Protecting systems, networks and data from malicious attacks (integrity and confidentiality); threats grow more sophisticated; challenge = continuous security without infringing user freedoms or privacy |
| **Bias and fairness** | **Bias** = unjustified preferences or disadvantages for specific groups due to skewed data or algorithms; fairness requires transparent, equitable algorithms; de-biasing is hard because bias reflects broader societal inequalities and corrections can introduce new bias |
| **Accountability and transparency** | Holding creators/operators accountable; transparency = openness about how technologies work; many AI systems, especially deep learning, are opaque "**black boxes**"; making them understandable to non-experts is technically and practically challenging |
| **Technological unemployment** | Automation and AI may displace jobs → unemployment and economic disparities; need to rethink education, employment policy, economic structures; support **transition and re-skilling** |
| **Digital divide** | Gap between those with access to modern information and communication technology and those without; exacerbates socioeconomic disparities; requires addressing infrastructural, economic and educational disparities |

### 8.2 Strategies
1. **Ethical guidelines and frameworks** for developers and companies (clear principles).
2. **Government regulation** (data protection, AI governance, cybersecurity laws).
3. **Education** of both technology creators and the public.
4. **Interdisciplinary collaboration** (computer science + social sciences + philosophy + law).
5. **Inclusive participation:** diverse voices in development and governance, especially those most likely to be affected.

### Vocabulary Bridge
| Plain-English | Formal term |
|---|---|
| Who reads the notes? | **Privacy and data protection** |
| Keeping safe without a prison | **Security vs. freedom/privacy trade-off** |
| Repeats old unfairness | **Algorithmic bias / fairness** |
| Sealed box nobody can explain | **Opaque "black box" / lack of transparency** |
| Who answers for the call? | **Accountability** |
| Robots taking jobs | **Technological unemployment** |
| Retraining | **Re-skilling** |
| Access gap | **Digital divide** |
| Rules of thumb for builders | **Ethical guidelines/frameworks** |
| Laws | **Regulation (data protection, AI governance, cybersecurity)** |
| Many fields, many voices | **Interdisciplinary approach; inclusive governance** |

### Python snippet (how bias creeps in: a model that just copies past decisions)
```python
# Historical hiring data: group A was mostly hired, group B mostly rejected (skewed data).
history = [("A", 1)] * 8 + [("A", 0)] * 2 + [("B", 1)] * 2 + [("B", 0)] * 8   # (group, hired?)

def learned_hire_rate(group):                  # a "model" that learns only from the past
    rows = [hired for g, hired in history if g == group]
    return sum(rows) / len(rows)

for g in ("A", "B"):
    print(g, "predicted hire probability:", learned_hire_rate(g))
# Output 0.8 vs 0.2: the model reproduces the unfairness in its training data even
# though it never "intended" to discriminate. Fix = audit data, measure fairness, add oversight.
```

---
## 3. What to remember
- **Six issues:** privacy/data protection; security; bias and fairness; accountability and transparency; technological unemployment; digital divide.
- **Black box** = opaque deep-learning AI.
- **Bias** = unjustified preferences/disadvantages due to skewed data/algorithms; hard to de-bias.
- **Digital divide** definition.
- **Five strategies:** ethical frameworks, government regulation, education, interdisciplinary collaboration, diverse/inclusive participation.
- **Laws named elsewhere in the reading:** GDPR, CCPA, HIPAA.
- Challenge pattern: each issue is a **balance** (e.g. privacy vs. utility; security vs. freedom).

## 4. Exam pitfalls
- Don't just list issues. For each, give **definition + why it matters + challenge + example**.
- Distinguish **privacy** (appropriate use of personal data) from **security** (protection against attack).
- Bias comes from **data and algorithms**, and reflects societal inequalities. It's not only "programmer prejudice".
- **Transparency** (openness about workings) vs. **accountability** (answerability for outcomes). Different ideas.
- Always give **strategies** when the question says "address/deal with".
- Link to concrete technologies from earlier sections (big data, AI, GenAI, metaverse) to show breadth.

## 5. Connections
- **← Section 3:** big data and privacy. **← Section 4:** privacy preservation, GDPR/CCPA/HIPAA, security.
- **← Section 7:** bias, black boxes, GenAI misinformation, copyright; job automation.
- **← Section 2:** digital divide, net neutrality, censorship, cyber threats.
- **← Section 5:** content moderation, deepfake-style manipulation, unequal access to VR/metaverse.
- **← Section 6:** consent and personalisation.

## 6. Practice questions (UNGRADED PRACTICE – my own wording)
**Structure:** define the issue → describe each of the main issues with a challenge and example → strategies → conclusion.

**Q1. Discuss the main ethical and societal issues in computing and information systems and strategies to address them.**
*Model answer.* Computing's growing influence raises six main issues. Privacy and data protection concern how personal data is collected and shared; companies may exploit it without consent, and balancing big-data utility with privacy is hard. Security concerns defending systems against increasingly sophisticated attacks without infringing freedoms. Bias and fairness arise when skewed data or algorithms disadvantage groups, and de-biasing is difficult. Accountability and transparency matter because deep-learning systems are opaque black boxes. Technological unemployment arises as automation displaces jobs. The digital divide separates those with and without technology access. Strategies include ethical guidelines, government regulation, education, interdisciplinary collaboration and inclusive participation. In conclusion, responsible technology requires cooperation among developers, companies, governments and society.

**Q2. What is the digital divide and how can it be reduced?** Define; explain consequences (socioeconomic disparities); mention infrastructure, economic, educational factors; conclude with policy and education measures.

## 7. Active-recall question
*Without looking:* Pick **one** of the six issues and write a four-sentence answer using the structure *definition → why it matters → challenge → one strategy from 8.2*.
