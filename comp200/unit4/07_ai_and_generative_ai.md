# Section 7 – Artificial Intelligence and Generative AI
*Reading 3, Section 7 (7.1–7.2)*

---
## 1. Stage 1 – Plain-English mental model

**AI = programs that do things we'd normally need human smarts for.** Two flavours: a **specialist** (great at one job: spotting faces, driving, searching) and a **generalist** (could turn its hand to anything like a person; this one doesn't exist yet in the reading's framing).

**How machines get smart (three teaching styles):**
- **Flashcards with answers on the back** (learn from examples that come with the right answer).
- **A pile of unlabelled photos to sort yourself** (spot hidden groupings and patterns).
- **Training a dog with treats** (try things, get feedback, do more of what pays off).

**Brain-inspired layers.** Picture a huge team of tiny decision-makers arranged in rows. Each row passes its opinion to the next. At first they're all wrong; the team is shown thousands of examples, told how wrong it was, and every member nudges its influence a tiny bit to be less wrong (work backwards from the mistake, like rolling downhill toward lower error). After many rounds the team is good.
- One team design is great for **pictures** (slides a small magnifying window over the image looking for patterns).
- Another is great for **sequences** (it remembers what came before in a sentence).
- The newest design looks at **all words at once and decides which ones matter most to each other**, no matter how far apart. This is what powers modern chat writing tools.

**Language skills:** hearing, sorting, understanding and writing human language.
**Old-school expert in a box:** a library of "if this, then that" rules from a human expert plus a reasoner that chains rules together to reach new conclusions.

**Generative AI = the learner that doesn't just label things; it makes new things** (text, pictures, music) in the style it absorbed. Three ways to build one: two rivals (a forger and a detective who improve each other); a squeeze-it-small-then-rebuild-it machine; and the "which words matter most" design. Training it eats huge amounts of data and computer power, so graphics chips and cloud help. The new risks: fakes, privacy leaks, and who owns the output.

---
## 2. Stage 2 – Academic translation

### 7.1 Concepts of AI
**AI** = simulation of human intelligence in machines programmed to think like humans and mimic their actions. **Narrow AI** (specific task: facial recognition, internet search, driving) vs. **general AI** (applies intelligence across a broad range of tasks, mimicking human cognitive ability).

**Machine learning (ML):**
- **Supervised learning:** learns from training data with inputs paired with the correct outputs; predicts outcomes.
- **Unsupervised learning:** finds hidden patterns/structure in **unlabeled** data.
- **Reinforcement learning:** learns decisions by interacting with an environment and using feedback.

**Deep learning (DL):** **neural networks** = layers of interconnected nodes (neurons) inspired by the brain.
- **CNN (convolutional neural network):** regularised feedforward network that learns features via filter (kernel) optimisation; de-facto standard in computer vision/image processing; also text, audio.
- **RNN (recurrent neural network):** for sequential data (text, speech, time series); recurrent connections feed output at one step back as input at the next, capturing temporal dependencies; used in handwriting and speech recognition, NLP, neural machine translation.
- **Transformer:** relies on **self-attention** instead of recurrence; dominant for NLP sequence tasks because of superior handling of long-range dependencies and greater parallelisability.
- **Training:** several stages from data preparation to evaluation; uses **backpropagation** and **gradient descent** to adjust neuron weights to minimise error.

**Natural language processing (NLP):** gives computers the ability to process natural-language data; tasks: speech recognition, text classification, natural-language understanding, natural-language generation.
**Expert systems:** solve complex problems by reasoning over a **knowledge base** (facts and rules) using an **inference engine** (applies rules to known facts to deduce new facts), with explanation and debugging abilities; among the first successful AI software (1970s, proliferated in the 1980s).
**Computer theory and technology for AI:** algorithms and data structures; computational complexity; **GPUs** (matrix/vector operations for deep learning); **TPUs** (Tensor Processing Units, built to accelerate deep learning); big data and cloud infrastructure.
**Applications:** healthcare (disease diagnosis, personalised medicine); transportation (autonomous vehicles, traffic management); finance (algorithmic trading, fraud detection); entertainment (content recommendation, e.g. Netflix, Spotify). AI is described as a **general-purpose technology**, like electricity or computers.

### 7.2 Generative AI
**Generative AI (GenAI/GAI)** = subset of AI that uses generative models to produce text, images, video or other data by learning the patterns of its training data; inputs often natural-language **prompts**. Focuses on statistical ML.
**Key feature:** **generative models learn the joint probability distribution of input data**, enabling generation of new instances (and interpolation between inputs); **discriminative models** predict a label from inputs.
**Three basic components:**
| Model | Structure | Typical use |
|---|---|---|
| **GAN** (Generative Adversarial Network) | **Generator** creates data; **discriminator** evaluates it against real data; they contest | Realistic images, photo enhancement, art, fashion/architecture design |
| **VAE** (Variational Autoencoder) | **Encoder** compresses data into a **latent space**; **decoder** reconstructs | Recommendation systems; generating missing data in sequences |
| **Transformer-based** | **Self-attention** weighs influence of words regardless of position | Human-like text: **GPT** (Generative Pre-trained Transformer), writing assistants, chatbots |
**Technology:** deep learning (CNNs, RNNs); GPUs/TPUs cut training time; big data and cloud supply data and infrastructure.
**Applications:** art (DALL-E), music, marketing content, product simulation, drug discovery (simulating compound effects), materials prediction (semiconductors, renewable energy).
**Ethical concerns:** misleading content, privacy, copyright; need policies/guidelines for responsible use.

