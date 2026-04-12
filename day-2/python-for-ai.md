# Day 2

# Python for AI — ডেটা ধরার প্রথম বাস্তব অনুশীলন

ধরো তুমি একটা ঘরে ঢুকেছ, যেখানে অনেক machine আছে।
কেউ তোমাকে বলল:

> “এই machine দিয়ে future-এ AI বানানো যাবে।”

তুমি যদি machine-এর basic switch, button, wire না চিনো, তাহলে বড় system বোঝা কঠিন হবে।
Python-এর basic data handling ঠিক সেই switch আর wire-এর মতো।

AI শেখার আগে তোমাকে শিখতে হবে:

* data কোথায় রাখা হয়
* কিভাবে দেখা হয়
* কিভাবে আলাদা করা হয়
* কিভাবে condition দিয়ে decision নেওয়া হয়
* table data কীভাবে handle করা হয়

আজকের lesson-এ আমরা সেই foundation বানাব।

---

# অধ্যায় ১: Python code আসলে কী?

Python code হলো computer-কে instruction দেওয়া।

যেমন real life-এ তুমি কাউকে বলো:

* দরজা খোলো
* বইটা এনে দাও
* light জ্বালাও

Python-এও আমরা computer-কে বলি:

* এই data save করো
* এটা print করো
* এই list-এর সব item দেখাও
* যদি marks 50-এর বেশি হয়, তাহলে pass দেখাও

Computer নিজে কিছু বোঝে না।
সে line by line instruction follow করে।

এই কারণে programming-এ প্রতিটি line-এর meaning বোঝা খুব জরুরি।

---

# অধ্যায় ২: Variable — data রাখার নামওয়ালা বাক্স

প্রথমে এই code দেখো:

```python
name = "Nadim"
age = 17
```

এখন আমরা প্রতিটি line আলাদা করে বুঝি।

## Line 1

```python
name = "Nadim"
```

এখানে ৩টা অংশ আছে:

### `name`

এটা হলো variable-এর নাম।
মানে আমরা computer-কে বলছি:
“আমি একটা box বানালাম, এই box-এর নাম `name`।”

### `=`

এটা equal sign-এর মতো দেখালেও programming-এ এটা assignment operator।
মানে “ডান পাশের value-টা বাম পাশের variable-এর মধ্যে রাখো।”

### `"Nadim"`

এটা হলো string, অর্থাৎ text data।
Double quote-এর মধ্যে যা থাকে, Python সেটাকে text হিসেবে ধরে।

এখন পুরো line-এর মানে হলো:

> `name` নামের variable-এর মধ্যে `"Nadim"` text-টা রাখো।

---

## Line 2

```python
age = 17
```

এখানে:

* `age` হলো variable name
* `=` মানে assign করো
* `17` হলো integer number

মানে:

> `age` নামের variable-এর মধ্যে `17` save করো।

---

## এখন print করলে কী হয়?

```python
name = "Nadim"
age = 17

print(name)
print(age)
```

এবার line by line বুঝি।

### `print(name)`

`print()` হলো Python-এর built-in function।
এর কাজ হলো screen-এ কিছু দেখানো।

এখানে `print(name)` মানে:

> `name` variable-এর মধ্যে যা আছে, সেটা screen-এ দেখাও।

যেহেতু `name` এর মধ্যে `"Nadim"` আছে, তাই output হবে:

```python
Nadim
```

### `print(age)`

এখানে `age` variable-এর value print হবে, তাই output হবে:

```python
17
```

---

## পুরো output

```python
Nadim
17
```

---

# অধ্যায় ৩: String আর Number-এর পার্থক্য

এখন এই দুইটা line দেখো:

```python
x = "17"
y = 17
```

এগুলো দেখতে কাছাকাছি, কিন্তু আসলে আলাদা।

## `x = "17"`

এখানে `"17"` quote-এর মধ্যে আছে।
তাই এটা number না, text।

## `y = 17`

এখানে 17 quote-এর মধ্যে নেই।
তাই এটা আসল number।

এই difference important, কারণ পরে math operation করতে গেলে সমস্যা হতে পারে যদি number-কে ভুল করে text বানাও।

