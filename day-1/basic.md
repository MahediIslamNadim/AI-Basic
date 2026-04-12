# Day 1 — AI-এর একদম বেসিক ভিত্তি

## আজকের লক্ষ্য

আজ তুমি এই ৬টা জিনিস পরিষ্কারভাবে বুঝবে:

1. **AI কী**
2. **Machine Learning কী**
3. **Deep Learning কী**
4. **Neural Network কী**
5. **LLM কী**
6. **Transformer কী — খুব basic idea**

আজকে heavy coding না।
আজকের focus: **বোঝা + map তৈরি করা**।

---

# Part 1: AI আসলে কী?

## AI (Artificial Intelligence)

AI মানে এমন system, যা data দেখে কিছু **শিখতে**, **বোঝার মতো আচরণ করতে**, বা **decision নিতে** পারে।

সহজ উদাহরণ:

* YouTube কোন ভিডিও suggest করে
* Google Translate অনুবাদ করে
* ChatGPT তোমার প্রশ্নের উত্তর দেয়
* Camera face detect করে

### সহজভাবে মনে রাখো

**AI = মানুষের কিছু বুদ্ধির কাজ মেশিন দিয়ে করানো**

---

# Part 2: Machine Learning কী?

Machine Learning (ML) হলো AI-এর একটি অংশ।

এখানে আমরা মেশিনকে সরাসরি সব rule লিখে দিই না।
বরং **অনেক data দিই**, তারপর machine সেই data থেকে pattern শিখে নেয়।

### উদাহরণ

ধরো, তুমি মেশিনকে 1000টা cat image আর 1000টা dog image দেখালে।
তাহলে machine শিখবে:

* cat দেখতে কেমন
* dog দেখতে কেমন

তারপর নতুন image দিলে prediction করবে।

### সহজ ফর্মুলা

**Data + Pattern Learning = Machine Learning**

---

# Part 3: Deep Learning কী?

Deep Learning হলো Machine Learning-এর advanced অংশ।

এখানে model অনেক layer ব্যবহার করে।
এই layer-গুলো ধাপে ধাপে feature শিখে।

### উদাহরণ

একটা image model:

* প্রথম layer: line চিনে
* দ্বিতীয় layer: shape চিনে
* তৃতীয় layer: face বা object চিনে

### সহজভাবে

**Deep Learning = অনেক layer-ওয়ালা learning system**

---

# Part 4: Neural Network কী?

Neural Network হলো Deep Learning-এর মূল জিনিস।

এটা মানুষের brain থেকে অনুপ্রাণিত idea।

Brain-এ যেমন neuron আছে,
তেমনি Neural Network-এ অনেক ছোট “node” থাকে।

প্রতিটি node input নেয়, ছোট calculation করে, তারপর output দেয়।

## খুব সহজ উদাহরণ

ধরো input:

* বয়স
* পড়ার সময়
* প্র্যাকটিসের সময়

এগুলো দেখে model predict করতে পারে:

* exam result ভালো হবে কি না

### Neural Network-এর ৩টা basic অংশ

1. **Input layer** — data নেয়
2. **Hidden layer** — ভেতরে process করে
3. **Output layer** — result দেয়

---

# Part 5: LLM কী?

LLM = **Large Language Model**

এটা এমন এক ধরনের model, যা **ভাষা** নিয়ে কাজ করে।

এগুলো অনেক বড় text data পড়ে শেখে:

* sentence structure
* শব্দের meaning
* context
* next word prediction
* question answering
* summarization
* translation

### উদাহরণ

* ChatGPT
* Llama
* Qwen
* Mistral
* Gemma

### সহজভাবে

**LLM = ভাষা বোঝা ও ভাষা তৈরি করা model**

---

# Part 6: LLM কীভাবে কাজ করে — একদম সহজ ভাষায়

LLM magical কিছু না।
এটা আসলে text-এর pattern শেখে।

ধরো sentence:

> "I am going to ____"

মডেল predict করে next word কী হতে পারে:

* school
* market
* sleep

এভাবে কোটি কোটি sentence দেখে model language pattern শিখে।

### ৩ ধাপে মনে রাখো

1. **Training** — model অনেক text দেখে
2. **Pattern learning** — কোন শব্দের পরে কী আসে, context কী, relation কী
3. **Generation** — তোমার prompt দেখে নতুন output বানায়

---

# Part 7: Transformer কী?

Transformer হলো modern LLM-এর মূল architecture।

ChatGPT-type model, Llama, Qwen — অনেক modern language model Transformer-based।

## কেন এটা গুরুত্বপূর্ণ?

আগের model-গুলো long context ভালো handle করতে পারত না।
Transformer “attention” ব্যবহার করে sentence-এর কোন শব্দ কোন শব্দের সাথে সম্পর্কিত সেটা ভালোভাবে বুঝতে পারে।

