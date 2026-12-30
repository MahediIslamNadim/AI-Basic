# Day 3 — প্রথম Machine Learning মডেল ও Neuron (শূন্য থেকে Python-এ)

Day 1-এ আমরা শিখেছি **Machine Learning**, **Neural Network** এবং **Weights** কীভাবে কাজ করে, আর Day 2-এ Python-এর বেসিক (Variable, List, Loop) দেখেছি। আজ Day 3-এ কোনো ভারী লাইব্রেরি ছাড়াই শুধু **Pure Python** দিয়ে দুটি আসল AI মডেল বানাব।

## আজকের লক্ষ্য
1. **Linear Regression ($y = wx + b$):** পড়াশোনার ঘণ্টা (`x`) থেকে পরীক্ষার নম্বর (`y`) প্রেডিক্ট করা।
2. **MSE Loss ও Gradient Descent:** মডেল নিজের ভুল মেপে কীভাবে ধাপে ধাপে `w` (weight) এবং `b` (bias) ঠিক করে।
3. **Single Neuron (Perceptron):** একটি কৃত্রিম নিউরন কীভাবে `AND` এবং `OR` লজিক গেট শিখে নেয়।

## ১. Linear Regression কীভাবে শেখে?

মনে করো, একজন শিক্ষার্থী যত ঘণ্টা পড়ে (`x`), তার পরীক্ষার নম্বর (`y`) তত বাড়ে:
- ফর্মুলা: $\hat{y} = w \cdot x + b$
- শুরুতে মডেল `w = 0`, `b = 0` ধরে নেয় (অর্থাৎ কিছুই জানে না)।
- প্রতি ধাপে (epoch) মডেল **Mean Squared Error (MSE)** দিয়ে নিজের ভুল মাপে:
  $$\text{MSE} = \frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2$$
- এরপর **Gradient Descent** ব্যবহার করে `w` ও `b` একটু একটু করে আপডেট করে, যাতে ভুল কমতে কমতে শূন্যের কাছাকাছি চলে আসে।

## ২. একটি Neuron (Perceptron) কীভাবে সিদ্ধান্ত নেয়?

একটি নিউরন ইনপুটগুলোকে তাদের নিজ নিজ **weight** দিয়ে গুণ করে যোগ করে এবং সাথে একটি **bias** যোগ করে:
$$z = w_1 x_1 + w_2 x_2 + b$$
যদি $z \ge 0$ হয়, আউটপুট `1`; নাহলে `0`। ভুল উত্তর দিলে নিউরন নিজের weight ও bias সামান্য পরিবর্তন করে—এভাবেই কয়েক ধাপে সে `AND` বা `OR` গেটের পুরো নিয়ম শিখে ফেলে।

## ৩. কোড চালিয়ে দেখো

```bash
# Day 3 এর Linear Regression ও Perceptron ডেমো চালাও
python3 day-3/first_ml_lab.py --demo

# অটোমেটেড ইউনিট টেস্ট চালাও
python3 -m unittest tests/test_day3_ml.py -v
```
