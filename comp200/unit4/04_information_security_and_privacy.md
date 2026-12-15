# Section 4 – Information Security and Privacy Preservation
*Reading 3, Section 4 (4.1–4.2)*

---
## 1. Stage 1 – Plain-English mental model

**Security is about three promises:** *secret stays secret*, *nobody quietly changes it*, *it's there when you need it*.

**Everyday picture: a building.**
- A **threat** is anything that could hurt it: a burglar (deliberate) or someone leaving the door open (accident).
- A **defence** is a lock, an alarm, a guard, or a training session for staff.
- **Authentication** = the guard checks *who you are* (ID card, fingerprint, key fob).
- **Authorisation** = the guard then checks *which rooms you're allowed into*. Knowing who you are isn't the same as being allowed everywhere.

**Attacks on the road between buildings:** a crowd of fake visitors blocks the entrance so real ones can't get in; someone secretly stands between you and your friend, reading and even altering your letters; someone photographs every envelope passing by.

**Encryption = a secret code for letters.** Plain letter → scrambled letter, readable only with the key. Old kid-style codes (shift every letter along, or mix every letter with a secret pattern) are fun but easy to crack. A bigger old code with a short key got cracked once computers became fast.

**The padlock trick (public key):** Imagine you give the whole world **open padlocks** with your name on. Anyone can snap one shut around a box and send it to you; **only you hold the key** that opens it. No need to meet in advance to swap a secret. The maths behind the best-known version is that multiplying two giant primes is easy but un-multiplying (finding them from the answer) is brutally hard. Padlocks are slow, so people usually use them just to send a *small secret key*, then switch to a fast shared-key code for the bulk of the message. That's the "padlock" in your browser.

**Privacy** is a related but different promise: *even if the data is legitimately used, nobody should be able to point at you.* Ways: blur details ("age 34" → "30–39"), remove details, add a bit of noise, make sure you hide in a crowd of lookalikes, only collect what you need, ask permission first, and let several parties compute together without showing each other their data.

---
## 2. Stage 2 – Academic translation