---

# অধ্যায় ৪: List — অনেক data একসাথে রাখা

এখন ধরো, তোমার কাছে একজন student-এর marks না, অনেক student-এর marks আছে।

তখন তুমি আলাদা variable বানাতে পারো:

```python
mark1 = 45
mark2 = 67
mark3 = 80
mark4 = 32
```

কিন্তু এটা খুব messy হয়ে যায়।
এই কারণে Python-এ **list** ব্যবহার করা হয়।

এখন code দেখো:

```python
marks = [45, 67, 80, 32, 90]
```

এখন এটাকে ভাঙি।

## `marks`

এটা variable name।

## `=`

ডান পাশের value-টা `marks` variable-এ রাখছে।

## `[45, 67, 80, 32, 90]`

এটা হলো list।

List-এর sign হলো square bracket `[ ]`।

এই bracket-এর মধ্যে comma দিয়ে আলাদা করা অনেকগুলো item থাকে।

তাহলে পুরো line-এর মানে:

> `marks` নামের variable-এ ৫টা number-এর একটা list রাখো।

---

## List print করা

```python
marks = [45, 67, 80, 32, 90]
print(marks)
```

এখানে `print(marks)` পুরো list দেখাবে।

Output:

```python
[45, 67, 80, 32, 90]
```

---

## List-এর ভেতর থেকে একটা item বের করা

```python
marks = [45, 67, 80, 32, 90]

print(marks[0])
print(marks[1])
print(marks[2])
```

এখানে নতুন জিনিস হলো `marks[0]`

এটাকে indexing বলে।

Python-এ list-এর numbering শুরু হয় **0** থেকে।

মানে:

* `marks[0]` = প্রথম item
* `marks[1]` = দ্বিতীয় item
* `marks[2]` = তৃতীয় item

তাই output হবে:

```python
45
67
80
```

---

## কেন 0 থেকে শুরু?

এটা programming-এর একটা standard practice।
শুরুতে odd লাগে, কিন্তু পরে normal হয়ে যায়।

এখন শুধু এটুকু মনে রাখো:

**Python-এ first item = index 0**

---

# অধ্যায় ৫: Dictionary — label দিয়ে data রাখা

এখন ধরো তুমি এমন data রাখতে চাও যেখানে শুধু number না, বরং name, age, skill — আলাদা আলাদা information আছে।

তখন list-এর চেয়ে dictionary ভালো।

Code দেখো:

```python
student = {
    "name": "Nadim",
    "age": 17,
    "skill": "AI"
}
```

এখন এটাকে ধীরে বুঝি।

## `student`

এটা variable name।

## `{ }`

Curly braces মানে dictionary।

## `"name": "Nadim"`

এখানে `"name"` হলো key
আর `"Nadim"` হলো value

মানে:

> `name` নামে information-এর value হলো `Nadim`

## `"age": 17`

এখানে key = `"age"`
value = `17`

## `"skill": "AI"`

এখানে key = `"skill"`
value = `"AI"`

---

## Dictionary থেকে value বের করা

```python
student = {
    "name": "Nadim",
    "age": 17,
    "skill": "AI"
}

print(student["name"])
print(student["age"])
print(student["skill"])
```

এখানে:

* `student["name"]` মানে dictionary-এর `name` key-এর value বের করো
* `student["age"]` মানে `age` key-এর value বের করো

Output হবে:

```python
Nadim
17
AI
```

---

## List আর Dictionary-এর পার্থক্য

List-এ position দিয়ে data পাওয়া যায়।
Dictionary-তে name/key দিয়ে data পাওয়া যায়।

যেমন:

* list: `marks[0]`
* dictionary: `student["name"]`

এই difference খুব important।

---

# অধ্যায় ৬: For loop — এক কাজ বারবার করা

এখন ধরো তোমার কাছে marks-এর list আছে:

```python
marks = [45, 67, 80, 32, 90]
```

তুমি যদি প্রতিটি mark print করতে চাও, manually লিখতে পারো:

```python
print(45)
print(67)
print(80)
print(32)
print(90)
```

কিন্তু এটা বুদ্ধিমান উপায় না।

