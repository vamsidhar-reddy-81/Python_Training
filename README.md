# <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" alt="Python logo" width="34" height="34"> Python Training
 
A collection of Python programs written during my **10-day Python training program**. This repository covers the fundamentals of Python, from variables, data types and operators to conditional statements, looping, collections and functions, with multiple approaches for several problems..

---

## 📌 About

This repository documents my day-by-day learning during the training. Each program is kept as a separate file (`.py` programs and `.ipynb` Jupyter notebooks) with comments, and wherever possible, alternative methods are included to compare different ways of solving the same problem.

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
- `for` loop with `range()`
- Nested loops
- `break`, `continue` and `pass` statements
- `for-else` (loop `else` block)
- Pattern printing (stars, numbers, alphabets, butterfly, house, hollow and slanted shapes)
- String prefix patterns and alphanumeric string printing

### 6. Built-in Functions
- `ord()`, `chr()`
- `bin()`, `oct()`, `hex()`
- `any()`, `all()`
- `eval()`
- `isinstance()`
- `sum()`, `len()`, `sorted()`, `reversed()`, `min()`, `max()`
- `zip()`, `enumerate()`, `map()`, `filter()`

### 7. Strings
- `isdecimal()`, `isdigit()`, `isnumeric()`
- `join()`, `replace()`, `count()`, `find()`

### 8. Lists
- Adding values: `append()`, `extend()`, `insert()`
- Removing values: `remove()`, `pop()`, `clear()`
- `index()`, `count()`, `sort()`, `reverse()`
- Copying: view copy, shallow copy and deep copy
- Indexing (positive and negative) and slicing
- Largest, smallest and second largest value of a list
- List comprehension

### 9. Tuples
- Creating tuples, single-element tuples, immutability
- `count()`, `index()`, slicing
- Tuple comprehension (generator inside `tuple()`)

### 10. Sets and Frozen Sets
- `add()`, `update()`, `pop()`, `remove()`, `discard()`
- `union()`, `intersection()`, `difference()`, `symmetric_difference()` and their `_update` versions
- `issubset()`, `issuperset()`, `isdisjoint()`
- Set operators `|`, `&`, `-`, `^`
- `frozenset` (immutable set)

### 11. Dictionaries
- `get()`, `setdefault()`, `keys()`, `values()`, `items()`
- `pop()`, `popitem()`
- `OrderedDict` and `defaultdict`

### 12. Functions
- Defining and calling functions, `return` values
- Positional, keyword and default arguments
- Variable length arguments (`*args`, `**kwargs`), `/` and `*` in parameters
- Lambda functions with `map()` and `filter()`
- Packing and unpacking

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
├── deficiend_number.py             # Deficient number check (homework)
│
└── Day_3/
    ├── QAW_1.py                    # Perfect / Abundant / Deficient number
    ├── QAW_2.PY                    # Prime factors of a number
    ├── QAW_3.py                    # Count of active (1) bits
    ├── QAW_4.py                    # Count of inactive (0) bits
    ├── QAW_5.py                    # Prime number check (5 methods)
    ├── QAW_6.py                    # Armstrong number check
    ├── break,continue,pass.py      # break, continue and pass statements
    └── Patterns/                   # 27 pattern printing programs
        ├── 01_single_star.py
        ├── ...
        └── 27_horizontal_zigzag_numbers.py
```

```
Day_4/    # Strings and Lists
├── 01_string_isdecimal_isdigit_isnumeric.py
├── 02_string_join.py
├── 03_string_replace.py
├── 04_string_count.py
├── 05_string_find.py
├── 06_list_methods_slicing_comprehension.ipynb
└── 07_builtin_functions_sum_len_sorted_min_max.ipynb

Day_5/    # Tuples, Sets and Dictionaries
├── 01_tuples_methods_and_slicing.ipynb
├── 02_sets_methods_and_operators.ipynb
├── 03_frozenset.ipynb
├── 04_dictionaries_methods.ipynb
├── 05_tuple_practice_programs.ipynb
├── 06_set_practice_programs.ipynb
└── 07_string_prefixes_and_sieve_of_eratosthenes.ipynb

Day_6/    # Functions
├── 01_functions_notes_and_concepts.ipynb
├── 02_functions_practice_programs.ipynb
└── 03_multiply_digits_in_each_word.py

Pattern_Practice/    # Pattern printing practice
├── 01_patterns_topic_all_patterns.py
├── 02_star_and_number_patterns.ipynb
├── 03_inverted_number_triangle.py
├── 04_inverted_alphabet_triangle.py
├── 05_string_prefix_pattern.py
├── 06_pyramid_star_pattern.py
├── 07_house_pattern_with_letters.py
├── 08_butterfly_patterns.ipynb
├── 09_star_butterfly_own_creation.ipynb
└── 10_alphanumeric_printing.ipynb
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