### Example

Sentence:

> “Nadim robot বানায় কারণ সে technology ভালোবাসে।”

এখানে “সে” বলতে কাকে বোঝানো হয়েছে?
Transformer context দেখে বুঝতে চেষ্টা করে “সে” = “Nadim”।

### খুব সহজ সংজ্ঞা

**Transformer = এমন architecture, যা sentence-এর গুরুত্বপূর্ণ অংশগুলোর দিকে attention দেয়**

---

# Part 8: আজকের সবচেয়ে important ৬টা keyword

এগুলো মুখস্থ না, **বোঝো**:

## 1) Data

মডেল শেখার কাঁচামাল

## 2) Model

যেটা data দেখে pattern শিখে

## 3) Training

শেখানোর process

## 4) Inference

নতুন input দিলে output দেওয়া

## 5) Parameter

Model-এর internal number/weight

## 6) Prompt

তুমি model-কে যা input দাও

---

# Part 9: AI-এর family tree

এটা খুব important। এভাবে মনে রাখো:

**AI**
└── **Machine Learning**
  └── **Deep Learning**
    └── **Neural Networks**
      └── **Transformers**
        └── **LLMs**

এটা clear থাকলে পরে আর confusion হবে না।

---

# Part 10: Real-world example

ধরো তুমি MYRA robot বানাবে।

তাহলে:

* **AI** = robot যেন smart হয়
* **ML** = sensor data দেখে pattern শেখে
* **Deep Learning** = complex data handle করে
* **Neural Network** = decision engine
* **Transformer / LLM** = language বুঝে, command নেয়, reply দেয়
* **Hugging Face** = model খোঁজা, download করা, use করা

---

# Part 11: আজকের ছোট practical task

আজ terminal-এ model run করব না।
আজ শুধু Python environment ready আছে কি না check করবে।

## Task 1

Terminal / CMD-তে লিখবে:

```bash
python --version
```

অথবা

```bash
python3 --version
```

## Task 2

তারপর লিখবে:

```bash
pip --version
```

## Task 3

একটা test file বানাও: `test.py`

```python
print("Hello AI")
```

তারপর run করো:

```bash
python test.py
```

---

# Part 12: আজকের notebook-style লিখিত practice

খাতায় বা note app-এ এই ৫টার উত্তর নিজের ভাষায় লিখবে:

1. AI কী?
2. Machine Learning কী?
3. Deep Learning কেন আলাদা?
4. Neural Network কী?
5. LLM কীভাবে text generate করে?

---

# Part 13: আজকের mini quiz

নিজে উত্তর দাও:

### Q1

AI আর Machine Learning কি একই জিনিস?

### Q2

Deep Learning কি Machine Learning-এর ভেতরে পড়ে?

### Q3

Neural Network-এর কাজ কী?

### Q4

LLM কি image model?

### Q5

Transformer কেন important?

---

# Part 14: আজকের homework

আজকের homework ৩টা:

## Homework A

এই terms গুলো ১ লাইনে লিখে meaning দাও:

* AI
* ML
* DL
* Neural Network
* LLM
* Transformer

## Homework B

নিজের ভাষায় লিখো:
**“ChatGPT কীভাবে কাজ করে?”**
৫–৭ লাইনে

## Homework C

Python version check করে result save করো

---

# Part 15: আজকের শেষে কী clear হওয়া দরকার

Day 1 শেষে তুমি যেন confidently বলতে পারো:

* AI হলো broad field
* ML হলো AI-এর subset
* DL হলো ML-এর subset
* Neural Network হলো DL-এর core
* Transformer হলো modern language model architecture
* LLM হলো language নিয়ে কাজ করা বড় model

---

# Part 16: খুব সহজ revision note

এটা মুখে মুখে বলার মতো করে লিখছি:

> AI হলো smart system।
> Machine Learning data থেকে pattern শেখে।
> Deep Learning অনেক layer ব্যবহার করে।
> Neural Network হলো সেই layer-based system।
> LLM অনেক text পড়ে language pattern শেখে।
> Transformer attention ব্যবহার করে context ভালো বুঝে।

---

# আজকের target summary

আজ coding mastery না।
আজ confusion দূর করা।

আজকে তুমি foundation বসাবে।
আগামীকাল থেকে একটু একটু করে technical হবো।

## আজকের কাজ শেষের checklist

* [ ] AI কী বুঝেছি
* [ ] ML, DL, Neural Network পার্থক্য বুঝেছি
* [ ] LLM basic idea বুঝেছি
* [ ] Transformer নামটা clear হয়েছে
* [ ] Python installed কি না check করেছি
* [ ] ৫টা short note লিখেছি