তাই loop।

Code দেখো:

```python
marks = [45, 67, 80, 32, 90]

for m in marks:
    print(m)
```

এখন line by line বুঝি।

---

## Line 1

```python
marks = [45, 67, 80, 32, 90]
```

এখানে list save করা হয়েছে।

---

## Line 2

```python
for m in marks:
```

এই line-টাই loop-এর heart।

এখানে ৪টা অংশ আছে:

### `for`

এটা Python keyword।
মানে loop শুরু হচ্ছে।

### `m`

এটা temporary variable।
List-এর প্রতিটি item এক এক করে এখানে আসবে।

### `in`

মানে “এর ভিতরে”

### `marks`

যে list-এর উপর loop চলবে

পুরো line-এর মানে:

> `marks` list-এর প্রতিটি item এক এক করে `m`-এ নাও।

---

## Line 3

```python
    print(m)
```

খেয়াল করো, এখানে line-এর আগে space আছে।
এটাকে indentation বলে।

Python-এ indentation খুব important।
এটা বলে দেয় কোন code loop-এর ভেতরে আছে।

এখানে `print(m)` loop-এর ভেতরে আছে।
তাই list-এর প্রতিটি item-এর জন্য এটা চলবে।

---

## কিভাবে চলে?

প্রথম round:

* `m = 45`
* print(m) → 45

দ্বিতীয় round:

* `m = 67`
* print(m) → 67

তৃতীয় round:

* `m = 80`

এভাবে সব item print হবে।

Output:

```python
45
67
80
32
90
```

---

# অধ্যায় ৭: If condition — decision নেওয়ার শুরু

এখন computer-কে decision নিতে শেখাই।

Code:

```python
marks = 65

if marks >= 50:
    print("Pass")
else:
    print("Fail")
```

এখন ধীরে বুঝি।

---

## `marks = 65`

এখানে variable `marks`-এ 65 রাখা হয়েছে।

---

## `if marks >= 50:`

এই line-এর মানে:

> যদি `marks` 50-এর সমান বা বড় হয়, তাহলে নিচের indented code চালাও।

এখানে `>=` মানে greater than or equal to
অর্থাৎ “বড় বা সমান”

---

## `print("Pass")`

যদি condition true হয়, তাহলে এটা চলবে।

---

## `else:`

যদি `if` condition true না হয়, তাহলে `else` এর block চলবে।

---

## `print("Fail")`

মানে condition false হলে `Fail` print হবে।

---

## Example 1: marks = 65

যেহেতু 65, 50-এর চেয়ে বড়
তাই output:

```python
Pass
```

## Example 2: marks = 30

তাহলে output হবে:

```python
Fail
```

---

# অধ্যায় ৮: Loop আর If একসাথে ব্যবহার

এখন আসল interesting জায়গা।

ধরো তোমার কাছে অনেক marks আছে, আর তুমি প্রতিটির জন্য pass/fail দেখতে চাও।

Code:

```python
marks = [40, 65, 80, 30, 90]

for m in marks:
    if m >= 50:
        print(m, "Pass")
    else:
        print(m, "Fail")
```

এটা নতুন learner-এর কাছে একটু বড় লাগতে পারে।
তাই আমি এটাকে layer by layer explain করছি।

---

## Line 1

```python
marks = [40, 65, 80, 30, 90]
```

একটা list বানানো হয়েছে।

---

## Line 2

```python
for m in marks:
```

`marks` list-এর প্রতিটি item এক এক করে `m`-এ যাচ্ছে।

---

## Line 3

```python
    if m >= 50:
```

এখানে প্রতিটি `m` value নিয়ে check করা হচ্ছে:

> এটা 50 বা তার বেশি কি না

---

## Line 4

```python
        print(m, "Pass")
```

যদি value 50 বা তার বেশি হয়, তাহলে সেই mark-এর পাশে `Pass` print হবে।

---

## Line 5

```python
    else:
```

যদি 50-এর কম হয়, তাহলে else অংশে যাবে।

---

## Line 6

```python
        print(m, "Fail")
```

তখন `Fail` print হবে।

---

## এবার execution কল্পনা করো