### 📅 Day 3

#### 🔹 Number Programs and Loop Control
| File | Description |
|---|---|
| `Day_3/QAW_1.py` | Finds whether a number is Perfect, Abundant or Deficient in a single program |
| `Day_3/QAW_2.PY` | Prints the prime factors of a number using nested `while` loops |
| `Day_3/QAW_3.py` | Counts active (set) bits of a number using bitwise AND and right shift |
| `Day_3/QAW_4.py` | Counts inactive bits using the `not` operator and using `log2()` |
| `Day_3/QAW_5.py` | Checks for a prime number using 5 methods, including `for-else` and the square root method |
| `Day_3/QAW_6.py` | Checks for an Armstrong number using `log10()` to find the number of digits |
| `Day_3/break,continue,pass.py` | Demonstrates `break`, `continue` and `pass` with `while` loop examples |

#### 🔹 Pattern Programs (`Day_3/Patterns/`)
| Category | Programs |
|---|---|
| Basic stars and squares | `01_single_star`, `02_ten_stars_same_line`, `03_square_10x10`, `04_square_user_input` |
| Triangles | `05_lower_left_triangle`, `10_right_aligned_triangle`, `13_upper_left_triangle`, `15_left_triangle_stars_2_4_6`, `16_left_triangle_stars_1_3_5`, `17_right_slanted_triangle` |
| Hollow patterns | `06_hollow_square`, `07_hollow_lower_left_triangle`, `11_hollow_lower_right_triangle`, `12_hollow_upper_right_triangle`, `14_hollow_upper_left_triangle` |
| Parallelograms | `08_parallelogram_right_slant`, `09_parallelogram_left_slant` |
| Pyramids and diamonds | `18_pyramid_christmas_tree`, `19_inverted_pyramid`, `20_diamond`, `21_hourglass` |
| Numbers and alphabets | `22_square_row_numbers`, `23_square_column_numbers`, `24_triangle_row_numbers`, `25_rectangle_numbers_0_to_n`, `26_alphabet_rows_square`, `27_horizontal_zigzag_numbers` |

### 📅 Day 4 - Strings and Lists

| File | Description |
|---|---|
| `Day_4/01_string_isdecimal_isdigit_isnumeric.py` | Difference between `isdecimal()`, `isdigit()` and `isnumeric()` |
| `Day_4/02_string_join.py` | Joins a list into a string with `join()` and fixes the `TypeError` for integer lists |
| `Day_4/03_string_replace.py` | Replaces all or only the first few occurrences using `replace()` |
| `Day_4/04_string_count.py` | Counts occurrences with `count()`, including start and end positions |
| `Day_4/05_string_find.py` | Finds the index of a value with `find()`, including start and end positions |
| `Day_4/06_list_methods_slicing_comprehension.ipynb` | List methods, copy types, indexing, largest / second largest value, list comprehension |
| `Day_4/07_builtin_functions_sum_len_sorted_min_max.ipynb` | `sum()`, `len()`, `sorted()`, `reversed()`, `min()` and `max()` on collections |

### 📅 Day 5 - Tuples, Sets and Dictionaries

| File | Description |
|---|---|
| `Day_5/01_tuples_methods_and_slicing.ipynb` | Tuple creation, immutability, `count()`, `index()`, slicing and built-in functions |
| `Day_5/02_sets_methods_and_operators.ipynb` | All set methods and the `\|`, `&`, `-`, `^` operators |
| `Day_5/03_frozenset.ipynb` | Frozen set creation, methods and immutability |
| `Day_5/04_dictionaries_methods.ipynb` | Dictionary methods, `OrderedDict` and `defaultdict` |
| `Day_5/05_tuple_practice_programs.ipynb` | Index of the 2nd occurrence of a value, tuple comprehension |
| `Day_5/06_set_practice_programs.ipynb` | Practice programs on set methods |
| `Day_5/07_string_prefixes_and_sieve_of_eratosthenes.ipynb` | Prints all prefixes of a string and finds primes using the Sieve of Eratosthenes |

### 📅 Day 6 - Functions

| File | Description |
|---|---|
| `Day_6/01_functions_notes_and_concepts.ipynb` | Function syntax, rotating numbers, prime and circular prime, Adam number, lambda, `map()`, `filter()`, argument types, `zip()`, `enumerate()` |
| `Day_6/02_functions_practice_programs.ipynb` | Practice programs: number of digits, rotation, prime, circular prime, reverse, Adam number, primes in a range |
| `Day_6/03_multiply_digits_in_each_word.py` | Multiplies the digits of each word using `map()` and `filter()` |

### 📅 Pattern Practice