### Vocabulary Bridge
| Plain-English | Formal term |
|---|---|
| Specialist / generalist | **Narrow AI / General AI** |
| Flashcards with answers | **Supervised learning** |
| Unlabelled photos to sort | **Unsupervised learning** |
| Dog-training with treats | **Reinforcement learning** |
| Team of tiny decision-makers in rows | **Neural network (layers of neurons)** |
| Nudge influence to be less wrong | **Backpropagation + gradient descent (adjust weights)** |
| Magnifying window over an image | **CNN** |
| Remembers what came before | **RNN** |
| Decides which words matter to each other | **Transformer / self-attention** |
| Expert's rule library + reasoner | **Expert system (knowledge base + inference engine)** |
| Chips with thousands of tiny workers | **GPU / TPU** |
| Forger vs. detective | **GAN (generator vs. discriminator)** |
| Squeeze small, rebuild | **VAE (encoder, latent space, decoder)** |
| Makes new things vs. labels things | **Generative vs. discriminative model** |
| The instruction you type | **Prompt** |

### Python snippet (a single artificial neuron learning by gradient descent)
```python
# One neuron: output = w * x. We want it to learn the rule y = 3x from examples (supervised learning).
data = [(1, 3), (2, 6), (3, 9)]   # (input x, correct output y) pairs: labelled training data
w = 0.0                           # the weight starts as a bad guess
lr = 0.05                         # learning rate = how big each nudge is

for epoch in range(100):          # repeat many training rounds
    for x, y in data:
        pred = w * x              # forward pass: the model's guess
        error = pred - y          # how wrong was it?
        grad = 2 * error * x      # gradient of squared error w.r.t. w (backpropagation, one layer)
        w -= lr * grad            # gradient descent: step downhill to reduce error

print(round(w, 3))                # approaches 3.0 -> the model has "learned" the pattern
```

---
## 3. What to remember
- **AI definition; narrow vs. general** (examples of narrow: facial recognition, search, driving).
- **3 ML types:** supervised (labelled), unsupervised (unlabelled patterns), reinforcement (feedback from environment).
- **Neural net types:** CNN (images), RNN (sequences), Transformer (self-attention, NLP).
- **Training:** backpropagation + gradient descent adjust weights to minimise error.
- **NLP tasks:** speech recognition, text classification, NL understanding, NL generation.
- **Expert system parts:** knowledge base + inference engine (1970s–80s).
- **Hardware:** GPUs (matrix operations), TPUs (deep learning).
- **Applications:** healthcare, transportation, finance, entertainment.
- **GenAI:** generates new data; learns joint probability distribution; **GAN** (generator/discriminator), **VAE** (encoder/latent space/decoder), **Transformer** (self-attention; GPT).
- **GenAI uses:** DALL-E art, music, marketing, product simulation, drug discovery, materials.
- **GenAI risks:** misleading content, privacy, copyright.

## 4. Exam pitfalls
- AI ⊃ ML ⊃ DL; GenAI is a **subset of AI** built mostly with deep learning. Don't treat them as synonyms.
- Supervised = labelled; unsupervised = unlabelled. Reinforcement is neither: it uses feedback/rewards.
- A **CNN** isn't "the" transformer; transformers use self-attention rather than recurrence or convolution.
- Discriminative models predict labels; generative models learn the joint distribution and create new data.
- In a GAN, **the generator creates; the discriminator judges.**
- Today's systems are **narrow AI**; general AI is the broader aspiration.
- Give concrete examples (Netflix recommendations, DALL-E, GPT) to get full marks.

## 5. Connections
- **← Section 3:** big data and cloud fuel ML; NoSQL/warehouses; TensorFlow.
- **← Section 1/5:** GPUs originated in graphics; ML in graphics; AI NPCs in the metaverse.
- **← Section 6:** recommenders, chatbots, NLP, predictive analytics.
- **→ Section 8:** bias, fairness, black-box transparency, unemployment, misinformation, copyright.
- **← Unit 1/2:** algorithms, complexity; **← Section 4:** privacy in training data.

## 6. Practice questions (UNGRADED PRACTICE – my own wording)
**Structure:** definition → components/types with examples → limits/ethics → conclusion.

**Q1. Describe the essential components of AI.**
*Model answer.* AI simulates human intelligence in machines; narrow AI performs specific tasks while general AI would apply intelligence broadly. Its essential components are machine learning (supervised, unsupervised, reinforcement), deep learning using neural networks (CNNs for images, RNNs for sequences, transformers using self-attention), trained with backpropagation and gradient descent; NLP; and expert systems with a knowledge base and inference engine. It depends on algorithms, GPUs/TPUs, big data and cloud. Applications span healthcare, transportation, finance and entertainment. Conclusion: AI is a general-purpose technology tightly tied to advances in computer science.

**Q2. What is generative AI and how do GANs, VAEs and transformers work?**
*Model answer.* Generative AI is a subset of AI whose models learn the patterns/joint distribution of training data and then produce new text, images, video or music from prompts. A GAN pits a generator against a discriminator; a VAE encodes data into a latent space and decodes it; transformers use self-attention to weigh words regardless of position (GPT). Uses include art, text, drug discovery. Risks: misleading content, privacy, copyright, so policy is required. Conclusion: it creates rather than merely classifies, with large benefits and responsibilities.

## 7. Active-recall question
*Without looking:* Explain, in two sentences, the difference between **supervised** and **unsupervised** learning, and then say which of the two a spam filter trained on emails already marked "spam / not spam" uses.