### প্রথম item = 40

* `m = 40`
* `40 >= 50` false
* তাই output: `40 Fail`

### দ্বিতীয় item = 65

* `m = 65`
* `65 >= 50` true
* output: `65 Pass`

এভাবে চলতে থাকবে।

Final output:

```python
40 Fail
65 Pass
80 Pass
30 Fail
90 Pass
```

---

# অধ্যায় ৯: NumPy — numerical data-এর জন্য শক্তিশালী tool

এখন আমরা basic Python থেকে library-র দিকে যাই।

NumPy হলো এমন একটা library যা number, array, mathematical operation দ্রুত করতে সাহায্য করে।

প্রথমে install করতে হবে:

```bash
pip install numpy
```

এটা terminal-এ লিখতে হবে, Python file-এর ভিতরে না।

এখন code:

```python
import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print(numbers)
print(numbers.sum())
print(numbers.mean())
print(numbers.max())
```

এখন একদম ধীরে explain করি।

---

## Line 1

```python
import numpy as np
```

এখানে `import` মানে Python-এ external library নিয়ে আসা।

### `numpy`

এটা library-এর নাম

### `as np`

এটা alias
মানে আমরা short name হিসেবে `np` ব্যবহার করব

কারণ বারবার `numpy` লিখলে বড় হয়।

এখন থেকে:

* `numpy.array()` না লিখে `np.array()` লিখতে পারব

---

## Line 2

```python
numbers = np.array([10, 20, 30, 40, 50])
```

এখানে `np.array()` দিয়ে NumPy array বানানো হয়েছে।

ভেতরের `[10, 20, 30, 40, 50]` হলো data।

মানে:

> 10, 20, 30, 40, 50 নিয়ে একটা NumPy array বানিয়ে `numbers` variable-এ রাখো।

---

## Line 3

```python
print(numbers)
```

এটা পুরো array দেখাবে।

Output:

```python
[10 20 30 40 50]
```

---

## Line 4

```python
print(numbers.sum())
```

এখানে `numbers.sum()` মানে array-এর সব value যোগ করো।

10 + 20 + 30 + 40 + 50 = 150

Output:

```python
150
```

---

## Line 5

```python
print(numbers.mean())
```

`mean()` মানে average

মোট 150
item 5টা
average = 150 / 5 = 30

Output:

```python
30.0
```

---

## Line 6

```python
print(numbers.max())
```

এটা সবচেয়ে বড় value বের করবে।

Output:

```python
50
```

---

## NumPy কেন useful?

কারণ future-এ AI-তে অনেক numerical data থাকবে:

* embeddings
* tensors
* image pixel values
* matrix calculations

NumPy সেই world-এর foundation।

---

# অধ্যায় ১০: Pandas — table data বোঝার tool

এখন আসি Pandas-এ।

Pandas মূলত table data handle করার জন্য।

যদি data Excel sheet-এর মতো হয়, CSV-এর মতো হয়, row-column shape-এর হয়, তাহলে Pandas খুব কাজে লাগে।

Install:

```bash
pip install pandas
```

এখন code:

```python
import pandas as pd

data = {
    "name": ["Nadim", "Rahim", "Karim"],
    "marks": [85, 45, 60]
}

df = pd.DataFrame(data)

print(df)
```

এখন line by line বুঝি।

---

## Line 1

```python
import pandas as pd
```

এখানে `pandas` library import করা হলো।
`pd` short name।

---

## Line 2 to 5

```python
data = {
    "name": ["Nadim", "Rahim", "Karim"],
    "marks": [85, 45, 60]
}
```

এখানে একটা dictionary বানানো হয়েছে।

* `"name"` column-এর data = `["Nadim", "Rahim", "Karim"]`
* `"marks"` column-এর data = `[85, 45, 60]`

এটা basically table data-এর raw form।

---

## Line 6

```python
df = pd.DataFrame(data)
```

এখানে `pd.DataFrame()` দিয়ে dictionary-টাকে table-এ convert করা হয়েছে।

`df` মানে DataFrame variable।

---

## Line 7

```python
print(df)
```

এটা table print করবে।

Output হবে এমন:

