# Day 2 — Python for AI-এর শুরু

## আজকের লক্ষ্য

আজ তুমি এই জিনিসগুলো শিখবে:

1. Python দিয়ে basic data handle করা
2. `list` আর `dictionary` বুঝা
3. `for loop` আর `if` ব্যবহার করা
4. NumPy কী, Pandas কী — basic idea
5. ছোট data নিয়ে practice করা

আজ heavy theory না, heavy deep learning-ও না।
আজকের কাজ হলো **AI শেখার জন্য Python হাত খুলে ফেলা**।

---

# Part 1: AI-এর জন্য Python কেন দরকার?

কারণ AI কাজের প্রায় সব জায়গায় Python লাগে:

* data load করা
* data clean করা
* model run করা
* Hugging Face use করা
* dataset বানানো
* automation করা

সহজভাবে:

**Python = AI কাজের main language**

---

# Part 2: সবচেয়ে দরকারি Python basics

## 1) Variable

```python
name = "Nadim"
age = 17
```

এখানে:

* `name` এ text রাখা হয়েছে
* `age` এ number রাখা হয়েছে

---

## 2) List

List মানে অনেক data একসাথে রাখা।

```python
numbers = [10, 20, 30, 40]
print(numbers)
print(numbers[0])
```

এখানে:

* `numbers[0]` = প্রথম item
* output হবে `10`

---

## 3) Dictionary

Dictionary key-value আকারে data রাখে।

```python
student = {
    "name": "Nadim",
    "age": 17,
    "skill": "AI"
}

print(student["name"])
print(student["skill"])
```

---

## 4) If condition

```python
age = 17

if age >= 18:
    print("Adult")
else:
    print("Not adult")
```

---

## 5) For loop

```python
numbers = [10, 20, 30]

for n in numbers:
    print(n)
```

এটা list-এর প্রতিটি item এক এক করে print করবে।

---

# Part 3: AI-style ছোট Python practice

## Example 1 — marks check

```python
marks = [40, 65, 80, 30, 90]

for m in marks:
    if m >= 50:
        print(m, "Pass")
    else:
        print(m, "Fail")
```

এখানে তুমি data নিয়ে decision নিচ্ছ।

এটাই AI না, কিন্তু AI-এর আগে এই logic খুব দরকার।

---

## Example 2 — student info

```python
students = [
    {"name": "Nadim", "marks": 85},
    {"name": "Rahim", "marks": 45},
    {"name": "Karim", "marks": 60}
]

for s in students:
    if s["marks"] >= 50:
        print(s["name"], "Pass")
    else:
        print(s["name"], "Fail")
```

এটা dataset-এর খুব basic form-এর মতো।

---

# Part 4: NumPy কী?

NumPy হলো Python-এর library, যেটা number এবং array নিয়ে fast কাজ করে।

তুমি ভাবতে পারো:

**NumPy = mathematical data handle করার tool**

## Install

```bash
pip install numpy
```

## First code

```python
import numpy as np

arr = np.array([10, 20, 30, 40])

print(arr)
print(arr.sum())
print(arr.mean())
print(arr.max())
```

### এখানে কী শিখলে

* `np.array()` দিয়ে array বানানো
* `sum()` = total
* `mean()` = average
* `max()` = সবচেয়ে বড় মান

---

# Part 5: Pandas কী?

Pandas দিয়ে table-type data handle করা হয়।

যেমন:

* CSV file
* row/column
* filter
* sort
* summary

সহজভাবে:

**Pandas = Excel-এর মতো data Python দিয়ে handle করার tool**

## Install

```bash
pip install pandas
```

## First code

```python
import pandas as pd

data = {
    "name": ["Nadim", "Rahim", "Karim"],
    "marks": [85, 45, 60]
}

df = pd.DataFrame(data)

print(df)
```

এখানে `DataFrame` হলো table।

---

# Part 6: Pandas দিয়ে basic কাজ

## Column বের করা

```python
print(df["name"])
print(df["marks"])
```

## Average

```python
print(df["marks"].mean())
```

## Filter

```python
print(df[df["marks"] >= 50])
```

এখানে শুধু pass করা student-দের দেখাবে।

---

# Part 7: আজকের main practical

একটা file বানাও: `day2_practice.py`

এই code লিখো:

```python
import numpy as np
import pandas as pd

numbers = np.array([10, 20, 30, 40, 50])

print("Array:", numbers)
print("Sum:", numbers.sum())
print("Mean:", numbers.mean())

data = {
    "name": ["Nadim", "Rahim", "Karim", "Sohan"],
    "marks": [85, 45, 60, 90]
}

df = pd.DataFrame(data)

print("\nFull Data:")
print(df)

print("\nPassed Students:")
print(df[df["marks"] >= 50])

print("\nAverage Marks:")
print(df["marks"].mean())
```

তারপর run করো:

```bash
python day2_practice.py
```

---

# Part 8: আজ কী বুঝতে হবে

আজকের lesson শেষে তুমি যেন বুঝো:

* list কী
* dictionary কী
* loop কীভাবে কাজ করে
* condition দিয়ে decision কীভাবে নেওয়া হয়
* NumPy array কী
* Pandas DataFrame কী
* data filter কীভাবে করা হয়

---

# Part 9: AI-এর সাথে connection

এখন প্রশ্ন: এগুলো AI-এ কীভাবে লাগবে?

এই skill দিয়ে তুমি পরে:

* Hugging Face dataset load করতে পারবে
* JSONL file বানাতে পারবে
* training data clean করতে পারবে
* model output store করতে পারবে
* robotics sensor data process করতে পারবে

মানে আজকের জিনিসগুলো ছোট মনে হলেও খুব important।

---

# Part 10: আজকের mini task

আজ ৩টা task করবে:

### Task 1

নিজে একটা list বানাও, যেমন:

```python
temps = [30, 32, 35, 28, 31]
```

তারপর loop দিয়ে print করো।

### Task 2

একটা dictionary বানাও:

```python
robot = {
    "name": "MYRA",
    "type": "AI Robot",
    "version": 1
}
```

### Task 3

Pandas দিয়ে 3-column table বানাও:

* name
* age
* skill

---

# Part 11: আজকের homework

## Homework A

নিজের ভাষায় লিখো:

* list কী
* dictionary কী
* NumPy কী
* Pandas কী

## Homework B

একটা DataFrame বানাও যেখানে ৫ জন student থাকবে:

* name
* marks

তারপর:

* full table print করবে
* average বের করবে
* pass marks >= 50 filter করবে

## Homework C

নিজে ৫টা number নিয়ে NumPy array বানিয়ে:

* sum
* mean
* max
  বের করো

---

# Part 12: খুব ছোট revision

এটা মনে রাখো:

* **Python list** = অনেক item
* **dictionary** = key-value data
* **loop** = repeated কাজ
* **if** = decision
* **NumPy** = number/array
* **Pandas** = table/data

---

# আজকের checklist

* [ ] list বুঝেছি
* [ ] dictionary বুঝেছি
* [ ] loop লিখেছি
* [ ] if condition লিখেছি
* [ ] NumPy install করেছি
* [ ] Pandas install করেছি
* [ ] example code run করেছি
