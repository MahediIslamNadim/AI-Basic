# AI-Basic — Artificial Intelligence Fundamentals (Bengali)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Language](https://img.shields.io/badge/Language-Bengali%20%26%20Python-green)

বাংলায় একদম শূন্য থেকে Artificial Intelligence (AI) ও Python for AI শেখার সহজ, ধাপে ধাপে স্টাডি নোট এবং রানযোগ্য অনুশীলন সংগ্রহ।

## Lesson Index

| Day | Topic | Study Note | Runnable Script |
| :--- | :--- | :--- | :--- |
| **Day 1** | AI-এর একদম বেসিক ভিত্তি (Core AI Concepts) | [`day-1/basic.md`](./day-1/basic.md) | [`day-1/check_env.py`](./day-1/check_env.py) |
| **Day 2** | Python for AI — ডেটা ধরার প্রথম বাস্তব অনুশীলন | [`day-2/python-for-ai.md`](./day-2/python-for-ai.md) | [`day-2/day2_practice.py`](./day-2/day2_practice.py) |

## Repository Structure

```text
AI-Basic/
├── .github/
│   └── dependabot.yml        # Weekly pip dependency update checks
├── day-1/
│   ├── basic.md              # AI fundamentals in Bengali
│   └── check_env.py          # Python / pip / NumPy / Pandas environment check
├── day-2/
│   ├── python-for-ai.md      # Hands-on Python for AI data handling
│   └── day2_practice.py      # Runnable Python, NumPy, and Pandas practice
├── tests/
│   └── test_ai_basic.py      # Automated unittest suite
├── requirements.txt
├── .gitignore
├── LICENSE                   # MIT License
└── README.md
```

## How to Run & Test

```bash
git clone https://github.com/MahediIslamNadim/AI-Basic.git
cd AI-Basic
pip install -r requirements.txt
```

Run the scripts and unit tests:

```bash
python3 day-1/check_env.py
python3 day-2/day2_practice.py
python3 -m unittest discover -s tests -v
```

## Related Learning Ecosystem

For the full multi-part open-source curriculum (including AI Math, Deep Learning, Vision & Edge AI), see [Part-00-Master-Index](https://github.com/MahediIslamNadim/Part-00-Master-Index).

## Author & License

Created by **Mahedi Islam Nadim**. Licensed under the MIT License — see [LICENSE](./LICENSE) for details.