```python
    name  marks
0  Nadim     85
1  Rahim     45
2  Karim     60
```

এখানে:

* left side-এর 0,1,2 হলো row index
* `name` আর `marks` হলো column

---

# অধ্যায় ১১: Pandas column access করা

এখন শুধু পুরো table না, specific column দেখতে চাই।

Code:

```python
print(df["name"])
print(df["marks"])
```

## `df["name"]`

এটা `name` column দেখাবে

## `df["marks"]`

এটা `marks` column দেখাবে

মানে, DataFrame-এর ভেতর column key-এর মতো access করা যায়।

---

# অধ্যায় ১২: Average বের করা

Code:

```python
print(df["marks"].mean())
```

এখানে কী হচ্ছে?

### `df["marks"]`

প্রথমে marks column নেওয়া হচ্ছে

### `.mean()`

তারপর average বের করা হচ্ছে

যদি marks হয় 85, 45, 60
তাহলে average = (85+45+60)/3 = 63.33...

---

# অধ্যায় ১৩: Filter করা

এখন Pandas-এর একটা powerful feature দেখি।

Code:

```python
print(df[df["marks"] >= 50])
```

এটা নতুনদের জন্য tricky লাগতে পারে।
তাই আমি ধাপে ধাপে explain করছি।

---

## Step 1: `df["marks"]`

marks column নেওয়া হলো

যার values:

* 85
* 45
* 60

---

## Step 2: `df["marks"] >= 50`

এখানে প্রতিটি row check হচ্ছে:

* 85 >= 50 → True
* 45 >= 50 → False
* 60 >= 50 → True

মানে result হবে kind of:

```python
True
False
True
```

---

## Step 3: `df[ ... ]`

এখানে DataFrame-কে বলা হচ্ছে:

> যেসব row-এর condition True, শুধু সেগুলো দেখাও

তাই output হবে:

```python
    name  marks
0  Nadim     85
2  Karim     60
```

Rahim বাদ যাবে, কারণ তার marks 45।

---

# অধ্যায় ১৪: আজকের full practice code

এখন একটা full program দেখি।
এটা Day 2-এর সবচেয়ে important code।

File name: `day2_practice.py`

```python
import numpy as np
import pandas as pd

numbers = np.array([10, 20, 30, 40, 50])

print("Array:", numbers)
print("Sum:", numbers.sum())
print("Mean:", numbers.mean())
print("Max:", numbers.max())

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

এখন এই পুরো program-টা line by line explain করি।

---

## `import numpy as np`

NumPy library import করা হয়েছে।

## `import pandas as pd`

Pandas library import করা হয়েছে।

---

## `numbers = np.array([10, 20, 30, 40, 50])`

একটা NumPy array বানানো হয়েছে।

---

## `print("Array:", numbers)`

এখানে `"Array:"` text আর `numbers` array একসাথে print হচ্ছে।

Output হবে:

```python
Array: [10 20 30 40 50]
```

---

## `print("Sum:", numbers.sum())`

সব সংখ্যা যোগ হবে।

Output:

```python
Sum: 150
```

---

## `print("Mean:", numbers.mean())`

Average বের হবে।

Output:

```python
Mean: 30.0
```

---

## `print("Max:", numbers.max())`

সবচেয়ে বড় value বের হবে।

Output:

```python
Max: 50
```

---

## এখন dictionary অংশ

```python
data = {
    "name": ["Nadim", "Rahim", "Karim", "Sohan"],
    "marks": [85, 45, 60, 90]
}
```

এখানে table data তৈরি হয়েছে।

চারজন student:

* Nadim → 85
* Rahim → 45
* Karim → 60
* Sohan → 90

---

## `df = pd.DataFrame(data)`

dictionary-টাকে DataFrame-এ convert করা হয়েছে।

---

## `print("\nFull Data:")`

এখানে `\n` মানে new line
মানে output একটু নিচ থেকে শুরু হবে, যাতে দেখতে সুন্দর লাগে।

---

## `print(df)`

পুরো table print হবে।

---

## `print("\nPassed Students:")`

আবার title print হচ্ছে।

---

## `print(df[df["marks"] >= 50])`

শুধু pass students দেখাবে।

Output হবে:

* Nadim
* Karim
* Sohan

Rahim বাদ যাবে।

---

## `print("\nAverage Marks:")`

শিরোনাম print করবে

---

## `print(df["marks"].mean())`

সব marks-এর average বের করবে।

85 + 45 + 60 + 90 = 280
280 / 4 = 70

Output:

```python
70.0
```

---

# অধ্যায় ১৫: এই code run করতে কী করতে হবে

## Step 1

Notepad / VS Code খুলে file বানাও

নাম দাও:

```python
day2_practice.py
```

## Step 2

Code paste করো

## Step 3

Terminal / CMD open করো

## Step 4

যে folder-এ file আছে, সেখানে যাও

## Step 5

Run করো:

```bash
python day2_practice.py
```

---

# অধ্যায় ১৬: সাধারণ ভুলগুলো

তুমি নতুন বলে কিছু common mistake হতে পারে।
আমি আগে থেকেই বলে দিচ্ছি।

## ভুল ১: `import numpy as np` না লিখে নিচে `np.array()` use করা

তাহলে error হবে, কারণ Python জানে না `np` কী।

## ভুল ২: indentation ভুল

যেমন:

```python
for m in marks:
print(m)
```

এটা ভুল।
সঠিক:

```python
for m in marks:
    print(m)
