# Day 1 – Baseline Assessment

This folder contains beginner-level baseline assessment exercises to check starting comfort with Python basics, program tracing, logical reasoning, numbers, and lists.

## Files in This Folder

| File | Description |
| --- | --- |
| `README.md` | Basic Python questions, predict-the-output challenges, and logical reasoning problems with answers and explanations. |
| `predict_the_output_check.py` | Executable Python script containing the predict-the-output snippets so you can verify each answer. |
| `number_and_list_exercises.py` | Executable beginner exercises working with numbers and lists. |

---

## Part 1: Basic Python Questions

Try answering these questions on your own before reading the short answers.

1. **What is Python?**  
   *Answer:* Python is a high-level, beginner-friendly programming language known for its readable syntax.
2. **What is a variable?**  
   *Answer:* A variable is a named container that stores a value in memory, such as `age = 19` or `name = "Asha"`.
3. **What are four common basic data types in Python?**  
   *Answer:* `int` (whole numbers), `float` (decimal numbers), `str` (text), and `bool` (`True` or `False`).
4. **What does the `input()` function return?**  
   *Answer:* It always returns a string (`str`), even if the user types digits like `25`.
5. **What is the difference between `=` and `==`?**  
   *Answer:* `=` assigns a value to a variable. `==` compares two values to check if they are equal.
6. **What is the index of the first item in a Python list?**  
   *Answer:* Index `0`. Python uses zero-based indexing.
7. **What does the `%` (modulus) operator do?**  
   *Answer:* It returns the remainder after dividing one number by another (for example, `7 % 2` gives `1`).
8. **Why is indentation important in Python?**  
   *Answer:* Python uses indentation (spaces) to group lines of code inside blocks like `if`, `for`, and `while`.

---

## Part 2: Predict the Output

Read each snippet carefully and write down what you think it will print. Then run `predict_the_output_check.py` to check your answers.

### Snippet 1
```python
x = 5
y = 3
print(x + y * 2)
```
- **Predicted Output:** `11`
- **Why:** Multiplication happens before addition (`3 * 2 = 6`, then `5 + 6 = 11`).

### Snippet 2
```python
a = "10"
b = "20"
print(a + b)
```
- **Predicted Output:** `1020`
- **Why:** Both values are strings, so `+` joins them together instead of adding them as numbers.

### Snippet 3
```python
count = 4
count = count + 3
print(count)
```
- **Predicted Output:** `7`
- **Why:** The right side (`4 + 3`) is calculated first, and the result is stored back in `count`.

### Snippet 4
```python
numbers = [10, 20, 30, 40]
print(numbers[1])
print(numbers[-1])
```
- **Predicted Output:**
  ```text
  20
  40
  ```
- **Why:** `numbers[1]` is the second item (`20`), and `numbers[-1]` is the last item (`40`).

### Snippet 5
```python
for i in range(1, 5):
    print(i, end=" ")
```
- **Predicted Output:** `1 2 3 4 `
- **Why:** `range(1, 5)` starts at `1` and stops *before* `5`.

---

## Part 3: Basic Logical Reasoning

1. **Number Pattern:** What comes next in `2, 4, 8, 16, __`?  
   *Answer:* `32` (each number is multiplied by `2`).
2. **Comparison Puzzle:** Ravi is taller than Kiran. Kiran is taller than Meena. Who is the shortest?  
   *Answer:* Meena.
3. **Odd-One-Out:** `12, 18, 25, 30, 36` — which number does not follow the rule?  
   *Answer:* `25` (all other numbers are multiples of `6`).
4. **Loop Counting:** If you start at `0` and add `5` four times, what value do you get?  
   *Answer:* `20` (`0 -> 5 -> 10 -> 15 -> 20`).
5. **Even-or-Odd Check:** If a whole number gives remainder `0` when divided by `2`, is it even or odd?  
   *Answer:* Even.

---

## Part 4: Number and List Exercises

The executable exercises are in `number_and_list_exercises.py`. They cover:
1. Sum, difference, and average of three numbers.
2. Checking whether a number is divisible by `5`.
3. Printing the first item, last item, length, and sum of a list.
4. Counting how many numbers in a list are even.
5. Doubling every number in a list and storing the results in a new list.

### How to Run

Run these commands from the repository root (`google-ai-challenge`):

```powershell
python week-01-foundations/day-01-baseline-assessment/predict_the_output_check.py
python week-01-foundations/day-01-baseline-assessment/number_and_list_exercises.py
```

*(If `python` does not work on Windows, try `py` or the full path to your `python.exe`.)*

### Sample Input / Expected Output

`number_and_list_exercises.py` uses sample values directly inside the file (no typing required):

```text
--- Exercise 1: Three Numbers ---
Numbers: 12, 18, 24
Sum: 54
Average: 18.0

--- Exercise 2: Divisible by 5 ---
Is 35 divisible by 5? Yes

--- Exercise 3: Basic List Details ---
Marks list: [78, 85, 92, 67, 88]
First mark: 78
Last mark: 88
Total subjects: 5
Total marks: 410

--- Exercise 4: Count Even Numbers ---
Sample list: [3, 8, 11, 14, 20, 7, 2]
Even number count: 4

--- Exercise 5: Double Every Number ---
Original numbers: [1, 2, 3, 4, 5]
Doubled numbers: [2, 4, 6, 8, 10]
```

---

## Screenshot Evidence

Place your genuine screenshots for Day 1 inside:
`week-01-foundations/evidence/day-01-baseline-assessment/`

Suggested screenshots to add yourself:
- Terminal output of `predict_the_output_check.py`
- Terminal output of `number_and_list_exercises.py`
- *(Leave empty until you run the programs and capture real screenshots.)*
