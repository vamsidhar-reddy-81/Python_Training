#  Python Training
 
A collection of Python programs written during my **10-day Python training program**. This repository covers the fundamentals of Python, from variables, data types and operators to conditional statements and looping, with multiple approaches for several problems.
 
---
 
## 📌 About
 
This repository documents my day-by-day learning during the training. Each program is kept as a separate file with comments, and wherever possible, alternative methods are included to compare different ways of solving the same problem.
 
> **Note:** Some programs use `match-case`, which requires **Python 3.10 or above**.
 
---
 
## 📚 Topics Learned
 
### 1. Python Basics
- Introduction to Python
- Variables
- Keywords
- Input and output functions
- Type casting
 
### 2. Data Types
- Numeric: `int`, `float`, `complex`
- Boolean: `bool`
- Text: `str`
- Collections: `list`, `tuple`, `set`
- Mapping: `dict` (dictionaries / maps)
- Sequence: `range`
 
### 3. Operators
- Assignment operators
- Arithmetic operators
- Relational operators
- Logical operators
- Bitwise operators: AND, OR, XOR, left shift, right shift, negation (NOT), bit masking
- Conditional (ternary) operator
 
### 4. Conditional Statements
- `if`
- `if-else`
- `elif`
- Nested `if`
- `match-case` (switch)
 
### 5. Looping / Iteration Statements
- `while` loop ✅ (completed)
- `for` loop with `range()` (basics practiced)
 
### 6. Built-in Functions
- `ord()`, `chr()`
- `bin()`, `oct()`, `hex()`
- `any()`, `all()`
- `eval()`
- `isinstance()`
 
---
 
## 📂 Repository Structure
 
```
Python_Training/
│
├── file1.py                        # Different ways of printing output
│
├── WAP1_math_operations.py         # Arithmetic operations on two integers
├── WAP2_Relational_operators.py    # Relational operators
├── WAP3_Logical_operators.py       # Logical operators
│
├── QAW1_Grade_Finding.py           # Grade based on marks
├── QAW2_Oval_Consonent.py          # Vowel or consonant check
├── QAW3_Largest_of_Numbers.py      # Largest of three numbers
├── QAW4_Leapyear.py                # Leap year check (3 methods)
├── QAW5.PY                         # Odd or even using bitwise AND
├── QAW6_Electricity_Bill.py        # Slab-based electricity bill
├── QAW7_isinstance.py              # Type checking with isinstance()
├── QAW8_.PY                        # Print N natural numbers
├── QAW9_.PY                        # Print numbers in reverse (decrement)
├── QAW10_.PY                       # Print digits of a number in reverse
├── QAW11.py                        # Count digits in a number
├── QAW12.py                        # Reverse a number
├── QAW13.py                        # Print factors of a number
│
├── perfect_number.py               # Perfect number check (homework)
├── abundent_number.py              # Abundant number check (homework)
└── deficiend_number.py             # Deficient number check (homework)
```
 
---
 
## 📘 Program Index
 
### 🔹 Output Formatting
| File | Description |
|---|---|
| `file1.py` | Five ways to print values: separator, concatenation, `%` specifiers, `.format()` (with indexing), and f-strings |
 
### 🔹 Operators (WAP)
| File | Description |
|---|---|
| `WAP1_math_operations.py` | Addition, subtraction, multiplication, division, floor division, modulus, power |
| `WAP2_Relational_operators.py` | `>`, `<`, `>=`, `<=`, `==`, `!=` on two integers |
| `WAP3_Logical_operators.py` | Logical operations on integer inputs *(in progress)* |
 