```

`print(m)` line-এর আগে space থাকতে হবে।

## ভুল ৩: quote ভুলে যাওয়া

যেমন:

```python
name = Nadim
```

এটা ভুল, কারণ Python ভাববে `Nadim` কোনো variable।

সঠিক:

```python
name = "Nadim"
```

## ভুল ৪: pandas install না করে import করা

তাহলে `ModuleNotFoundError` আসতে পারে।

তাই আগে install:

```bash
pip install pandas
```

---

# অধ্যায় ১৭: আজকের practice tasks

এখন তুমি নিজে করো।

## Task 1 — List

একটা list বানাও:

```python
temps = [30, 32, 29, 35, 31]
```

এরপর loop দিয়ে সব print করো।

---

## Task 2 — Dictionary

একটা dictionary বানাও:

```python
robot = {
    "name": "MYRA",
    "type": "AI Robot",
    "version": 1
}
```

তারপর print করো:

```python
print(robot["name"])
print(robot["type"])
print(robot["version"])
```

---

## Task 3 — If condition

একটা mark variable বানাও:

```python
marks = 75
```

তারপর check করো pass না fail।

---

## Task 4 — NumPy

৫টা number নিয়ে array বানিয়ে sum, mean, max বের করো।

---

## Task 5 — Pandas

৫ জন student-এর table বানাও।
তারপর:

* full data দেখাও
* average বের করো
* pass student filter করো

---

# অধ্যায় ১৮: আজকের lesson-এর মূল শিক্ষা

আজকে আসলে তুমি ৬টা বড় skill-এর দরজায় ঢুকেছ:

Variable দিয়ে data রাখা
List দিয়ে অনেক data রাখা
Dictionary দিয়ে labelled data রাখা
Loop দিয়ে repeated কাজ করা
If দিয়ে decision নেওয়া
NumPy/Pandas দিয়ে structured data handle করা

এই skill ছাড়া AI শেখা যায়, কিন্তু কষ্ট হয়ে যায়।
এই skill থাকলে AI শেখা অনেক smooth হয়।

---

# অধ্যায় ১৯: একদম সহজ revision

এই অংশটা কয়েকবার পড়ো।

Variable হলো data রাখার box।
List হলো একসাথে অনেক item রাখার container।
Dictionary হলো key-value data structure।
Loop repeated কাজ করে।
If condition decision নেয়।
NumPy number নিয়ে কাজ করে।
Pandas table data নিয়ে কাজ করে।

---

# অধ্যায় ২০: আজ তোমার কী করা উচিত

এখন তুমি এই Day 2 lesson থেকে শুধু একটা কাজ করো:

**এই full practice code নিজে type করে run করো।**

copy-paste না করলেও ভালো, কারণ নিজে type করলে syntax চোখে ঢোকে।
