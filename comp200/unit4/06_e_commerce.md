# Section 6 – Computer Applications for E-Commerce
*Reading 3, Section 6 (6.1–6.2)*

---
## 1. Stage 1 – Plain-English mental model

**E-commerce = running a shop where the shop, the till, the shop assistant and the delivery slip are all on the internet.**

What must work for such a shop?
1. **Trust:** customers must be able to hand over card details without a stranger reading them. → *locked-box connection + a system that proves who owns which lock.*
2. **Knowing your customers:** the shop watches what people buy together ("people who buy tents buy torches"), sorts shoppers into similar groups, guesses what you'll like from people like you, and predicts what will sell next month.
3. **Speed anywhere:** keep copies of popular pages in many cities (so they load fast) and rent computing power only when busy.
4. **Help on tap:** a chat helper answers questions and a smart search understands "cheap red running shoes".
5. **Phones:** the shop works on a small screen or an app.
6. **Ready-made shop kits:** you don't build the till yourself. You rent a shop kit, a payment service, and a "who visited / who bought" tracker.
7. **Self-running contracts:** deals that execute themselves when conditions are met, and markets with no middle company.

---
## 2. Stage 2 – Academic translation

**E-commerce (electronic commerce)** = conducting business transactions over the internet: buying/selling goods and services, transferring funds, handling customer service digitally.

### 6.1 Fundamental methods, algorithms and technologies
| Area | Item | What it does |
|---|---|---|
| **Encryption and security** | **SSL/TLS** | Encrypts data transferred over the internet → secure transactions |
| | **PKI (Public Key Infrastructure)** | Supports distribution and identification of encryption keys |
| **Data mining and analysis** | **Association rule learning** | Finds relationships between items; **market basket analysis** → product recommendation |
| | **Cluster analysis** | Segments customers into groups with similar behaviour → targeted marketing, product placement |
| **ML and AI** | **Recommender systems** | e.g. **collaborative filtering**: recommend based on past behaviour and similarity to other users |
| | **Predictive analytics** | Predicts customer behaviour, sales trends, inventory demand |
| **Internet/network computing** | **Cloud computing** | Scalable resources without large upfront hardware investment |
| | **CDNs (Content Delivery Networks)** | Fast delivery by **caching content** at various points in the network |
| **AI** | **Chatbots / virtual assistants** | Handle customer-service queries and shopping help |
| | **NLP** | Makes e-commerce search understand human language → more relevant results |
| **Mobile** | **Mobile commerce** (responsive/mobile platforms); **app-based e-commerce** | Accessibility on all devices; enriched interfaces |
| **Big data** | **Customer insights**; **personalisation engines** | Understand preferences/buying patterns; tailor experiences and promotions → engagement and conversion |

### 6.2 Tools and platforms
- **E-commerce platforms:** **Shopify, Magento, WooCommerce** (hosting, shopping cart, inventory management).
- **Payment processing:** **PayPal, Stripe, Square** (payment gateways and processing).
- **Analytics and CRM:** **Google Analytics** (tracks user behaviour); **Salesforce** (manages customer relationships, CRM).
- **Blockchain:** **smart contracts** (automate/secure digital contracts, transparency, less fraud); **decentralised marketplaces** (peer-to-peer without central authority).

### Vocabulary Bridge
| Plain-English | Formal term |
|---|---|
| Locked-box connection | **SSL/TLS (HTTPS)** |
| System proving who owns which lock | **Public Key Infrastructure (PKI)** |
| "People who buy X buy Y" | **Association rule learning / market basket analysis** |
| Sorting shoppers into similar groups | **Cluster analysis (customer segmentation)** |
| Guess from people like you | **Collaborative filtering (recommender system)** |
| Predict next month | **Predictive analytics** |
| Copies of popular pages in many cities | **CDN (caching)** |
| Chat helper | **Chatbot / virtual assistant** |
| Smart search | **Natural Language Processing (NLP)** |
| Shop on a phone | **Mobile commerce / app-based e-commerce** |
| Tailor-made shop front | **Personalisation engine** |
| Self-running contract | **Smart contract (blockchain)** |
| Market without middle company | **Decentralised marketplace** |
| Who bought / who visited tracker; customer address book | **Google Analytics; CRM (Salesforce)** |