### 🔹 Conditional Statements (QAW)
| File | Description |
|---|---|
| `QAW1_Grade_Finding.py` | Assigns a grade (O, S, A, Fail) based on marks |
| `QAW2_Oval_Consonent.py` | Checks vowel/consonant using `match-case` and bitwise case conversion |
| `QAW3_Largest_of_Numbers.py` | Largest of three numbers: nested `if` and logical-operator methods |
| `QAW4_Leapyear.py` | Leap year check using three different approaches |
| `QAW5.PY` | Odd/even check using the bitwise `&` operator |
| `QAW6_Electricity_Bill.py` | Calculates the bill using unit-based slab rates |
| `QAW7_isinstance.py` | Demonstrates `isinstance()` with single and multiple types |
 
### 🔹 Looping / Iteration Statements (QAW)
| File | Description |
|---|---|
| `QAW8_.PY` | Prints N natural numbers using `while` and `for` loops |
| `QAW9_.PY` | Prints numbers from N down to 1 |
| `QAW10_.PY` | Prints the digits of a number in reverse order |
| `QAW11.py` | Counts the number of digits (handles negative numbers) |
| `QAW12.py` | Reverses a number (handles negative numbers) |
| `QAW13.py` | Prints factors of a number with two methods |
 
### 🔹 Number Classification (Homework)
| File | Description |
|---|---|
| `perfect_number.py` | Checks if a number is a **Perfect Number** (sum of proper factors equals the number) |
| `abundent_number.py` | Checks if a number is an **Abundant Number** (sum of proper factors is greater than the number) |
| `deficiend_number.py` | Checks if a number is a **Deficient Number** (sum of proper factors is less than the number) |
 
---
 
## 💡 Sample Programs
 
### Electricity Bill Calculation
Slab rates used in `QAW6_Electricity_Bill.py`:
 
| Units Consumed | Rate per Unit |
|---|---|
| First 50 units | ₹2 |
| Next 100 units | ₹3 |
| Next 100 units | ₹5 |
| Above 250 units | ₹10 |
 
### Perfect, Abundant and Deficient Numbers
The sum of all proper factors (factors excluding the number itself) is compared with the number:
 
| Type | Condition | Example |
|---|---|---|
| Perfect | sum of factors `==` number | 6 → 1 + 2 + 3 = 6 |
| Abundant | sum of factors `>` number | 12 → 1 + 2 + 3 + 4 + 6 = 16 |
| Deficient | sum of factors `<` number | 8 → 1 + 2 + 4 = 7 |
 
### Reverse a Number (while loop)
```python
num = int(input())
rev = 0
while num > 0:
    rev = rev * 10 + num % 10
    num //= 10
print(rev)
```
 
---
 
## ▶️ How to Run
 
1. **Clone the repository**
   ```bash
   git clone https://github.com/vamsidhar-reddy-81/Python_Training.git
   cd Python_Training
   ```
 
2. **Run any program**
   ```bash
   python QAW4_Leapyear.py
   ```
 
3. Enter the input values when prompted.
 
---
 
## 🎯 Learning Outcomes
 
- Understanding Python syntax, variables, data types and type casting
- Using different output formatting techniques
- Working with arithmetic, relational, logical and bitwise operators
- Writing clean conditional logic and comparing multiple approaches
- Solving number-based problems (digits, factors, perfect / abundant / deficient numbers) using `while` loops
- Building problem-solving habits through daily practice
 
---
 
## 🚧 Progress
 
This repository is updated regularly as the training continues.
 
- [x] Basics, variables and data types
- [x] Input / output and type casting
- [x] Operators (including bitwise)
- [x] Conditional statements
- [x] `while` loop
- [ ] Upcoming topics *(to be added)*
 
---
 
## 👤 Author
 
**Morreddy gari Vamsidhar Reddy**
 
- 🔗 [LinkedIn](https://www.linkedin.com/in/morreddy-gari-vamsidharreddy-4b0640378)
- 💻 [GitHub](https://github.com/vamsidhar-reddy-81)
- 🌐 [Portfolio](https://vamsidhar-reddy-81.github.io/My-Portfolio/)
 
---
 
⭐ If you find this repository helpful, consider giving it a star!
 