| File | Description |
|---|---|
| `Pattern_Practice/01_patterns_topic_all_patterns.py` | All basic patterns in one file: squares, triangles, hollow shapes, pyramid, diamond, sandclock, number and character patterns, zig-zag |
| `Pattern_Practice/02_star_and_number_patterns.ipynb` | Star and number triangles, inverted and right aligned triangles, pyramid, parallelograms |
| `Pattern_Practice/03_inverted_number_triangle.py` | Inverted triangle where every row prints its row number |
| `Pattern_Practice/04_inverted_alphabet_triangle.py` | Inverted triangle of alphabets (A B C D E, A B C D, ...) |
| `Pattern_Practice/05_string_prefix_pattern.py` | Prints all the prefixes of a string |
| `Pattern_Practice/06_pyramid_star_pattern.py` | Pyramid (Christmas tree) of stars |
| `Pattern_Practice/07_house_pattern_with_letters.py` | House shape made of the letter A (roof, walls and floor) |
| `Pattern_Practice/08_butterfly_patterns.ipynb` | Butterfly patterns with constant numbers and with even / odd numbers |
| `Pattern_Practice/09_star_butterfly_own_creation.ipynb` | Star butterfly pattern created by myself |
| `Pattern_Practice/10_alphanumeric_printing.ipynb` | Extracts letters from `A3B4C7` and expands `A3B5D7` with alternating case |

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

### Pyramid Pattern (`18_pyramid_christmas_tree.py`)
```
        * 
      * * * 
    * * * * * 
  * * * * * * * 
* * * * * * * * * 
```

### Diamond Pattern (`20_diamond.py`)
```
        *
      * * *
    * * * * *
  * * * * * * *
* * * * * * * * *
  * * * * * * *
    * * * * *
      * * *
        *
```

### List Comprehension (Day 4)
```python
# squares of even numbers and cubes of odd numbers from 1 to 10
num = 10
li = [itr**3 if itr & 1 else itr**2 for itr in range(1, num + 1)]
print(li)   # [1, 4, 27, 16, 125, 36, 343, 64, 729, 100]
```

### Prime Number Function (Day 6)
```python
def isPrime(num):
    if num <= 1:
        return False
    if num % 2 == 0:
        return num == 2
    from math import isqrt
    return all(num % itr != 0 for itr in range(3, isqrt(num) + 1, 2))

print(list(filter(isPrime, range(1, 31))))
# [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

### Butterfly Pattern (`Pattern_Practice/08_butterfly_patterns.ipynb`)
```
 2                          1
 2  4                    3  1
 2  4  6              5  3  1
 2  4  6  8        7  5  3  1
 2  4  6  8 10  9  7  5  3  1
 2  4  6  8        7  5  3  1
 2  4  6              5  3  1
 2  4                    3  1
 2                          1
```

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

4. **Open a notebook** (`.ipynb` files in `Day_4`, `Day_5`, `Day_6`) in VS Code or Jupyter Notebook and use **Run All**.

---

## 🎯 Learning Outcomes

- Understanding Python syntax, variables, data types and type casting
- Using different output formatting techniques
- Working with arithmetic, relational, logical and bitwise operators
- Writing clean conditional logic and comparing multiple approaches
- Solving number-based problems (digits, factors, perfect / abundant / deficient numbers) using `while` loops
- Controlling loop flow with `break`, `continue` and `pass`
- Using nested loops to build star, number and alphabet patterns
- Working with bits: counting active and inactive bits of a number
- Printing star, number, alphabet, butterfly and house patterns using nested loops
- Using strings, lists, tuples, sets and dictionaries with their methods
- Writing list comprehensions and lambda functions
- Writing reusable functions with different types of arguments
- Building problem-solving habits through daily practice

---

## 🚧 Progress

This repository is updated regularly as the training continues.

- [x] Basics, variables and data types
- [x] Input / output and type casting
- [x] Operators (including bitwise)
- [x] Conditional statements
- [x] `while` loop
- [x] `for` loop, nested loops and patterns
- [x] `break`, `continue`, `pass`
- [x] Strings and lists (Day 4)
- [x] Tuples, sets, frozen sets and dictionaries (Day 5)
- [x] Functions, lambda, `map()` and `filter()` (Day 6)
- [x] Pattern printing practice
- [ ] Upcoming topics *(to be added)*

---

## 👤 Author

**Morreddy gari Vamsidhar Reddy**

- 🔗 [LinkedIn](https://www.linkedin.com/in/morreddy-gari-vamsidharreddy-4b0640378)
- 💻 [GitHub](https://github.com/vamsidhar-reddy-81)
- 🌐 [Portfolio](https://vamsidhar-reddy-81.github.io/VamsidharReddy-Portfolio/)

---

⭐ If you find this repository helpful, consider giving it a star!