### Python snippet (market-basket idea: association rule "support" and "confidence")
```python
baskets = [                                   # each list = one customer's purchase
    {"tent", "torch", "stove"},
    {"tent", "torch"},
    {"tent", "boots"},
    {"torch", "boots"},
]

def support(items):                           # fraction of baskets containing ALL these items
    return sum(items <= b for b in baskets) / len(baskets)

def confidence(a, b):                         # of baskets with A, what fraction also have B?
    return support(a | b) / support(a)

print("support(tent & torch) =", support({"tent", "torch"}))   # 2/4 = 0.5
print("confidence(tent -> torch) =", confidence({"tent"}, {"torch"}))  # 2/3 = 0.67
# A high confidence suggests: recommend torches to people buying tents (market basket analysis)
```

---
## 3. What to remember
- **Definition** of e-commerce (transactions, funds transfer, customer service).
- **Security:** SSL/TLS, PKI.
- **Data mining:** association rule learning (market basket analysis), cluster analysis (customer segmentation).
- **ML/AI:** recommender systems (collaborative filtering), predictive analytics, chatbots, NLP search.
- **Infrastructure:** cloud, CDNs (caching).
- **Mobile:** m-commerce, apps. **Big data:** customer insights, personalisation engines.
- **Tools:** Shopify/Magento/WooCommerce; PayPal/Stripe/Square; Google Analytics/Salesforce; smart contracts and decentralised marketplaces.

## 4. Exam pitfalls
- Match each technique to its **purpose** (e.g. clustering → segmentation; association rules → recommendations/basket analysis). Listing names alone earns few marks.
- **SSL/TLS encrypts data in transit; PKI manages keys/identity.** Not the same.
- Collaborative filtering = based on *similar users' behaviour*, not product content.
- Google Analytics tracks **behaviour**; Salesforce manages **customer relationships**. Don't swap.
- Don't mention an unlisted technology as if the reading covered it; if you add one, say so as extra.

## 5. Connections
- **← Section 2:** HTTPS, cloud, CDN caching, mobile web.
- **← Section 3:** big data, data mining, personalisation.
- **← Section 4:** SSL/TLS, PKI, RSA, privacy.
- **← Section 7:** recommender systems, chatbots, NLP, predictive analytics are AI.
- **→ Section 8:** privacy and consent, bias in recommendations.

## 6. Practice questions (UNGRADED PRACTICE – my own wording)
**Structure:** define → group the technologies into categories with examples → benefit/limit → conclusion.

**Q1. Explain how computing disciplines support e-commerce.**
*Model answer.* E-commerce is conducting business transactions over the internet. Security disciplines (SSL/TLS, PKI) protect payments. Data mining (association rule learning for market-basket analysis, cluster analysis for customer segments) reveals buying patterns. Machine learning and AI provide recommender systems (collaborative filtering), predictive analytics, chatbots and NLP-powered search. Network computing offers cloud scalability and CDNs that cache content for fast delivery. Mobile technologies extend reach; big data powers customer insights and personalisation. In conclusion, e-commerce integrates many computing disciplines to be secure, scalable and personalised.

**Q2. Describe the tools and platforms commonly used to run an online store.** Cover platforms (Shopify, Magento, WooCommerce), payments (PayPal, Stripe, Square), analytics/CRM (Google Analytics, Salesforce), blockchain (smart contracts, decentralised marketplaces) with the purpose of each, then conclude.

## 7. Active-recall question
*Without looking:* A shop notices that many customers buying a tent also buy a torch. Which data-mining technique found this, what is it called when used for product suggestions, and how is it different from **cluster analysis**?