### 4.1 Information security
**Information security** = protecting information and information systems from unauthorised access, use, disclosure, disruption, modification or destruction, to maintain **confidentiality, integrity and availability** (the **CIA triad**).
- **Threats:** potential events/actions that can harm by breaching security; intentional (cyberattacks) or accidental (user errors).
- **Defences:** technical (firewalls, antivirus) and procedural (security audits, awareness training).
- **Authentication:** verifying identity of a user/machine/entity; methods: passwords, biometric scans, security tokens.
- **Authorisation:** follows authentication; determines which resources an authenticated user may access and what operations they may perform.
- **Network threats:** **DDoS** (overwhelm a system's resources to make it unavailable); **man-in-the-middle** (intercept and alter communications between two parties); **packet sniffing** (capture packets to extract sensitive information).
- **Encryption:** encoding data so only authorised parties can read it; **plaintext → ciphertext**; **decryption** is the reverse.
- **Simple algorithms:** **Caesar cipher** (substitution; shifts characters); **XOR cipher** (plaintext XOR key). Not secure by modern standards but foundational.
- **DES (Data Encryption Standard):** *symmetric-key*; **56-bit key**, now too weak because brute force is feasible.
- **Public-key (asymmetric) cryptography:** key pair; **public key** shared openly and used to encrypt; **private key** secret and used to decrypt; allows secure communication over insecure channels without sharing a secret key in advance.
- **RSA** (Rivest–Shamir–Adleman, **1977**): one of the first public-key cryptosystems; four steps: **key generation, key distribution, encryption, decryption**. Security rests on the practical difficulty of **factoring the product of two large primes** (the factoring problem). RSA is **relatively slow**, so it is mostly used to transmit **shared (symmetric) keys** for bulk encryption. Used in **SSL/TLS** (secure browsing), **digital signatures** (integrity and authenticity), **SSH/secure file transfer**.
- **Web transmission security:** **HTTPS** = HTTP + TLS/SSL, encrypting requests and responses in transit; **TLS** is the successor to **SSL**.

### 4.2 Privacy preservation
**Privacy preservation** = practices and techniques that protect personal information from unauthorised access, use, disclosure or theft while allowing legitimate use (big-data analytics, ML, data sharing).
**Six essential issues:** (1) **data anonymisation** (removing PII, masking, aggregation); (2) **data minimisation** (collect only what is necessary; don't keep longer than needed); (3) **consent management**; (4) **data security**; (5) **regulatory compliance** (**GDPR** – EU; **CCPA** – California; **HIPAA** – U.S. health data); (6) **third-party data sharing**.
**Methods:**
- *Anonymisation techniques:* **generalisation** (exact age → age range), **suppression** (remove attributes), **perturbation** (add noise), **k-anonymity** (each person indistinguishable from at least k−1 others), **l-diversity** (extension: each group's sensitive column has at least l well-represented values).
- *Encryption* of data **at rest and in transit**.
- **Differential privacy:** share patterns of groups while withholding information about individuals; maximises query accuracy while minimising the chance of identifying entries.
- **Secure multiparty computation:** parties jointly compute a function while keeping inputs private.
- **Access control mechanisms:** **RBAC** (role-based), **ABAC** (attribute-based), **MAC** (mandatory).

### Vocabulary Bridge
| Plain-English | Formal term |
|---|---|
| Three promises | **Confidentiality, Integrity, Availability (CIA)** |
| Burglar / left door open | **Intentional vs. accidental threat** |
| Lock, alarm, training | **Defences** |
| "Who are you?" | **Authentication** |
| "What may you enter?" | **Authorisation** |
| Fake crowd blocks the door | **DDoS** |
| Someone secretly in the middle | **Man-in-the-middle attack** |
| Photographing envelopes | **Packet sniffing** |
| Scrambled letter | **Ciphertext** (original = **plaintext**) |
| Shift-the-letters code | **Caesar cipher** |
| One shared secret key | **Symmetric-key (e.g. DES)** |
| Open padlock / private key | **Public key / private key (asymmetric, e.g. RSA)** |
| Hard-to-undo multiplication | **Factoring problem** |
| Browser padlock | **HTTPS (TLS/SSL)** |
| Blur / remove / add noise | **Generalisation / suppression / perturbation** |
| Hide in a crowd | **k-anonymity** |
| Compute together without showing data | **Secure multiparty computation** |

### Python snippet (Caesar cipher + XOR cipher – the "simple algorithms")
```python
def caesar(text, shift):                     # substitution cipher: shift each letter along the alphabet
    out = ""
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')   # where this letter's alphabet starts
            out += chr((ord(ch) - base + shift) % 26 + base) # shift, wrap around after Z
        else:
            out += ch                         # leave spaces/punctuation alone
    return out

cipher = caesar("Hello", 3)                   # plaintext -> ciphertext ("Khoor")
print(cipher, caesar(cipher, -3))             # decryption = shift back (the key is 3)

def xor_cipher(data: bytes, key: int) -> bytes:
    return bytes(b ^ key for b in data)       # XOR each byte with the key

secret = xor_cipher(b"Hello", 42)
print(xor_cipher(secret, 42))                 # XOR twice with same key restores the original
```

---
## 3. What to remember
- **CIA triad**: confidentiality, integrity, availability.
- **Authentication vs. authorisation** (authentication first).
- **3 network threats:** DDoS, man-in-the-middle, packet sniffing.
- **Plaintext → ciphertext (encryption); reverse = decryption.**
- **Caesar cipher** (shift, substitution); **XOR cipher**; both insecure today.
- **DES:** symmetric, **56-bit** key, broken by brute force.
- **Public key:** public encrypts, private decrypts; no prior secret exchange.
- **RSA:** 1977; Rivest, Shamir, Adleman; 4 steps; based on factoring large primes; slow → used to send symmetric keys; uses: SSL/TLS, digital signatures, SSH.
- **HTTPS = HTTP + TLS/SSL; TLS succeeds SSL.**
- **Privacy: 6 issues** (anonymisation, minimisation, consent, data security, compliance, third-party sharing).
- **Methods:** generalisation, suppression, perturbation, k-anonymity, l-diversity, encryption at rest/in transit, differential privacy, secure multiparty computation, access control (RBAC, ABAC, MAC).
- **Laws:** GDPR (EU), CCPA (California), HIPAA (U.S. health).

## 4. Exam pitfalls
- Security ≠ privacy. Security protects systems/data from attack; privacy concerns appropriate use of personal data (they overlap, e.g. data security is *one* privacy issue).
- Authentication (who) vs. authorisation (what you can do). Never swap.
- In RSA the **public key encrypts, private key decrypts** (as the reading describes for confidentiality). Digital signatures use it for authenticity; mention the purpose.
- RSA is *not* used for bulk encryption because it is slow; say it transmits symmetric keys.
- DES is **symmetric** (one key, 56 bits), not public-key.
- k-anonymity (indistinguishable from k−1 others) vs. l-diversity (diversity of sensitive values). Don't define one with the other's words.
- Caesar/XOR are "foundational but not secure" – don't recommend them for real use.
- Spell out acronyms on first use (DDoS, RBAC, ABAC, MAC, TLS).

## 5. Connections
- **← Section 1:** OS protection/security services, isolation, access control.
- **← Section 2:** firewalls, encryption, HTTPS, network threats, IoT security concerns.
- **← Section 3:** access control on databases; privacy and big data.
- **→ Section 6:** SSL/TLS and PKI in e-commerce payments.
- **→ Section 7/8:** GenAI privacy/misinformation; privacy and security as ethical issues.

## 6. Practice questions (UNGRADED PRACTICE – my own wording)
**Structure:** define → list components with examples → compare/limits → conclude.

**Q1. Explain how public-key cryptography and RSA work and why they matter for web security.**
*Model answer.* Public-key (asymmetric) cryptography uses a pair of keys: a public key that can be shared openly and used to encrypt, and a private key kept secret and used to decrypt. It enables secure communication over insecure channels without a prior secret exchange. RSA (Rivest, Shamir, Adleman, 1977) follows four steps: key generation, key distribution, encryption and decryption. Its strength rests on the factoring problem: multiplying two large primes is easy but recovering them from the product is practically infeasible. RSA is relatively slow, so it is mostly used to exchange symmetric keys, which then perform the bulk encryption. It underpins SSL/TLS (HTTPS), digital signatures and SSH. In conclusion, RSA lets strangers establish secure sessions on the open Internet.

**Q2. Discuss the main techniques for preserving privacy.**
*Model answer.* Privacy preservation protects personal data while permitting legitimate use. Anonymisation includes generalisation, suppression, perturbation, k-anonymity and l-diversity. Encryption protects data at rest and in transit. Differential privacy shares group patterns without exposing individuals. Secure multiparty computation lets parties compute jointly without revealing inputs. Access control (RBAC, ABAC, MAC) restricts who may see data. These must be combined with data minimisation, consent and regulatory compliance (GDPR, CCPA, HIPAA). In conclusion, effective privacy needs legal, technical and procedural measures together.

**Q3. Distinguish authentication and authorisation, and describe three network threats.** Give definitions with examples (password/biometric vs. permission lists) and describe DDoS, man-in-the-middle, packet sniffing; conclude with one defence each (redundancy/filtering, encryption/TLS, encryption).

## 7. Active-recall question
*Without looking:* Why does a web browser use RSA to send only a small key rather than the whole web page, and what two properties of RSA (speed, and the underlying hard problem) explain that design?
