# Matrix Interview Preparation

- **Created:** 12/17/2026, 12:58:36 PM
- **Updated:** 12/21/2026, 6:50:37 PM
- **Exported:** 12/21/2026, 6:55:16 PM
- **Models:** gpt-6-2-thinking, gpt-6.3-astra-wm
- **Original:** [open the chat in ChatGPT](https://chatgpt.com/c/6b238f23-94fc-83ec-9717-b7ae638c35a2)

---

## #1 · User · 12/17/2026, 12:59:09 PM

[Pasted text(20261217-072836).txt](files/Pasted%20text%2820261217-072836%29.txt)

[merged-document(1).pdf](files/merged-document%281%29.pdf)

[Chirag_Vasava_Matrix_AIML(2).pdf](files/Chirag_Vasava_Matrix_AIML%282%29.pdf)

[chiragvasava-advance-face-recognition-system-8a5edab282632443(1).txt](files/chiragvasava-advance-face-recognition-system-8a5edab282632443%281%29.txt)

[chiragvasava-testforge-ai-8a5edab282632443(1).txt](files/chiragvasava-testforge-ai-8a5edab282632443%281%29.txt)

---

## #2 · ChatGPT · 12/17/2026, 12:59:55 PM · gpt-6-2-thinking

### Phase 1 — Python Programming Fundamentals and Problem-Solving

**Assessment priority: Very High**

The official Matrix Comsec AI/ML assessment guidelines specifically include Python fundamentals, functions, practical programming and basic end-to-end ML coding. Programming also carries slightly higher weightage than technical MCQs and aptitude. 

The preparation below also includes array reversal in groups, Kth-smallest elements and longest common prefix, which are reported in previous Matrix Comsec recruitment preparation materials. These are supplementary practice problems, not guaranteed assessment questions. 

I have inspected your attached assessment guidelines, ML practicals, resume and project source-code exports. The two specific 2021 Glassdoor interview pages were inaccessible, so their questions will be treated as historical questions supplied by you rather than independently verified questions.

### 1\. Python Fundamentals

##### Q1. What is Python? What are its important features?

Python is a high-level, general-purpose programming language that emphasizes simplicity and readability.

**Features\:**

- Easy-to-understand syntax.
- Dynamically typed.
- Interpreted execution.
- Object-oriented and functional programming support.
- Automatic memory management.
- Platform independent.
- Extensive standard library and third-party libraries.

**Why is Python popular in AI/ML?**

| Library | Purpose |
|--------|--------|
| NumPy | Numerical and matrix operations |
| Pandas | Data manipulation and preprocessing |
| Scikit-learn | Machine learning algorithms |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| OpenCV | Computer vision and image processing |
| TensorFlow | Deep learning |
| PyTorch | Deep learning |

##### Q2. What is dynamic typing in Python?

The type of a variable is determined at runtime based on the object assigned to it.

```python
x = 10
print(type(x))

x = "Python"
print(type(x))
```

Output\:

```text
<class 'int'>
<class 'str'>
```

Python variables are names that refer to objects. We do not need to explicitly declare their data types.

Python is dynamically typed but strongly typed.

```python
print(10 + "20")
```

This produces a `TypeError` because Python does not automatically combine an integer and a string using addition.

##### Q3. What are the different data types in Python?

| Data type | Example | Mutable? |
|--------|--------|--------|
| int | `10` | No |
| float | `10.5` | No |
| complex | `2 + 3j` | No |
| bool | `True` | No |
| str | `"Python"` | No |
| list | `[1, 2, 3]` | Yes |
| tuple | `(1, 2, 3)` | No |
| set | `set([1, 2])` | Yes |
| frozenset | `frozenset([1, 2])` | No |
| dict | `dict(a=1)` | Yes |
| NoneType | `None` | No |

##### Q4. What is the difference between mutable and immutable objects?

- **Mutable\:** Contents can be modified after creation.
- **Immutable\:** Contents cannot be modified after creation.

```python
a = [10, 20, 30]
a[0] = 100
print(a)
```

Output\:

```text
[100, 20, 30]
```

However\:

```python
s = "Python"
s[0] = "J"
```

Produces `TypeError` because strings are immutable.

Correct approach\:

```python
s = "Python"
s = "J" + s[1:]
print(s)
```

Output: `Jython`

A new string is created rather than modifying the original string.

##### Q5. What are the different operators in Python?

| Operator type | Operators |
|--------|--------|
| Arithmetic | `+ - * / // % **` |
| Comparison | `==!= > < >= <=` |
| Logical | `and`, `or`, `not` |
| Assignment | `= += -= *= /=` |
| Membership | `in`, `not in` |
| Identity | `is`, `is not` |
| Bitwise | `&`, `\\|`, `^`, `~`, `<<`, `>>` |

Important arithmetic operators\:

```python
print(10 / 3)   # 3.3333333333333335
print(10 // 3)  # 3
print(10 % 3)   # 1
print(2 ** 3)   # 8
print(-10 // 3) # -4
```

- `/` performs division.
- `//` performs floor division, rounding towards negative infinity.
- `%` returns the remainder according to Python's modulo rules.
- `**` performs exponentiation.

##### Q6. What is type conversion in Python?

Converting a value from one data type into another.

```python
print(int("25"))       # 25
print(float("25.5"))   # 25.5
print(str(100))        # "100"
print(int(5.9))        # 5
print(list("ABC"))     # ['A', 'B', 'C']
print(tuple([1, 2]))   # (1, 2)
print(set([1, 1, 2]))  # {1, 2}
```

Important tricky cases\:

```python
print(bool(0))        # False
print(bool(""))       # False
print(bool([]))       # False
print(bool("False"))  # True
print(bool("0"))      # True
```

Nonempty strings are truthy regardless of their contents.

##### Q7. What is the difference between `==` and `is`?

- `==` compares values.
- `is` compares object identity.

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)
print(a is b)
print(a is c)
```

Output\:

```text
True
False
True
```

Use `is None` when checking whether an object is `None`\.

##### Q8. What is the difference between shallow copy and deep copy?

- **Assignment\:** Creates another reference to the same object.
- **Shallow copy\:** Creates a new outer object but shares nested objects.
- **Deep copy\:** Recursively copies nested mutable objects.

```python
import copy

a = [[1, 2], [3, 4]]

b = copy.copy(a)
c = copy.deepcopy(a)

a[0] = 99

print(b)
print(c)
```

Output\:

```text
[[99, 2], [3, 4]]
[[1, 2], [3, 4]]
```

##### Q9. How does Python manage memory?

- Python automatically allocates and manages memory for objects.
- Variables hold references to objects.
- CPython primarily uses reference counting.
- A garbage collector additionally handles unreachable reference cycles.
- `del` removes a reference; it does not necessarily immediately destroy an object.

---

### 2\. Python Collections and Strings

##### Q10. What is the difference between List, Tuple, Set and Dictionary?

| Property | List | Tuple | Set | Dictionary |
|--------|--------|--------|--------|--------|
| Ordered | Yes | Yes | No guaranteed order | Yes, insertion order |
| Mutable | Yes | No | Yes | Yes |
| Duplicates | Yes | Yes | No | Keys: No |
| Indexed | Yes | Yes | No | Access by key |
| Main use | Collection of values | Fixed records | Unique values | Key-value mapping |

**When should you use each?**

- List: Storing marks or image filenames.
- Tuple: Storing fixed coordinates.
- Set: Finding unique class labels.
- Dictionary: Mapping user IDs to names or counting occurrences.

##### Q11. What are indexing, negative indexing and slicing?

Indexing accesses an individual element.

Slicing extracts a range of elements using\:

```python
sequence[start:stop:step]
```

The stop index is excluded.

```python
s = "PYTHON"

print(s[0])      # P
print(s[-1])     # N
print(s[1:4])    # YTH
print(s[:3])     # PYT
print(s[3:])     # HON
print(s[::2])    # PTO
print(s[::-1])   # NOHTYP
print(s[-3:])    # HON
```

Slicing is especially useful for arrays, strings and image regions in computer vision.

##### Q12. What are important string methods?

```python
s = "  Hello Python  "
```

| Method | Example result |
|--------|--------|
| `s.strip()` | `"Hello Python"` |
| `s.lower()` | `" hello python "` |
| `s.upper()` | `" HELLO PYTHON "` |
| `s.replace("Python", "AI")` | `" Hello AI "` |
| `s.split()` | `["Hello", "Python"]` |
| `s.find("Python")` | `8` |
| `s.count("o")` | `2` |
| `"123".isdigit()` | `True` |
| `"ABC".isalpha()` | `True` |
| `"AI".startswith("A")` | `True` |

**What is `join()`?**

It combines multiple strings using a separator.

```python
words = ["Artificial", "Intelligence"]

print(" ".join(words))
print("-".join(words))
```

Output\:

```text
Artificial Intelligence
Artificial-Intelligence
```

##### Q13. What are important list methods?

```python
a = [10, 20, 30]
```

| Operation | Result |
|--------|--------|
| `a.append(40)` | `[10, 20, 30, 40]` |
| `a.extend([40, 50])` | `[10, 20, 30, 40, 50]` |
| `a.insert(1, 15)` | `[10, 15, 20, 30]` |
| `a.remove(20)` | `[10, 30]` |
| `a.pop()` | Removes and returns `30` |
| `a.pop(0)` | Removes and returns `10` |
| `a.index(20)` | `1` |
| `a.count(10)` | `1` |
| `a.reverse()` | `[30, 20, 10]` |
| `a.clear()` | `[]` |

Each example independently uses the original list.

**Difference between `append()` and `extend()`\:**

```python
a = [1, 2]
a.append([3, 4])
print(a)

b = [1, 2]
b.extend([3, 4])
print(b)
```

Output\:

```text
[1, 2, [3, 4]]
[1, 2, 3, 4]
```

##### Q14. What is the difference between `sort()` and `sorted()`?

| `sort()` | `sorted()` |
|--------|--------|
| List method | Built-in function |
| Modifies original list | Returns a new sorted list |
| Returns `None` | Returns sorted list |
| Works only on lists | Works on iterables |

```python
a = [3, 1, 2]

b = sorted(a)
print(a)  # [3, 1, 2]
print(b)  # [1, 2, 3]

a.sort(reverse=True)
print(a)  # [3, 2, 1]
```

##### Q15. How do you sort using a custom condition?

Use the `key` parameter.

```python
students = [("Amit", 70), ("Raj", 90), ("Jay", 80)]

result = sorted(
    students,
    key=lambda x: x[1],
    reverse=True
)

print(result)
```

Output\:

```text
[('Raj', 90), ('Jay', 80), ('Amit', 70)]
```

Here, `x[1]` represents marks.

##### Q16. How do tuples work in Python?

Tuples are immutable sequences.

```python
point = (10, 20)

x, y = point

print(x)  # 10
print(y)  # 20
```

A single-element tuple requires a comma.

```python
a = (10)
b = (10,)

print(type(a))  # int
print(type(b))  # tuple
```

A tuple can contain mutable objects, even though its own elements cannot be reassigned.

```python
a = (1, [2, 3])
a[1].append(4)

print(a)
```

Output\:

```text
(1, [2, 3, 4])
```

##### Q17. What are set operations?

Sets contain unique, hashable elements.

```python
a = {1, 2, 3}
b = {2, 3, 4}

print(a | b)  # {1, 2, 3, 4}
print(a & b)  # {2, 3}
print(a - b)  # {1}
print(a ^ b)  # {1, 4}
```

Important methods\:

- `add()` — Adds an element.
- `update()` — Adds multiple elements.
- `remove()` — Raises an error if the element is absent.
- `discard()` — Does not raise an error if the element is absent.

An empty set is created using `set()`, not `{}`, which creates an empty dictionary.

##### Q18. How do dictionaries work?

A dictionary stores key-value pairs using a hash-table-based implementation.

```python
student = {
    "name": "Chirag",
    "marks": 85
}

print(student["name"])
print(student.get("age", 0))

student["marks"] = 90
student["subject"] = "ML"

for key, value in student.items():
    print(key, value)
```

Output\:

```text
Chirag
0
name Chirag
marks 90
subject ML
```

Important methods\:

| Method | Purpose |
|--------|--------|
| `keys()` | All keys |
| `values()` | All values |
| `items()` | Key-value pairs |
| `get(key, default)` | Safe value retrieval |
| `update()` | Add or update entries |
| `pop(key)` | Remove specified entry |
| `setdefault()` | Get or insert a default value |

Dictionary keys must be hashable. Lists cannot be used as dictionary keys, while tuples containing only hashable elements can.

##### Q19. What is the difference between `dict[key]` and `dict.get(key)`?

```python
d = {"a": 10}

print(d.get("b"))     # None
print(d.get("b", 0))  # 0
print(d["b"])         # KeyError
```

`get()` is very useful for frequency-counting programs.

```python
freq = {}

for ch in "hello":
    freq[ch] = freq.get(ch, 0) + 1

print(freq)
```

Output\:

```text
{'h': 1, 'e': 1, 'l': 2, 'o': 1}
```

---

### 3\. Conditional Statements and Loops

##### Q20. How do conditional statements work?

```python
marks = 75

if marks >= 80:
    print("Distinction")
elif marks >= 60:
    print("First Class")
else:
    print("Pass or Below")
```

Output\:

```text
First Class
```

Ternary conditional expression\:

```python
n = 10
result = "Even" if n % 2 == 0 else "Odd"

print(result)
```

Output: `Even`

##### Q21. What is the difference between `for` and `while` loops?

- `for`\: Iterates over an iterable.
- `while`\: Repeats while a condition remains true.

```python
for i in range(1, 6):
    print(i, end=" ")
```

```python
i = 1

while i <= 5:
    print(i, end=" ")
    i += 1
```

Both produce\:

```text
1 2 3 4 5
```

##### Q22. How does `range()` work?

```python
range(start, stop, step)
```

The stop value is excluded.

```python
print(list(range(5)))
print(list(range(1, 6)))
print(list(range(2, 11, 2)))
print(list(range(5, 0, -1)))
```

Output\:

```text
[0, 1, 2, 3, 4]
[1, 2, 3, 4, 5]
[2, 4, 6, 8, 10]
[5, 4, 3, 2, 1]
```

`range()` creates a memory-efficient range object rather than storing every integer in a list.

##### Q23. What is the difference between `break`, `continue` and `pass`?

| Statement | Purpose |
|--------|--------|
| `break` | Terminates the nearest loop |
| `continue` | Skips the current iteration |
| `pass` | Does nothing; acts as a placeholder |

```python
for i in range(5):
    if i == 2:
        continue
    if i == 4:
        break
    print(i, end=" ")
```

Output\:

```text
0 1 3
```

Example of `pass`\:

```python
def future_function():
    pass
```

##### Q24. What is the `else` block with a loop?

A loop's `else` block executes if the loop finishes normally without executing `break`\.

```python
for n in [1, 3, 5]:
    if n % 2 == 0:
        print("Even number found")
        break
else:
    print("No even number found")
```

Output\:

```text
No even number found
```

##### Q25. What are `enumerate()` and `zip()`?

**`enumerate()`** provides an index and value.

```python
names = ["A", "B", "C"]

for i, name in enumerate(names):
    print(i, name)
```

Output\:

```text
0 A
1 B
2 C
```

**`zip()`** combines elements from multiple iterables.

```python
names = ["A", "B"]
marks = [80, 90]

print(list(zip(names, marks)))
```

Output\:

```text
[('A', 80), ('B', 90)]
```

By default, `zip()` stops when the shortest iterable is exhausted.

---

### 4\. Python Functions

##### Q26. What is a function?

A function is a reusable block of code that performs a specific task.

```python
def add(a, b):
    return a + b

print(add(10, 20))
```

Output: `30`

- Parameters: `a` and `b`\.
- Arguments: `10` and `20`\.
- Return value: `30`\.

##### Q27. What are the different types of function arguments?

**Positional arguments\:**

```python
def subtract(a, b):
    return a - b

print(subtract(10, 3))  # 7
```

**Keyword arguments\:**

```python
print(subtract(b=3, a=10))  # 7
```

**Default arguments\:**

```python
def greet(name="User"):
    return "Hello " + name

print(greet())       # Hello User
print(greet("Raj"))  # Hello Raj
```

**Variable-length arguments\:**

```python
def total(*args):
    return sum(args)

print(total(10, 20, 30))
```

Output: `60`

##### Q28. What is the difference between `*args` and `**kwargs`?

| `*args` | `**kwargs` |
|--------|--------|
| Accepts multiple positional arguments | Accepts multiple keyword arguments |
| Stored as a tuple | Stored as a dictionary |

```python
def display(*args, **kwargs):
    print(args)
    print(kwargs)

display(10, 20, name="Raj", marks=90)
```

Output\:

```text
(10, 20)
{'name': 'Raj', 'marks': 90}
```

They are useful when the number of arguments is not known beforehand.

##### Q29. What is variable scope in Python?

Python follows the **LEGB rule** when searching for names.

```python
x = 10

def demo():
    x = 20
    print(x)

demo()
print(x)
```

Output\:

```text
20
10
```

##### Q30. What are `global` and `nonlocal`?

- `global`\: Allows assignment to a module-level variable.
- `nonlocal`\: Allows assignment to a variable in an enclosing function.

```python
x = 10

def update():
    global x
    x = 50

update()
print(x)
```

Output: `50`

Example of `nonlocal`\:

```python
def outer():
    x = 10

    def inner():
        nonlocal x
        x = 20

    inner()
    return x

print(outer())
```

Output: `20`

##### Q31. Does Python use pass-by-value or pass-by-reference?

Python uses **call by object sharing**, also called pass-by-assignment.

The function receives a reference to the same object.

```python
def change(a):
    a.append(4)

nums = [1, 2, 3]
change(nums)

print(nums)
```

Output\:

```text
[1, 2, 3, 4]
```

However\:

```python
def change(a):
    a = 100

x = 10
change(x)

print(x)
```

Output: `10`

Mutating a shared mutable object affects the caller. Reassigning the local parameter does not.

##### Q32. What is the mutable default argument problem?

Default arguments are evaluated once when the function is defined.

Incorrect\:

```python
def add_item(x, items=[]):
    items.append(x)
    return items

print(add_item(1))
print(add_item(2))
```

Output\:

```text
[1]
[1, 2]
```

Both calls reuse the same list.

Correct\:

```python
def add_item(x, items=None):
    if items is None:
        items = []

    items.append(x)
    return items

print(add_item(1))
print(add_item(2))
```

Output\:

```text
[1]
[2]
```

##### Q33. What is a lambda function?

A lambda is a small anonymous function containing a single expression.

```python
square = lambda x: x * x

print(square(5))
```

Output: `25`

Equivalent normal function\:

```python
def square(x):
    return x * x
```

Commonly used with sorting, `map()` and `filter()`\.

##### Q34. What are `map()`, `filter()` and `reduce()`?

| Function | Purpose |
|--------|--------|
| `map()` | Transform every element |
| `filter()` | Select elements satisfying a condition |
| `reduce()` | Combine elements into one result |

```python
from functools import reduce

nums = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x*x, nums))
evens = list(filter(lambda x: x % 2 == 0, nums))
product = reduce(lambda a, b: a*b, nums)

print(squares)
print(evens)
print(product)
```

Output\:

```text
[1, 4, 9, 16, 25]
[2, 4]
120
```

`map()` and `filter()` return iterators in Python 3.

---

### 5\. Comprehensions, Iterators and Generators

##### Q35. What is list comprehension?

A concise method of creating a list.

Syntax\:

```python
[expression for item in iterable if condition]
```

Normal approach\:

```python
result = []

for x in range(1, 6):
    result.append(x*x)

print(result)
```

List comprehension\:

```python
result = [x*x for x in range(1, 6)]
print(result)
```

Output\:

```text
[1, 4, 9, 16, 25]
```

Filtering with comprehension\:

```python
evens = [x for x in range(10) if x % 2 == 0]

print(evens)
```

Output\:

```text
[0, 2, 4, 6, 8]
```

##### Q36. What are dictionary and set comprehensions?

```python
squares = {x: x*x for x in range(1, 5)}

print(squares)
```

Output\:

```text
{1: 1, 2: 4, 3: 9, 4: 16}
```

Set comprehension\:

```python
nums = [1, 1, 2, 3, 3]

result = {x*x for x in nums}

print(result)
```

Output contains\:

```text
{1, 4, 9}
```

##### Q37. What is an iterable and an iterator?

- **Iterable\:** An object whose elements can be iterated over, such as a list, tuple or string.
- **Iterator\:** An object that returns elements one at a time using `next()`\.

```python
nums = [10, 20, 30]

it = iter(nums)

print(next(it))
print(next(it))
print(next(it))
```

Output\:

```text
10
20
30
```

Calling `next(it)` again raises `StopIteration`\.

##### Q38. What is a generator? How does `yield` work?

A generator produces values one at a time instead of storing all values in memory.

```python
def numbers():
    for i in range(1, 4):
        yield i

for n in numbers():
    print(n)
```

Output\:

```text
1
2
3
```

- `yield` returns a value and temporarily pauses the function.
- Execution resumes from the same position when the next value is requested.
- Local variables are preserved between executions.

##### Q39. What is the difference between `return` and `yield`?

| return | yield |
|--------|--------|
| Terminates the function call | Suspends function execution |
| Returns a final result | Produces the next value |
| Normal function | Generator function |
| May return a complete collection | Supports lazy evaluation |

##### Q40. What is the difference between list comprehension and generator expression?

```python
a = [x*x for x in range(1000)]
b = (x*x for x in range(1000))
```

| List comprehension | Generator expression |
|--------|--------|
| Creates all elements immediately | Produces elements on demand |
| Uses more memory | Memory efficient |
| Supports indexing | Does not directly support indexing |
| Reusable collection | Normally consumed once |

**AI/ML application\:** Generators are useful when processing large datasets or video frames incrementally rather than loading everything into memory.

---

### 6\. Exception Handling, Modules and File Handling

##### Q41. What is exception handling?

Exception handling prevents unexpected runtime errors from terminating a program unnecessarily.

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Execution completed")
```

Output\:

```text
Cannot divide by zero
Execution completed
```

| Keyword | Purpose |
|--------|--------|
| `try` | Code that might raise an exception |
| `except` | Handles matching exceptions |
| `else` | Executes if no exception occurs in `try` |
| `finally` | Executes during normal or exceptional exit |
| `raise` | Explicitly raises an exception |

##### Q42. What are common Python exceptions?

| Exception | Example |
|--------|--------|
| `TypeError` | `10 + "20"` |
| `ValueError` | `int("abc")` |
| `IndexError` | Invalid list index |
| `KeyError` | Missing dictionary key |
| `ZeroDivisionError` | `10 / 0` |
| `NameError` | Undefined variable |
| `AttributeError` | Invalid object attribute |
| `FileNotFoundError` | Opening a nonexistent file |
| `ImportError` | Import failure |
| `StopIteration` | Exhausted iterator |

##### Q43. How do you raise a custom exception?

```python
def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("Insufficient balance")

    return balance - amount

try:
    print(withdraw(1000, 1500))
except ValueError as e:
    print(e)
```

Output\:

```text
Insufficient balance
```

##### Q44. What is the difference between a syntax error, runtime error and logical error?

| Error | Meaning | Example |
|--------|--------|--------|
| Syntax error | Invalid Python syntax | Missing colon after `if` |
| Runtime error | Error during execution | Division by zero |
| Logical error | Executes but produces an incorrect result | Wrong formula |

Logical errors are particularly important in ML because an incorrect preprocessing or evaluation formula may produce plausible but misleading results.

##### Q45. What is the difference between a module, package and library?

- **Module\:** A Python file containing functions, classes or variables.
- **Package\:** A collection of related modules, generally organized into a directory structure.
- **Library\:** A broader collection of reusable functionality.

```python
import math

print(math.sqrt(25))
```

Other import methods\:

```python
from math import sqrt

print(sqrt(25))
```

```python
import numpy as np
```

##### Q46. What is `if __name__ == "__main__"`?

It checks whether a Python file is being executed directly rather than imported.

```python
def main():
    print("Program started")

if __name__ == "__main__":
    main()
```

When executed directly, `main()` runs.

When imported into another module, `main()` does not run automatically.

This pattern is also used in your Face Recognition System's Python service to start Uvicorn when the file is executed directly.

##### Q47. How does file handling work in Python?

```python
with open("sample.txt", "w") as file:
    file.write("Hello Python")

with open("sample.txt", "r") as file:
    print(file.read())
```

Output\:

```text
Hello Python
```

| Mode | Meaning |
|--------|--------|
| `r` | Read |
| `w` | Write; overwrite existing content |
| `a` | Append |
| `x` | Exclusive creation |
| `rb` | Read binary data |
| `wb` | Write binary data |
| `r+` | Read and write |

The `with` statement automatically closes the file when the block exits, including when an exception occurs.

##### Q48. What is the difference between `read()`, `readline()` and `readlines()`?

- `read()` — Reads the entire file or a specified number of characters.
- `readline()` — Reads one line.
- `readlines()` — Returns a list of lines.

Memory-efficient file reading\:

```python
with open("sample.txt", "r") as file:
    for line in file:
        print(line.strip())
```

##### Q49. How do you read and write CSV files in Python?

CSV stands for Comma-Separated Values.

```python
import csv

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Marks"])
    writer.writerow(["Raj", 85])

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
```

Output\:

```text
['Name', 'Marks']
['Raj', '85']
```

CSV files are commonly used for storing structured ML datasets.

##### Q50. How do you handle JSON in Python?

JSON stands for JavaScript Object Notation and is commonly used in REST APIs.

```python
import json

data = {"name": "Raj", "marks": 85}

text = json.dumps(data)
print(text)

result = json.loads(text)
print(result["marks"])
```

Output\:

```text
{"name": "Raj", "marks": 85}
85
```

| Function | Purpose |
|--------|--------|
| `json.dumps()` | Python object to JSON string |
| `json.loads()` | JSON string to Python object |
| `json.dump()` | Write JSON to a file |
| `json.load()` | Read JSON from a file |

---

### 7\. Object-Oriented Programming (OOP)

##### Q51. What is OOP?

Object-Oriented Programming is a programming approach that organizes data and behavior into objects.

Its four fundamental principles are\:

**Encapsulation**

Combine data and methods and control access.

**Inheritance**

Reuse and extend behavior from another class.

**Polymorphism**

Same interface, different implementations.

**Abstraction**

Expose essential behavior and hide implementation details.

##### Q52. What are classes, objects, `self` and constructors?

- **Class\:** Blueprint for creating objects.
- **Object\:** Instance of a class.
- **`self`\:** Reference to the current instance.
- **`__init__()`\:** Initializes an instance after it has been created.

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(self.name, self.marks)

s = Student("Raj", 85)
s.display()
```

Output\:

```text
Raj 85
```

Technically, `__new__()` creates the object and `__init__()` initializes it.

##### Q53. What is encapsulation?

Encapsulation combines related data and methods and controls access to internal data.

```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance

account = BankAccount(1000)
account.deposit(500)

print(account.get_balance())
```

Output: `1500`

Python naming conventions\:

| Attribute | Meaning |
|--------|--------|
| `name` | Public |
| `_name` | Internal/protected by convention |
| `__name` | Name-mangled attribute |

Double underscores provide name mangling, not absolute privacy or security.

##### Q54. What is inheritance?

Inheritance allows a child class to reuse and extend a parent class.

```python
class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("Barking")

d = Dog()
d.eat()
d.bark()
```

Output\:

```text
Eating
Barking
```

Types of inheritance\:

- Single.
- Multiple.
- Multilevel.
- Hierarchical.
- Hybrid.

##### Q55. What is `super()`?

`super()` accesses methods according to the class's method resolution order, commonly to initialize the parent class.

```python
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, marks):
        super().__init__(name)
        self.marks = marks

s = Student("Raj", 85)

print(s.name, s.marks)
```

Output\:

```text
Raj 85
```

##### Q56. What is polymorphism?

Polymorphism allows different objects to provide different implementations through the same interface.

```python
class Dog:
    def sound(self):
        return "Bark"

class Cat:
    def sound(self):
        return "Meow"

for animal in [Dog(), Cat()]:
    print(animal.sound())
```

Output\:

```text
Bark
Meow
```

This is also an example of duck typing: Python cares whether an object supports the required behavior rather than requiring a particular declared class.

##### Q57. What is abstraction?

Abstraction exposes essential functionality without requiring users to understand its internal implementation.

```python
from abc import ABC, abstractmethod

class Model(ABC):

    @abstractmethod
    def predict(self, x):
        pass

class SimpleModel(Model):

    def predict(self, x):
        return x * 2

model = SimpleModel()

print(model.predict(5))
```

Output: `10`

Abstract classes can define a common interface that subclasses must implement.

**ML example\:** Scikit-learn models expose common methods such as `fit()` and `predict()` while hiding algorithm-specific implementation details.

##### Q58. What is the difference between method overloading and overriding?

| Overloading | Overriding |
|--------|--------|
| Same name with different parameter signatures | Child class redefines inherited method |
| Traditional signature-based overloading is not directly supported in Python | Directly supported |
| Can use default arguments or `*args` | Uses inheritance |

Overriding example\:

```python
class Parent:
    def show(self):
        print("Parent")

class Child(Parent):
    def show(self):
        print("Child")

Child().show()
```

Output: `Child`

##### Q59. What is the difference between instance, class and static methods?

```python
class Calculator:
    name = "Calculator"

    def instance_method(self):
        return self.name

    @classmethod
    def class_method(cls):
        return cls.name

    @staticmethod
    def add(a, b):
        return a + b

c = Calculator()

print(c.instance_method())
print(Calculator.class_method())
print(Calculator.add(2, 3))
```

Output\:

```text
Calculator
Calculator
5
```

| Method | First parameter | Purpose |
|--------|--------|--------|
| Instance method | `self` | Work with instance data |
| Class method | `cls` | Work with class data |
| Static method | None required | Utility operation |

##### Q60. What is the difference between instance and class variables?

```python
class Student:
    college = "MSU"

    def __init__(self, name):
        self.name = name

a = Student("A")
b = Student("B")

print(a.college, b.college)
print(a.name, b.name)
```

Output\:

```text
MSU MSU
A B
```

- Class variable: Shared through the class unless shadowed by an instance.
- Instance variable: Belongs to a particular object.

---

### 8\. Built-in Functions and Time Complexity

##### Q61. What are the important Python built-in functions?

| Function | Example | Result |
|--------|--------|--------|
| `len()` | `len([1,2,3])` | 3 |
| `sum()` | `sum([1,2,3])` | 6 |
| `min()` | `min([3,1,2])` | 1 |
| `max()` | `max([3,1,2])` | 3 |
| `abs()` | `abs(-10)` | 10 |
| `round()` | `round(3.14159,2)` | 3.14 |
| `pow()` | `pow(2,3)` | 8 |
| `divmod()` | `divmod(10,3)` | `(3,1)` |
| `any()` | `any([0,1,0])` | True |
| `all()` | `all([1,1,0])` | False |
| `isinstance()` | `isinstance(10,int)` | True |
| `ord()` | `ord("A")` | 65 |
| `chr()` | `chr(65)` | A |
| `reversed()` | `list(reversed([1,2]))` | `[2,1]` |

##### Q62. What is time and space complexity?

- **Time complexity\:** How the number of operations grows with input size.
- **Space complexity\:** How memory requirements grow with input size.
- Big-O notation describes an asymptotic upper bound.

##### Growth of common time complexities

| Complexity | Example |
|--------|--------|
| O(1) | List indexing |
| O(log n) | Binary search |
| O(n) | Linear search |
| O(n log n) | Merge sort |
| O(n²) | Bubble sort |
| O(2ⁿ) | Naive recursive subset enumeration |

##### Q63. What are common Python collection operation complexities?

| Operation | Time complexity |
|--------|--------|
| List indexing | O(1) |
| List append | O(1) amortized |
| List insertion at beginning | O(n) |
| List membership search | O(n) |
| List pop from end | O(1) amortized |
| List slicing of k elements | O(k) |
| Dictionary lookup | O(1) average |
| Set membership | O(1) average |
| Python sorting | O(n log n) worst case |

Dictionary and set operations can degrade to O(n) in the worst case.

##### Q64. What are the important sorting algorithms?

| Algorithm | Best time | Average time | Worst time | Auxiliary space |
|--------|--------|--------|--------|--------|
| Bubble sort (optimized) | O(n) | O(n²) | O(n²) | O(1) |
| Selection sort | O(n²) | O(n²) | O(n²) | O(1) |
| Insertion sort | O(n) | O(n²) | O(n²) | O(1) |
| Merge sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick sort | O(n log n) | O(n log n) | O(n²) | O(log n) average stack |
| Timsort | O(n) | O(n log n) | O(n log n) | O(n) worst case |

Python's built-in sorting uses Timsort, which takes advantage of existing sorted sequences.

##### Q65. What is recursion?

Recursion occurs when a function calls itself to solve a smaller version of the same problem.

Every recursive solution requires a base case.

```python
def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))
```

Output: `120`

For nonnegative `n`\:

- Time complexity: O(n).
- Auxiliary space: O(n) due to recursive calls.

Iteration is often preferable in Python for large inputs because Python has a recursion-depth limit.

---

### 9\. Solved Python Programming Questions

#### String-based programming

##### Q66. Write a program to reverse a string.

**Approach\:** Use slicing with a negative step.

```python
def reverse_string(s):
    return s[::-1]

print(reverse_string("Python"))
```

**Output\:**

```text
nohtyP
```

Without slicing\:

```python
s = "Python"
result = ""

for ch in s:
    result = ch + result

print(result)
```

The slicing approach is preferable because repeated string concatenation can take quadratic time.

**Complexity\:** O(n) time and O(n) space using slicing.

##### Q67. Write a program to check whether a string is a palindrome.

A palindrome reads the same forwards and backwards.

```python
def is_palindrome(s):
    s = s.lower()
    return s == s[::-1]

print(is_palindrome("Madam"))
print(is_palindrome("Python"))
```

**Output\:**

```text
True
False
```

**Complexity\:** O(n) time and O(n) space.

##### Q68. Write a program to count the frequency of each character in a string.

**Approach\:** Use a dictionary where characters are keys and frequencies are values.

```python
def char_frequency(s):
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    return freq

print(char_frequency("hello"))
```

**Output\:**

```text
{'h': 1, 'e': 1, 'l': 2, 'o': 1}
```

Alternative using `Counter`\:

```python
from collections import Counter

print(dict(Counter("hello")))
```

**Complexity\:** O(n) time and O(k) space, where k is the number of distinct characters.

##### Q69. Write a program to find the first non-repeating character.

```python
def first_unique(s):
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    for ch in s:
        if freq[ch] == 1:
            return ch

    return None

print(first_unique("aabbcdde"))
```

**Output\:**

```text
c
```

The first loop counts occurrences, and the second loop finds the first character with frequency 1.

**Complexity\:** O(n) time and O(k) space.

##### Q70. Write a program to check whether two strings are anagrams.

Anagrams contain the same characters with the same frequencies, but their order may differ.

```python
def is_anagram(s1, s2):
    return sorted(s1.lower()) == sorted(s2.lower())

print(is_anagram("listen", "silent"))
print(is_anagram("hello", "world"))
```

**Output\:**

```text
True
False
```

Better approach using frequency counting\:

```python
from collections import Counter

def is_anagram(s1, s2):
    return Counter(s1.lower()) == Counter(s2.lower())

print(is_anagram("listen", "silent"))
```

**Complexity\:**

- Sorting approach: O(n log n) time.
- Counter approach: O(n) average time for equal-length strings.
- Auxiliary space: O(n) worst case.

##### Q71. Write a program to count vowels, consonants and digits.

```python
def count_characters(s):
    vowels = consonants = digits = 0

    for ch in s.lower():
        if ch in "aeiou":
            vowels += 1
        elif ch.isalpha():
            consonants += 1
        elif ch.isdigit():
            digits += 1

    return vowels, consonants, digits

print(count_characters("Python123"))
```

**Output\:**

```text
(1, 5, 3)
```

Spaces and special characters are ignored.

**Complexity\:** O(n) time and O(n) space because of `lower()`\.

##### Q72. Write a program to reverse the order of words in a sentence.

```python
def reverse_words(s):
    return " ".join(s.split()[::-1])

print(reverse_words("I love machine learning"))
```

**Output\:**

```text
learning machine love I
```

- `split()` separates words.
- `[::-1]` reverses their order.
- `join()` combines them into a sentence.

**Complexity\:** O(n) time and O(n) space.

##### Q73. Write a program to find the longest common prefix among strings.

**Historical Matrix recruitment practice question.** 

Input: `["flower", "flow", "flight"]`

Output: `"fl"`

**Approach\:** Sort the strings and compare the first and last strings character by character.

```python
def longest_common_prefix(words):
    if not words:
        return ""

    words = sorted(words)

    first = words[0]
    last = words[-1]
    i = 0

    while i < min(len(first), len(last)):
        if first[i] != last[i]:
            break
        i += 1

    return first[:i]

print(longest_common_prefix(
    ["flower", "flow", "flight"]
))
```

**Output\:**

```text
fl
```

**Complexity\:** O(mn log n) worst-case time, where n is the number of strings and m is their maximum length. O(n + m) auxiliary space.

---

#### Number-based programming

##### Q74. Write a program to check whether a number is prime.

A prime number is greater than 1 and divisible only by 1 and itself.

```python
from math import isqrt

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False

    return True

print(is_prime(17))
print(is_prime(20))
```

**Output\:**

```text
True
False
```

**Why check only up to the square root?**

If a number has a factor greater than its square root, its corresponding factor must be smaller than the square root.

**Complexity\:** O(√n) time and O(1) auxiliary space.

##### Q75. Write a program to print all prime numbers within a given range.

```python
from math import isqrt

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False

    return True

print([n for n in range(1, 21) if is_prime(n)])
```

**Output\:**

```text
[2, 3, 5, 7, 11, 13, 17, 19]
```

**Complexity\:** O(n√n) upper-bound time for numbers from 1 to n.

##### Q76. Write a program to calculate the factorial of a number.

Formula\:

\[
n!=n(n-1)(n-2)\cdots1
\]

Also, \(0!=1\)\.

```python
def factorial(n):
    if n < 0:
        raise ValueError("Expected non-negative number")

    result = 1

    for i in range(2, n + 1):
        result *= i

    return result

print(factorial(5))
```

**Output\:**

```text
120
```

**Complexity\:** O(n) arithmetic operations and O(1) auxiliary variables.

##### Q77. Write a program to generate the Fibonacci sequence.

Each number is the sum of the previous two numbers.

\[
F_n=F_{n-1}+F_{n-2}
\]

```python
def fibonacci(n):
    a, b = 0, 1

    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b

fibonacci(10)
```

**Output\:**

```text
0 1 1 2 3 5 8 13 21 34
```

Python evaluates the right-hand side before assigning both variables.

**Complexity\:** O(n) arithmetic operations and O(1) auxiliary variables.

Naive recursive Fibonacci takes exponential time, so the iterative approach is preferable.

##### Q78. Write a program to check whether a number is an Armstrong number.

An Armstrong number equals the sum of its digits raised to the power of the number of digits.

For example\:

\[
153=1^3+5^3+3^3
\]

```python
def is_armstrong(n):
    if n < 0:
        return False

    digits = str(n)
    power = len(digits)

    total = sum(int(d)**power for d in digits)

    return total == n

print(is_armstrong(153))
print(is_armstrong(123))
```

**Output\:**

```text
True
False
```

##### Q79. Write a program to reverse an integer without converting it into a string.

```python
def reverse_number(n):
    sign = -1 if n < 0 else 1
    n = abs(n)
    result = 0

    while n > 0:
        digit = n % 10
        result = result * 10 + digit
        n //= 10

    return sign * result

print(reverse_number(1234))
```

**Output\:**

```text
4321
```

**Working\:**

| Remaining number | Digit | Result |
|--------|--------|--------|
| 1234 | 4 | 4 |
| 123 | 3 | 43 |
| 12 | 2 | 432 |
| 1 | 1 | 4321 |

**Complexity\:** O(d) arithmetic operations for d digits and O(1) auxiliary variables.

##### Q80. Write a program to find the GCD and LCM of two numbers.

- GCD: Greatest Common Divisor.
- LCM: Least Common Multiple.

Euclidean algorithm\:

\[
GCD(a,b)=GCD(b,a\bmod b)
\]

\[
LCM(a,b)=\frac{|a\times b|}{GCD(a,b)}
\]

```python
def gcd(a, b):
    a, b = abs(a), abs(b)

    while b:
        a, b = b, a % b

    return a

def lcm(a, b):
    if a == 0 or b == 0:
        return 0

    return abs(a * b) // gcd(a, b)

print(gcd(12, 18))
print(lcm(12, 18))
```

**Output\:**

```text
6
36
```

**Complexity\:** O(log(min(a,b))) arithmetic operations for positive integers.

---

#### List, array and dictionary programming

##### Q81. Write a program to find the largest and smallest elements without built-in functions.

```python
def find_min_max(nums):
    smallest = largest = nums[0]

    for n in nums[1:]:
        if n < smallest:
            smallest = n

        if n > largest:
            largest = n

    return smallest, largest

print(find_min_max([5, 2, 8, 1, 9]))
```

**Output\:**

```text
(1, 9)
```

The input must be nonempty.

**Complexity\:** O(n) time and O(n) auxiliary space due to slicing. Iterating directly over `nums` instead would require O(1) auxiliary space.

##### Q82. Write a program to find the second-largest distinct element.

**Simple approach\:**

```python
def second_largest(nums):
    unique = sorted(set(nums))

    if len(unique) < 2:
        return None

    return unique[-2]

print(second_largest([10, 30, 20, 30, 40]))
```

**Output\:**

```text
30
```

**Complexity\:** O(n log n) time and O(n) space.

**Optimized approach without sorting\:**

```python
def second_largest(nums):
    largest = second = float("-inf")

    for n in nums:
        if n > largest:
            second = largest
            largest = n

        elif largest > n > second:
            second = n

    return None if second == float("-inf") else second

print(second_largest([10, 30, 20, 30, 40]))
```

For finite numerical inputs, this approach works even when duplicates are present.

**Complexity\:** O(n) time and O(1) space.

##### Q83. Write a program to find the Kth-smallest element in an unsorted array.

**Historical Matrix recruitment practice question.** 

```python
def kth_smallest(nums, k):
    if k < 1 or k > len(nums):
        raise ValueError("Invalid value of k")

    return sorted(nums)[k - 1]

print(kth_smallest([7, 10, 4, 3, 20, 15], 3))
```

**Output\:**

```text
7
```

Sorted array: `[3, 4, 7, 10, 15, 20]`

The third-smallest element is 7.

**Complexity\:** O(n log n) time and O(n) space.

For Kth-largest, use `sorted(nums)[-k]`\.

If distinct elements are required, remove duplicates using `set()` before sorting.

##### Q84. Write a program to remove duplicate elements while preserving order.

```python
def remove_duplicates(nums):
    seen = set()
    result = []

    for n in nums:
        if n not in seen:
            seen.add(n)
            result.append(n)

    return result

print(remove_duplicates([1, 2, 2, 3, 1, 4]))
```

**Output\:**

```text
[1, 2, 3, 4]
```

Short alternative\:

```python
nums = [1, 2, 2, 3, 1, 4]

print(list(dict.fromkeys(nums)))
```

Using only `list(set(nums))` does not guarantee preservation of the original order.

**Complexity\:** O(n) average time and O(n) space.

##### Q85. Write a program to find all duplicate elements.

```python
def find_duplicates(nums):
    seen = set()
    duplicates = set()

    for n in nums:
        if n in seen:
            duplicates.add(n)
        else:
            seen.add(n)

    return sorted(duplicates)

print(find_duplicates([1, 2, 3, 2, 4, 1, 2]))
```

**Output\:**

```text
[1, 2]
```

**Complexity\:** O(n + k log k) average time, where k is the number of distinct duplicate values. O(n) space.

Without sorting the result, average time is O(n).

##### Q86. Write a program to find the missing number from 1 to n.

**Assumption\:** The input contains distinct numbers from 1 to n, with exactly one missing number.

Formula\:

\[
Expected\ Sum=\frac{n(n+1)}{2}
\]

```python
def missing_number(nums):
    n = len(nums) + 1

    expected = n * (n + 1) // 2

    return expected - sum(nums)

print(missing_number([1, 2, 4, 5, 6]))
```

**Output\:**

```text
3
```

**Calculation\:**

- Expected sum = 21.
- Actual sum = 18.
- Missing number = 21 − 18 = 3.

**Complexity\:** O(n) time and O(1) auxiliary space.

##### Q87. Solve the Two Sum problem.

**Problem\:** Given an array and a target, return the indices of two elements whose sum equals the target.

Input\:

```text
nums = [2, 7, 11, 15]
target = 9
```

Output: `[0, 1]`

**Approach\:** Use a dictionary to store previously visited values and their indices.

##### Two Sum — step-by-step working

Target = 9 Step of 2

Current value:

Required complement: 9 − \=

Previously stored values:

---

[Previous]

[Next]

```python
def two_sum(nums, target):
    seen = {}

    for i, n in enumerate(nums):
        complement = target - n

        if complement in seen:
            return [seen[complement], i]

        seen[n] = i

    return []

print(two_sum([2, 7, 11, 15], 9))
```

**Output\:**

```text
[0, 1]
```

| Approach | Time | Space |
|--------|--------|--------|
| Nested loops | O(n²) | O(1) |
| Dictionary | O(n) average | O(n) |

##### Q88. Write a program to reverse an array without using slicing.

Use two pointers, one at the beginning and another at the end.

```python
def reverse_array(nums):
    left = 0
    right = len(nums) - 1

    while left < right:
        nums[left], nums[right] = nums[right], nums[left]

        left += 1
        right -= 1

    return nums

print(reverse_array([1, 2, 3, 4, 5]))
```

**Output\:**

```text
[5, 4, 3, 2, 1]
```

**Complexity\:** O(n) time and O(1) auxiliary space.

##### Q89. Write a program to reverse an array in groups of size K.

**Historical Matrix recruitment practice question.** 

Input\:

```text
Array = [1, 2, 3, 4, 5, 6, 7, 8]
K = 3
```

Group size (K)

- 2
- 3
- 4
Current selection unavailable.

Original array

Reverse elements inside each group

Result: \[\]

```python
def reverse_groups(nums, k):
    if k <= 0:
        raise ValueError("K must be positive")

    for i in range(0, len(nums), k):
        nums[i:i+k] = nums[i:i+k][::-1]

    return nums

print(reverse_groups([1, 2, 3, 4, 5, 6, 7, 8], 3))
```

**Output\:**

```text
[3, 2, 1, 6, 5, 4, 8, 7]
```

The final incomplete group is also reversed in this version of the problem.

**Complexity\:** O(n) time and O(min(k,n)) auxiliary space.

**In-place approach with O(1) auxiliary space\:**

```python
def reverse_groups(nums, k):
    if k <= 0:
        raise ValueError("K must be positive")

    for i in range(0, len(nums), k):
        left = i
        right = min(i + k - 1, len(nums) - 1)

        while left < right:
            nums[left], nums[right] = nums[right], nums[left]

            left += 1
            right -= 1

    return nums

print(reverse_groups([1, 2, 3, 4, 5, 6, 7, 8], 3))
```

##### Q90. Write a program to move all zeros to the end of an array.

Preserve the relative order of nonzero elements.

```python
def move_zeros(nums):
    j = 0

    for i in range(len(nums)):
        if nums[i] != 0:
            nums[i], nums[j] = nums[j], nums[i]
            j += 1

    return nums

print(move_zeros([0, 1, 0, 3, 12]))
```

**Output\:**

```text
[1, 3, 12, 0, 0]
```

`j` represents the next position where a nonzero value should be placed.

**Complexity\:** O(n) time and O(1) auxiliary space.

##### Q91. Write a program to find common elements between two arrays.

```python
def intersection(a, b):
    return sorted(set(a) & set(b))

print(intersection([1, 2, 3, 4], [3, 4, 5, 6]))
```

**Output\:**

```text
[3, 4]
```

Set intersection removes duplicate values.

**Complexity\:** O(n + m + k log k) average time with sorting, where k is the result size.

##### Q92. Write a program to count the frequency of array elements.

```python
def frequency(nums):
    freq = {}

    for n in nums:
        freq[n] = freq.get(n, 0) + 1

    return freq

print(frequency([1, 2, 2, 3, 3, 3]))
```

**Output\:**

```text
{1: 1, 2: 2, 3: 3}
```

Finding the most frequent element\:

```python
from collections import Counter

nums = [1, 2, 2, 3, 3, 3]

print(Counter(nums).most_common(1))
```

Output: `[(3, 3)]`

**Complexity\:** O(n) average time and O(k) space.

##### Q93. Write a program to find the middle element of a linked list.

**Historical Matrix recruitment practice question.** 

Use two pointers\:

- Slow pointer moves one position at a time.
- Fast pointer moves two positions at a time.
- When fast reaches the end, slow is at the middle.

> **Slider**
>
> Current value unavailable.
>
> **Range:** 0 to 2
>
> **Step:** 1
>
> **Scale labels:** 0 — Start · 1 — Move 1 · 2 — Move 2

```python
class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node

def find_middle(head):
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    return slow.value if slow else None

head = Node(1, Node(2, Node(3, Node(4, Node(5)))))

print(find_middle(head))
```

**Output\:**

```text
3
```

For an even-length linked list, this implementation returns the second middle element.

**Complexity\:** O(n) time and O(1) auxiliary space.

##### Q94. Write a program to merge two dictionaries and add values of common keys.

```python
def merge_dicts(a, b):
    result = a.copy()

    for key, value in b.items():
        result[key] = result.get(key, 0) + value

    return result

a = {"x": 10, "y": 20}
b = {"y": 5, "z": 30}

print(merge_dicts(a, b))
```

**Output\:**

```text
{'x': 10, 'y': 25, 'z': 30}
```

**Complexity\:** O(n + m) average time and O(n + m) space.

---

### 10\. Sorting and Searching Programs

##### Q95. Implement linear search.

Linear search checks each element until the target is found.

```python
def linear_search(nums, target):
    for i, n in enumerate(nums):
        if n == target:
            return i

    return -1

print(linear_search([10, 20, 30, 40], 30))
```

**Output\:**

```text
2
```

- Works on sorted and unsorted arrays.
- Time complexity: O(n).
- Auxiliary space: O(1).

##### Q96. Implement binary search.

Binary search repeatedly divides the search range into two halves.

**Requirement\:** The input array must be sorted.

**Target = 80** Step of 3

Left =, Right =, Mid =

[Previous]

[Next]

```python
def binary_search(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid

        elif nums[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return -1

print(binary_search([10, 20, 30, 40, 50], 40))
```

**Output\:**

```text
3
```

**Complexity\:** O(log n) time and O(1) auxiliary space.

##### Q97. What is the difference between linear search and binary search?

| Linear search | Binary search |
|--------|--------|
| Checks elements sequentially | Divides search range into halves |
| Sorting not required | Sorted input required |
| O(n) worst-case time | O(log n) worst-case time |
| Suitable for unsorted data | Suitable for repeated searches on sorted data |

##### Q98. Implement bubble sort.

Bubble sort repeatedly compares adjacent elements and swaps them if they are in the wrong order.

```python
def bubble_sort(nums):
    n = len(nums)

    for i in range(n):
        swapped = False

        for j in range(n - i - 1):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j+1] = nums[j+1], nums[j]
                swapped = True

        if not swapped:
            break

    return nums

print(bubble_sort([5, 3, 8, 1, 2]))
```

**Output\:**

```text
[1, 2, 3, 5, 8]
```

After each pass, the largest remaining element reaches its correct position.

**Complexity\:**

- Best case: O(n).
- Average and worst case: O(n²).
- Auxiliary space: O(1).

##### Q99. Implement selection sort.

Selection sort repeatedly finds the smallest element in the unsorted portion and places it at the beginning.

```python
def selection_sort(nums):
    n = len(nums)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if nums[j] < nums[min_index]:
                min_index = j

        nums[i], nums[min_index] = nums[min_index], nums[i]

    return nums

print(selection_sort([64, 25, 12, 22, 11]))
```

**Output\:**

```text
[11, 12, 22, 25, 64]
```

**Complexity\:** O(n²) time and O(1) auxiliary space.

##### Q100. Implement insertion sort.

Insertion sort takes an element and inserts it into its correct position within the already sorted portion.

```python
def insertion_sort(nums):
    for i in range(1, len(nums)):
        key = nums[i]
        j = i - 1

        while j >= 0 and nums[j] > key:
            nums[j+1] = nums[j]
            j -= 1

        nums[j+1] = key

    return nums

print(insertion_sort([5, 2, 4, 6, 1, 3]))
```

**Output\:**

```text
[1, 2, 3, 4, 5, 6]
```

**Complexity\:**

- Best case: O(n).
- Worst case: O(n²).
- Auxiliary space: O(1).

Useful for small or nearly sorted datasets.

##### Q101. Implement merge sort.

Merge sort is a divide-and-conquer algorithm.

1. Divide the array into two halves.
2. Recursively sort both halves.
3. Merge the sorted halves.

```python
def merge_sort(nums):
    if len(nums) <= 1:
        return nums

    mid = len(nums) // 2

    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

print(merge_sort([8, 3, 5, 1]))
```

**Output\:**

```text
[1, 3, 5, 8]
```

**Complexity\:** O(n log n) time and O(n) auxiliary space.

---

### 11\. Matrix Programming

Python lists can represent matrices before using NumPy. These questions are particularly relevant to AI/ML because datasets, images and neural network weights are often represented using multidimensional arrays.

##### Q102. Write a program to calculate the transpose of a matrix.

Transpose converts rows into columns.

```python
def transpose(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    return [
        [matrix[i][j] for i in range(rows)]
        for j in range(cols)
    ]

A = [[1, 2, 3], [4, 5, 6]]

print(transpose(A))
```

**Output\:**

```text
[[1, 4], [2, 5], [3, 6]]
```

Short alternative\:

```python
A = [[1, 2, 3], [4, 5, 6]]

result = [list(row) for row in zip(*A)]

print(result)
```

**Complexity\:** O(mn) time and O(mn) output space.

##### Q103. Write a program to add two matrices.

Both matrices must have the same dimensions.

```python
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

result = [
    [A[i][j] + B[i][j] for j in range(len(A[0]))]
    for i in range(len(A))
]

print(result)
```

**Output\:**

```text
[[6, 8], [10, 12]]
```

**Complexity\:** O(mn) time and O(mn) output space.

##### Q104. Write a program to multiply two matrices.

**Condition\:** The number of columns in A must equal the number of rows in B.

If A has shape (m, n) and B has shape (n, p), the result has shape (m, p).

\[
C_{ij}=\sum_{k=1}^{n}A_{ik}B_{kj}
\]

##### Matrix multiplication working

- C₁₁
- C₁₂
- C₂₁
- C₂₂
Current selection unavailable.

\[
(\times)+(\times)=
\]

```python
def multiply(A, B):
    if len(A[0]) != len(B):
        raise ValueError("Incompatible dimensions")

    result = []

    for i in range(len(A)):
        row = []

        for j in range(len(B[0])):
            total = 0

            for k in range(len(B)):
                total += A[i][k] * B[k][j]

            row.append(total)

        result.append(row)

    return result

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

print(multiply(A, B))
```

**Output\:**

```text
[[19, 22], [43, 50]]
```

**Complexity\:** O(mnp) time and O(mp) output space.

##### Q105. Write a program to calculate the sum of diagonal elements.

For a square matrix\:

- Primary diagonal: `matrix[i][i]`
- Secondary diagonal: `matrix[i][n-1-i]`

```python
A = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

n = len(A)

primary = sum(A[i][i] for i in range(n))
secondary = sum(A[i][n-1-i] for i in range(n))

print(primary)
print(secondary)
```

**Output\:**

```text
15
15
```

Primary: 1 + 5 + 9 = 15.

Secondary: 3 + 5 + 7 = 15.

**Complexity\:** O(n) time and O(1) auxiliary space.

##### Q106. Write a program to flatten a two-dimensional list.

```python
matrix = [[1, 2], [3, 4], [5, 6]]

result = [n for row in matrix for n in row]

print(result)
```

**Output\:**

```text
[1, 2, 3, 4, 5, 6]
```

Flattening converts multidimensional data into one dimension.

**AI/ML application\:** Converting an 8 × 8 grayscale image into 64 numerical features, as used in your Digits classification practical.

**Complexity\:** O(mn) time and O(mn) output space.

##### Q107. Write a program to calculate row-wise and column-wise sums.

```python
A = [
    [1, 2, 3],
    [4, 5, 6]
]

row_sums = [sum(row) for row in A]

column_sums = [sum(col) for col in zip(*A)]

print(row_sums)
print(column_sums)
```

**Output\:**

```text
[6, 15]
[5, 7, 9]
```

This concept will also be useful for understanding NumPy's `axis` parameter.

---

### 12\. Mathematical and ML-Oriented Programming

##### Q108. Write a program to calculate the mean.

Mean is the arithmetic average of all values.

\[
\mu=\frac{\sum_{i=1}^{n}x_i}{n}
\]

```python
def mean(nums):
    return sum(nums) / len(nums)

print(mean([2, 4, 6, 8]))
```

**Output\:**

```text
5.0
```

**Complexity\:** O(n) time and O(1) auxiliary space.

##### Q109. Write a program to calculate the median.

Median is the middle value after sorting.

- Odd number of elements: Middle element.
- Even number of elements: Average of the two middle elements.

```python
def median(nums):
    nums = sorted(nums)
    n = len(nums)
    mid = n // 2

    if n % 2 == 0:
        return (nums[mid-1] + nums[mid]) / 2

    return nums[mid]

print(median([3, 1, 5]))
print(median([2, 4, 6, 8]))
```

**Output\:**

```text
3
5.0
```

**Complexity\:** O(n log n) time and O(n) auxiliary space.

Median is often used for missing-value imputation when numerical data contains outliers.

##### Q110. Write a program to calculate the mode.

Mode is the most frequently occurring value.

```python
from collections import Counter

def mode(nums):
    return Counter(nums).most_common(1)[0]

print(mode([1, 2, 2, 3, 4]))
```

**Output\:**

```text
2
```

For ties, this implementation returns the first encountered value among those with maximum frequency.

**Complexity\:** O(n) average time and O(k) space.

##### Q111. Write a program to calculate variance and standard deviation.

**Population variance\:**

\[
\sigma^2=\frac{\sum(x_i-\mu)^2}{n}
\]

**Population standard deviation\:**

\[
\sigma=\sqrt{\sigma^2}
\]

Given data: `[2, 4, 6, 8]`

Mean\:

\[
\mu=\frac{2+4+6+8}{4}=5
\]

| Value | Deviation | Squared deviation |
|--------|--------|--------|
| 2 | −3 | 9 |
| 4 | −1 | 1 |
| 6 | 1 | 1 |
| 8 | 3 | 9 |

\[
Variance=\frac{9+1+1+9}{4}=5
\]

\[
SD=\sqrt5=2.236
\]

```python
from math import sqrt

def variance_std(nums):
    mean = sum(nums) / len(nums)

    variance = sum(
        (x - mean)**2 for x in nums
    ) / len(nums)

    return variance, sqrt(variance)

v, sd = variance_std([2, 4, 6, 8])

print(v)
print(round(sd, 3))
```

**Output\:**

```text
5.0
2.236
```

**Complexity\:** O(n) time and O(1) auxiliary space.

**Important MCQ\:** Sample variance divides by n − 1, while population variance divides by n.

##### Q112. Write a program to perform Min-Max normalization without libraries.

Formula\:

\[
x'=\frac{x-x_{\min}}{x_{\max}-x_{\min}}
\]

```python
def normalize(nums):
    low = min(nums)
    high = max(nums)

    if low == high:
        return [0.0] * len(nums)

    return [
        (x - low) / (high - low)
        for x in nums
    ]

print(normalize([10, 20, 30, 40, 50]))
```

**Output\:**

```text
[0.0, 0.25, 0.5, 0.75, 1.0]
```

Min-Max normalization maps the training values into the range 0 to 1 by default.

**Complexity\:** O(n) time and O(n) output space.

##### Q113. Write a program to standardize numerical data.

Formula\:

\[
z=\frac{x-\mu}{\sigma}
\]

```python
from math import sqrt

def standardize(nums):
    mean = sum(nums) / len(nums)

    std = sqrt(
        sum((x-mean)**2 for x in nums) / len(nums)
    )

    if std == 0:
        return [0.0] * len(nums)

    return [(x - mean) / std for x in nums]

print(standardize([10, 20, 30]))
```

Approximate output\:

```text
[-1.2247, 0.0, 1.2247]
```

The standardized training data has mean approximately 0 and population standard deviation approximately 1 for a nonconstant feature.

##### Q114. Write a program to calculate Euclidean and Manhattan distances.

Given two points\:

\[
A=(1,2),\quad B=(4,6)
\]

**Euclidean distance\:**

\[
d(A,B)=\sqrt{\sum(A_i-B_i)^2}
\]

**Manhattan distance\:**

\[
d(A,B)=\sum|A_i-B_i|
\]

Euclidean = 5

Manhattan = 7

```python
from math import sqrt

def euclidean(a, b):
    return sqrt(sum((x-y)**2 for x, y in zip(a, b)))

def manhattan(a, b):
    return sum(abs(x-y) for x, y in zip(a, b))

a = [1, 2]
b = [4, 6]

print(euclidean(a, b))
print(manhattan(a, b))
```

**Output\:**

```text
5.0
7
```

Both vectors must have the same dimensions.

**Application\:** KNN and clustering algorithms use distance calculations to measure similarity.

**Complexity\:** O(n) time and O(1) auxiliary space.

##### Q115. Write a program to calculate classification accuracy without Scikit-learn.

Formula\:

\[
Accuracy=\frac{Correct\ Predictions}{Total\ Predictions}
\]

```python
def accuracy(y_true, y_pred):
    if len(y_true) != len(y_pred) or not y_true:
        raise ValueError("Invalid input")

    correct = sum(
        a == b for a, b in zip(y_true, y_pred)
    )

    return correct / len(y_true)

actual = [1, 0, 1, 1, 0]
predicted = [1, 0, 0, 1, 0]

print(accuracy(actual, predicted))
```

**Output\:**

```text
0.8
```

Accuracy = 4/5 = 80%.

Python treats `True` as 1 and `False` as 0 in numerical operations.

##### Q116. Write a program to handle missing numerical values using mean imputation.

```python
def fill_missing(nums):
    valid = [x for x in nums if x is not None]

    if not valid:
        raise ValueError("No valid values")

    mean = sum(valid) / len(valid)

    return [
        mean if x is None else x
        for x in nums
    ]

print(fill_missing([10, None, 20, 30, None]))
```

**Output\:**

```text
[10, 20.0, 20, 30, 20.0]
```

Mean of valid values = 20.

This example handles Python `None`; numerical `NaN` values require additional checking.

In actual ML workflows, the imputation mean should be calculated from training data only to prevent data leakage.

##### Q117. Write a program to filter student records using a condition.

```python
students = [
    {"name": "A", "marks": 85},
    {"name": "B", "marks": 45},
    {"name": "C", "marks": 75}
]

result = [
    s["name"]
    for s in students
    if s["marks"] >= 60
]

print(result)
```

**Output\:**

```text
['A', 'C']
```

This is similar to conditional row filtering in Pandas.

**Complexity\:** O(n) time and O(n) worst-case output space.

---

### 13\. Important Python Technical MCQs

##### Q118. Which of the following is immutable?

A. List
B. Set
C. Dictionary
D. Tuple

**Correct answer: D. Tuple**

Tuple elements cannot be reassigned after creation.

##### Q119. Which data structure provides average O(1) membership checking?

A. List
B. Tuple
C. Set
D. String

**Correct answer: C. Set**

Sets use hash tables, which provide average constant-time lookup.

##### Q120. What is the output of `2 ** 3 ** 2`?

A. 64
B. 512
C. 36
D. 256

**Correct answer: B. 512**

Exponentiation is right-associative.

\[
2^{(3^2)}=2^9=512
\]

##### Q121. What is the return value of `list.append()`?

A. Updated list
B. Added element
C. None
D. True

**Correct answer: C. None**

`append()` modifies the original list in place.

##### Q122. Which function creates an iterator from an iterable?

A. `next()`
B. `iter()`
C. `yield()`
D. `range()`

**Correct answer: B. `iter()`**

`next()` retrieves the next element from an iterator.

##### Q123. Which statement is used to produce a value from a generator?

A. `return`
B. `continue`
C. `yield`
D. `break`

**Correct answer: C. `yield`**

It suspends execution while preserving the generator's state.

##### Q124. What is the default return value of a Python function without a return statement?

A. 0
B. False
C. Empty string
D. None

**Correct answer: D. None**

##### Q125. Which of the following cannot be used as a dictionary key?

A. Integer
B. String
C. List
D. Tuple containing integers

**Correct answer: C. List**

Lists are mutable and unhashable.

##### Q126. Which exception occurs when accessing an invalid list index?

A. KeyError
B. IndexError
C. TypeError
D. ValueError

**Correct answer: B. IndexError**

`KeyError` normally occurs when accessing an absent dictionary key.

##### Q127. Which statement about Python dictionaries is correct?

A. Duplicate keys are allowed.
B. Dictionary values must be unique.
C. Dictionary keys must be hashable.
D. Dictionaries cannot be modified.

**Correct answer: C. Dictionary keys must be hashable.**

Values can be duplicated and can also be mutable.

##### Q128. What is the output of `bool("False")`?

A. False
B. True
C. None
D. TypeError

**Correct answer: B. True**

Any nonempty string is truthy.

##### Q129. What is the output of `10 // -3`?

A. −3
B. −4
C. −3.33
D. Error

**Correct answer: B. −4**

Floor division rounds toward negative infinity.

##### Q130. Which method creates a new sorted list?

A. `sort()`
B. `sorted()`
C. `reverse()`
D. `append()`

**Correct answer: B. `sorted()`**

`sort()` modifies the original list and returns `None`\.

##### Q131. Which is the worst-case time complexity of binary search?

A. O(1)
B. O(n)
C. O(log n)
D. O(n²)

**Correct answer: C. O(log n)**

Binary search halves the search range during each iteration.

##### Q132. What is the difference between `remove()` and `pop()` in a list?

A. Both remove elements by value.
B. Both remove elements by index.
C. `remove()` uses a value; `pop()` uses an index.
D. `remove()` returns the deleted element.

**Correct answer: C.**

`remove()` deletes the first matching value. `pop()` removes and returns an element at the specified index.

##### Q133. Which block executes whether or not an exception occurs?

A. `try`
B. `except`
C. `else`
D. `finally`

**Correct answer: D. `finally`**

It is commonly used for cleanup operations.

##### Q134. Which of the following creates an empty set?

A. `{}`
B. `[]`
C. `()`
D. `set()`

**Correct answer: D. `set()`**

`{}` creates an empty dictionary.

##### Q135. Which OOP principle allows a subclass to redefine a parent class method?

A. Encapsulation
B. Polymorphism
C. Compilation
D. Aggregation

**Correct answer: B. Polymorphism**

Method overriding supports runtime polymorphism.

##### Q136. Which function should be used to get the data type of an object?

A. `typeof()`
B. `type()`
C. `datatype()`
D. `class()`

**Correct answer: B. `type()`**

##### Q137. Which sorting algorithm is used by Python's built-in sorting?

A. Bubble sort
B. Selection sort
C. Timsort
D. Heap sort

**Correct answer: C. Timsort**

It is a stable adaptive sorting algorithm based on merging and insertion techniques.

---

### 14\. Tricky Python Output-Prediction Questions

##### Q138. Predict the output of list assignment.

```python
a = [1, 2, 3]
b = a

b.append(4)

print(a)
print(b)
```

**Output\:**

```text
[1, 2, 3, 4]
[1, 2, 3, 4]
```

Both variables refer to the same list.

##### Q139. Predict the output of a copied list.

```python
a = [1, 2, 3]
b = a[:]

b.append(4)

print(a)
print(b)
```

**Output\:**

```text
[1, 2, 3]
[1, 2, 3, 4]
```

Slicing creates a new outer list.

##### Q140. Predict the output of nested list multiplication.

```python
a = [[0] * 3] * 3

a[0] = 1

print(a)
```

**Output\:**

```text
[[1, 0, 0], [1, 0, 0], [1, 0, 0]]
```

All three rows refer to the same inner list.

Shared rows

All rows change.

Independent rows

Only one element changes.

Correct initialization\:

```python
a = [[0] * 3 for _ in range(3)]

a[0] = 1

print(a)
```

Output\:

```text
[[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

##### Q141. Predict the output of list multiplication.

```python
a = [1, 2] * 3

print(a)
```

**Output\:**

```text
[1, 2, 1, 2, 1, 2]
```

List multiplication repeats elements rather than performing numerical multiplication.

##### Q142. Predict the output of the following dictionary.

```python
d = {"a": 1, "b": 2, "a": 3}

print(d)
```

**Output\:**

```text
{'a': 3, 'b': 2}
```

The later value replaces the earlier value associated with the same key.

##### Q143. Predict the output.

```python
print(len(set([1, 2, 2, 3, 3, 3])))
```

**Output\:**

```text
3
```

A set removes duplicate elements.

##### Q144. Predict the output of the following slice.

```python
s = "MachineLearning"

print(s[0:7])
print(s[-8:])
```

**Output\:**

```text
Machine
Learning
```

The stop index in slicing is excluded.

##### Q145. Predict the output of boolean arithmetic.

```python
print(True + True)
print(True * 5)
print(False + 10)
```

**Output\:**

```text
2
5
10
```

`bool` is a subclass of `int` in Python.

##### Q146. Predict the output of logical operators.

```python
print(0 or 5)
print(3 and 7)
print("" or "Python")
print(0 and 10)
```

**Output\:**

```text
5
7
Python
0
```

Python's `and` and `or` return operands, not necessarily Boolean values.

- `or`\: Returns the first truthy operand, or the final operand.
- `and`\: Returns the first falsy operand, or the final operand.

##### Q147. Predict the output of floating-point comparison.

```python
print(0.1 + 0.2 == 0.3)
```

**Output\:**

```text
False
```

Many decimal fractions cannot be represented exactly in binary floating-point.

Correct approach\:

```python
import math

print(math.isclose(0.1 + 0.2, 0.3))
```

Output: `True`

This is important when comparing ML calculations and numerical results.

##### Q148. Predict the output of Python's rounding function.

```python
print(round(2.5))
print(round(3.5))
```

**Output\:**

```text
2
4
```

Python uses rounding to the nearest even number for exact halfway cases.

##### Q149. Predict the output of a consumed iterator.

```python
a = map(lambda x: x*2, [1, 2, 3])

print(list(a))
print(list(a))
```

**Output\:**

```text
[2, 4, 6]
[]
```

The first conversion consumes the iterator.

##### Q150. Predict the output of `zip()` with unequal-length lists.

```python
a = [1, 2, 3]
b = ["a", "b"]

print(list(zip(a, b)))
```

**Output\:**

```text
[(1, 'a'), (2, 'b')]
```

`zip()` stops when the shorter iterable is exhausted.

##### Q151. Predict the output of a nested comprehension.

```python
result = [
    i*j
    for i in range(1, 3)
    for j in range(1, 4)
]

print(result)
```

**Output\:**

```text
[1, 2, 3, 2, 4, 6]
```

Equivalent code\:

```python
result = []

for i in range(1, 3):
    for j in range(1, 4):
        result.append(i*j)
```

##### Q152. Predict the output of list modification inside a function.

```python
def update(a):
    a += [4]

nums = [1, 2, 3]

update(nums)

print(nums)
```

**Output\:**

```text
[1, 2, 3, 4]
```

For lists, `+=` normally modifies the existing list.

However\:

```python
def update(a):
    a = a + [4]

nums = [1, 2, 3]

update(nums)

print(nums)
```

Output\:

```text
[1, 2, 3]
```

The second example creates a new list and reassigns only the local variable.

##### Q153. Predict the output of dictionary key collisions between Boolean and integer values.

```python
d = {True: "A", 1: "B"}

print(len(d))
print(d)
```

**Output\:**

```text
1
{True: 'B'}
```

`True` and `1` compare equal and have the same hash, so they represent the same dictionary key.

##### Q154. Predict the output of string comparison.

```python
print("10" > "2")
print("apple" < "banana")
```

**Output\:**

```text
False
True
```

Strings are compared lexicographically rather than numerically.

##### Q155. Predict the output of a `finally` block containing a return statement.

```python
def demo():
    try:
        return 10
    finally:
        return 20

print(demo())
```

**Output\:**

```text
20
```

The return statement in `finally` overrides the earlier return. Avoid writing this pattern because it can also suppress exceptions.

##### Q156. Predict the output of conditional list comprehension.

```python
result = [
    x*x if x % 2 == 0 else x
    for x in range(1, 6)
]

print(result)
```

**Output\:**

```text
[1, 4, 3, 16, 5]
```

Even numbers are squared, and odd numbers remain unchanged.

##### Q157. Predict the output of class variable modification.

```python
class Student:
    marks = 50

a = Student()
b = Student()

a.marks = 90

print(a.marks)
print(b.marks)
print(Student.marks)
```

**Output\:**

```text
90
50
50
```

Assigning `a.marks` creates an instance attribute that shadows the class attribute.

---

### 15\. Python Debugging Questions

##### Q158. Identify and correct the error.

```python
age = input("Enter age: ")
print(age + 5)
```

**Error\:** `TypeError`

`input()` always returns a string.

Correct code\:

```python
age = int(input("Enter age: "))
print(age + 5)
```

Sample input: `20`

Output: `25`

##### Q159. Identify and correct the error.

```python
nums = [3, 1, 2]

result = nums.sort()

print(result)
```

**Problem\:** Prints `None`\.

`sort()` sorts the list in place.

Correct code\:

```python
nums = [3, 1, 2]

nums.sort()

print(nums)
```

Alternatively\:

```python
nums = [3, 1, 2]

result = sorted(nums)

print(result)
```

Output\:

```text
[1, 2, 3]
```

##### Q160. Identify and correct the list index error.

```python
nums = [10, 20, 30]

for i in range(len(nums) + 1):
    print(nums[i])
```

**Error\:** `IndexError`

Valid indices are 0, 1 and 2, but the loop also accesses index 3.

Correct code\:

```python
nums = [10, 20, 30]

for i in range(len(nums)):
    print(nums[i])
```

Prefer direct iteration if the index is unnecessary.

```python
for n in nums:
    print(n)
```

##### Q161. Identify and correct the dictionary error.

```python
freq = {}

for ch in "hello":
    freq[ch] += 1
```

**Error\:** `KeyError`

The key does not exist when it is encountered for the first time.

Correct code\:

```python
freq = {}

for ch in "hello":
    freq[ch] = freq.get(ch, 0) + 1

print(freq)
```

Output\:

```text
{'h': 1, 'e': 1, 'l': 2, 'o': 1}
```

##### Q162. Identify and correct the problem with removing elements during iteration.

```python
nums = [1, 2, 2, 3, 4]

for n in nums:
    if n == 2:
        nums.remove(n)

print(nums)
```

Output\:

```text
[1, 2, 3, 4]
```

**Problem\:** Removing an element shifts subsequent indices, which can cause some elements to be skipped.

Correct code\:

```python
nums = [1, 2, 2, 3, 4]

nums = [n for n in nums if n != 2]

print(nums)
```

Output\:

```text
[1, 3, 4]
```

##### Q163. Identify and correct the scope error.

```python
count = 0

def increment():
    count += 1

increment()
```

**Error\:** `UnboundLocalError`

Because `count` is assigned inside the function, Python treats it as a local variable.

Correct code\:

```python
count = 0

def increment():
    global count
    count += 1

increment()

print(count)
```

Output: `1`

A cleaner design avoids unnecessary global variables\:

```python
def increment(count):
    return count + 1

count = 0
count = increment(count)

print(count)
```

##### Q164. Identify and correct the missing `self` error.

```python
class Calculator:
    def add(a, b):
        return a + b

c = Calculator()

print(c.add(2, 3))
```

**Error\:** `TypeError`

Instance methods automatically receive the instance as their first argument.

Correct code\:

```python
class Calculator:
    def add(self, a, b):
        return a + b

c = Calculator()

print(c.add(2, 3))
```

Output: `5`

Alternatively, use `@staticmethod` because this method does not require instance data.

##### Q165. Identify and correct the problem with the average calculation.

```python
def average(nums):
    return sum(nums) / len(nums)

print(average([]))
```

**Error\:** `ZeroDivisionError`

An empty list has length zero.

Correct code\:

```python
def average(nums):
    if not nums:
        raise ValueError("List cannot be empty")

    return sum(nums) / len(nums)

try:
    print(average([]))
except ValueError as e:
    print(e)
```

Output\:

```text
List cannot be empty
```

---

### 16\. Assessment Input and Output Handling

##### Q166. How do you accept integers and arrays from standard input in Python?

**Single integer\:**

```python
n = int(input())
```

Input\:

```text
5
```

**Multiple integers\:**

```python
a, b = map(int, input().split())

print(a + b)
```

Input\:

```text
10 20
```

Output\:

```text
30
```

**Array input\:**

```python
nums = list(map(int, input().split()))

print(sum(nums))
```

Input\:

```text
1 2 3 4 5
```

Output\:

```text
15
```

**Array with size\:**

```python
n = int(input())
nums = list(map(int, input().split()))

print(max(nums))
```

Input\:

```text
5
10 30 20 50 40
```

Output\:

```text
50
```

##### Q167. How do you accept a two-dimensional matrix from standard input?

```python
rows, cols = map(int, input().split())

matrix = []

for _ in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

print(matrix)
```

Input\:

```text
2 3
1 2 3
4 5 6
```

Output\:

```text
[[1, 2, 3], [4, 5, 6]]
```

For assessment problems, follow the specified output format. Avoid unnecessary input prompts or labels unless the question requires them.

##### Q168. How do you handle multiple test cases in a programming assessment?

```python
def solve():
    nums = list(map(int, input().split()))
    print(sum(nums))

t = int(input())

for _ in range(t):
    solve()
```

Input\:

```text
3
1 2 3
10 20 30
4 5 6
```

Output\:

```text
6
60
15
```

##### Q169. How do you check your programming solution against edge cases?

Consider the following problem: Find the second-largest distinct element.

```python
def second_largest(nums):
    unique = sorted(set(nums))

    if len(unique) < 2:
        return None

    return unique[-2]
```

Important test cases\:

| Input | Expected output | Reason |
|--------|--------|--------|
| `[10, 20, 30]` | 20 | Normal case |
| `[30, 20, 10]` | 20 | Reverse order |
| `[10, 20, 20]` | 10 | Duplicate largest |
| `[-10, -20, -30]` | −20 | Negative values |
| `[5, 5, 5]` | None | No distinct second value |
| `[1]` | None | Single element |
| `[]` | None | Empty input |

You can verify these cases using Python assertions.

```python
assert second_largest([10, 20, 30]) == 20
assert second_largest([10, 20, 20]) == 10
assert second_largest([-10, -20, -30]) == -20
assert second_largest([5, 5, 5]) is None
assert second_largest([]) is None

print("All tests passed")
```

An `assert` statement checks whether a condition is true and raises `AssertionError` if it is false. This is also the fundamental assertion mechanism used in PyTest, making it directly relevant to your TestForge AI project.



---

## #3 · User · 12/20/2026, 5:38:24 PM

Start Next Phase

---

## #4 · ChatGPT · 12/20/2026, 5:40:12 PM · gpt-6.3-astra-wm

### Phase 2 — NumPy, Pandas and Data Visualization

#### 1. NumPy Fundamentals

##### Q1. What is NumPy? Why is it used in Machine Learning?

**NumPy (Numerical Python)** is a Python library used for efficient numerical calculations and multidimensional array operations.

Important features:

- Faster numerical calculations than ordinary Python loops.
- Efficient memory usage for numerical data.
- Multidimensional array support.
- Mathematical and statistical functions.
- Matrix and linear algebra operations.
- Vectorization and broadcasting.

**Applications in AI/ML**

- Representing datasets as matrices.
- Performing feature scaling.
- Calculating distances in KNN and K-Means.
- Representing images as pixel arrays.
- Performing neural network calculations.
- Calculating evaluation metrics.

Importing NumPy:

```python
import numpy as np
```

##### Q2. What is the difference between NumPy arrays and Python lists?

| Feature | Python List | NumPy Array |
|---|---|---|
| Data types | Can contain different types | Generally contains one data type |
| Execution speed | Slower for numerical operations | Faster for numerical operations |
| Memory consumption | Generally higher | Generally lower for numeric data |
| Mathematical operations | Often require loops | Direct operations supported |
| Multidimensional data | Nested lists | Native support |
| Size | Dynamically resizable | Usually fixed after creation |
| Broadcasting | No | Yes |
| Main application | General programming | Numerical computing and ML |

```python
import numpy as np

a = [1, 2, 3]
b = np.array([1, 2, 3])

print(a * 2)
print(b * 2)
```

**Output**

```text
[1, 2, 3, 1, 2, 3]
[2 4 6]
```

Python list multiplication repeats elements. NumPy multiplication performs element-wise multiplication.

##### Q3. Why is NumPy faster than Python lists?

- Numerical arrays generally store elements in compact memory blocks.
- Elements have a common data type.
- Many operations execute using optimized compiled code.
- Vectorization reduces Python-level loop overhead.
- Optimized numerical libraries can use hardware efficiently.

**Interview answer**

NumPy is faster because it stores numerical data efficiently and performs operations using optimized compiled implementations. This reduces the overhead of executing individual Python operations inside loops.

##### Q4. What is an ndarray?

`ndarray` stands for **N-dimensional array**.

It is the main data structure of NumPy.

```python
import numpy as np

a = np.array([10, 20, 30])

print(a)
print(type(a))
```

**Output**

```text
[10 20 30]
<class 'numpy.ndarray'>
```

##### Q5. What are the different dimensions of NumPy arrays?

| Dimension | Representation | Example shape |
|---|---|---|
| 0D | Scalar | `()` |
| 1D | Vector | `(3,)` |
| 2D | Matrix | `(2, 3)` |
| 3D | Collection of matrices | `(2, 2, 3)` |
| 4D | Collection of 3D arrays | `(32, 224, 224, 3)` |

```python
import numpy as np

a = np.array(10)

b = np.array([1, 2, 3])

c = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

d = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

for x in [a, b, c, d]:
    print(x.ndim, x.shape)
```

**Output**

```text
0 ()
1 (3,)
2 (2, 3)
3 (2, 2, 2)
```

##### Q6. What are `ndim`, `shape`, `size`, `dtype`, `itemsize` and `nbytes`?

Consider the following matrix.

\[
A=
\begin{bmatrix}
1&2&3\\
4&5&6
\end{bmatrix}
\]

```python
import numpy as np

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
], dtype=np.int32)

print(a.ndim)
print(a.shape)
print(a.size)
print(a.dtype)
print(a.itemsize)
print(a.nbytes)
```

**Output**

```text
2
(2, 3)
6
int32
4
24
```

| Attribute | Meaning | Result |
|---|---|---|
| `ndim` | Number of dimensions | 2 |
| `shape` | Length of each dimension | `(2, 3)` |
| `size` | Total number of elements | 6 |
| `dtype` | Element data type | int32 |
| `itemsize` | Bytes per element | 4 |
| `nbytes` | Total element storage in bytes | 24 |

\[
Size=Rows\times Columns
\]

\[
Memory=Size\times Itemsize
\]

##### Q7. What is the shape of different types of datasets and images?

| Data | Shape |
|---|---|
| 100 samples with 5 features | `(100, 5)` |
| 100 target labels | `(100,)` |
| 8 × 8 grayscale image | `(8, 8)` |
| 200 × 200 grayscale face image | `(200, 200)` |
| 224 × 224 RGB image | `(224, 224, 3)` |
| 32 RGB images in channels-last format | `(32, 224, 224, 3)` |
| 100 flattened 8 × 8 images | `(100, 64)` |

In a typical ML dataset:

- Rows represent samples.
- Columns represent features.
- `X` usually represents input features.
- `y` usually represents target values.

##### Q8. Calculate the memory required for a 200 × 200 grayscale image using `uint8`.

`uint8` requires 1 byte per element.

\[
Memory=200\times200\times1
\]

\[
=40,000\ bytes
\]

\[
=\frac{40,000}{1024}=39.0625\ KiB
\]

For a three-channel color image:

\[
200\times200\times3=120,000\ bytes
\]

**Answer**

- Grayscale image = 40,000 bytes.
- Color image = 120,000 bytes.

These values represent raw pixel storage before image compression.

##### Q9. What are important NumPy data types?

| Data type | Storage | Application |
|---|---:|---|
| `int8` | 1 byte | Small signed integers |
| `uint8` | 1 byte | Image pixels from 0 to 255 |
| `int32` | 4 bytes | Integer labels |
| `int64` | 8 bytes | Large integers |
| `float16` | 2 bytes | Reduced-precision computation |
| `float32` | 4 bytes | ML and deep learning |
| `float64` | 8 bytes | Higher-precision calculations |
| `bool` | 1 byte | Boolean masks |

##### Q10. How do you change the data type of a NumPy array?

Use `astype()`.

```python
import numpy as np

a = np.array([1.2, 2.7, 3.9])

b = a.astype(np.int32)

print(b)
print(b.dtype)
```

**Output**

```text
[1 2 3]
int32
```

Conversion from floating-point to integer removes the fractional part.

**Computer vision application**

```python
import numpy as np

pixels = np.array([0, 127, 255], dtype=np.uint8)

normalized = pixels.astype(np.float32) / 255

print(normalized)
```

Approximate output:

```text
[0.         0.49803922 1.        ]
```

---

#### 2. NumPy Array Creation

##### Q11. What are the different methods of creating NumPy arrays?

| Function | Purpose |
|---|---|
| `np.array()` | Create an array from existing data |
| `np.zeros()` | Create an array filled with zeros |
| `np.ones()` | Create an array filled with ones |
| `np.full()` | Fill an array with a specified value |
| `np.arange()` | Generate values using a step |
| `np.linspace()` | Generate evenly spaced values using a count |
| `np.eye()` | Create an identity-like matrix |
| `np.empty()` | Allocate an array without initializing its numeric values |

```python
import numpy as np

print(np.array([1, 2, 3]))

print(np.zeros((2, 3), dtype=int))

print(np.ones((2, 2), dtype=int))

print(np.full((2, 2), 7))

print(np.eye(3, dtype=int))
```

**Output**

```text
[1 2 3]

[[0 0 0]
 [0 0 0]]

[[1 1]
 [1 1]]

[[7 7]
 [7 7]]

[[1 0 0]
 [0 1 0]
 [0 0 1]]
```

By default, `zeros()` and `ones()` generally create floating-point arrays.

##### Q12. What is the difference between `arange()` and `linspace()`?

| `arange()` | `linspace()` |
|---|---|
| Specifies step size | Specifies number of elements |
| Stop value normally excluded | Stop value included by default |
| Useful for regular increments | Useful when exact sample count is required |

```python
import numpy as np

print(np.arange(0, 10, 2))

print(np.linspace(0, 10, 5))
```

**Output**

```text
[0 2 4 6 8]

[ 0.   2.5  5.   7.5 10. ]
```

For `linspace()` with endpoint included:

\[
Step=\frac{Stop-Start}{Number\ of\ elements-1}
\]

\[
=\frac{10-0}{5-1}=2.5
\]

##### Q13. How do you generate random numbers in NumPy?

```python
import numpy as np

rng = np.random.default_rng(42)

print(rng.integers(0, 10, 4))
```

**Output**

```text
[0 7 6 4]
```

Important random functions:

| Function | Purpose |
|---|---|
| `rng.random((2, 3))` | Random floating-point values in [0, 1) |
| `rng.integers(1, 10, 5)` | Five integers from 1 to 9 |
| `rng.normal(0, 1, 5)` | Five normally distributed values |
| `rng.uniform(1, 10, 5)` | Uniformly distributed values |
| `rng.choice([1, 2, 3])` | Random selection |
| `rng.shuffle(a)` | Shuffle an array in place |
| `rng.permutation(a)` | Return a shuffled copy |

Older syntax commonly encountered in assessments:

```python
import numpy as np

np.random.seed(42)

print(np.random.randint(1, 10, 5))
```

##### Q14. What is a random seed? Why is it important in Machine Learning?

A random seed initializes a pseudorandom number generator.

Using the same seed with the same generator and operations allows results to be reproduced.

```python
import numpy as np

a = np.random.default_rng(42)
b = np.random.default_rng(42)

print(a.integers(0, 10, 4))
print(b.integers(0, 10, 4))
```

**Output**

```text
[0 7 6 4]
[0 7 6 4]
```

**Applications**

- Reproducing train-test splits.
- Initializing model parameters.
- Selecting initial K-Means centroids.
- Comparing different algorithms fairly.
- Debugging experiments.

**Important MCQ:** The number 42 has no special mathematical advantage. Any suitable fixed seed can be used.

---

#### 3. NumPy Indexing and Slicing

##### Q15. How does indexing work in NumPy?

```python
import numpy as np

a = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(a[0, 0])
print(a[1, 2])
print(a[-1, -1])
print(a[1])
print(a[:, 1])
```

**Output**

```text
10
60
90
[40 50 60]
[20 50 80]
```

| Expression | Meaning |
|---|---|
| `a[i, j]` | Element at row i and column j |
| `a[i]` | Complete row i |
| `a[:, j]` | Complete column j |
| `a[-1]` | Last row |
| `a[:, -1]` | Last column |
| `a[:2,:2]` | First two rows and columns |

##### Q16. Predict the output of the following slicing operations.

```python
import numpy as np

a = np.arange(1, 10).reshape(3, 3)

print(a)

print(a[:2, 1:])

print(a[::2, ::2])

print(a[::-1, :])
```

**Output**

```text
[[1 2 3]
 [4 5 6]
 [7 8 9]]

[[2 3]
 [5 6]]

[[1 3]
 [7 9]]

[[7 8 9]
 [4 5 6]
 [1 2 3]]
```

- `:2` selects the first two rows.
- `1:` selects columns starting from index 1.
- `::2` selects alternate elements.
- `[::-1,:]` reverses the row order.

##### Q17. What is the difference between `a[:, 1]` and `a[:, 1:2]`?

**Very important shape-related question.**

```python
import numpy as np

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(a[:, 1])
print(a[:, 1].shape)

print(a[:, 1:2])
print(a[:, 1:2].shape)
```

**Output**

```text
[2 5]
(2,)

[[2]
 [5]]
(2, 1)
```

| Operation | Result |
|---|---|
| `a[:, 1]` | One-dimensional array |
| `a[:, 1:2]` | Two-dimensional column matrix |
| `a[:,[1]]` | Two-dimensional column matrix |

This is important because many Scikit-learn estimators expect input features in two-dimensional format.

##### Q18. What is boolean indexing?

Boolean indexing selects elements satisfying a condition.

```python
import numpy as np

a = np.array([10, 20, 30, 40, 50])

print(a > 25)

print(a[a > 25])
```

**Output**

```text
[False False  True  True  True]
[30 40 50]
```

The comparison creates a Boolean mask. NumPy selects elements corresponding to `True`.

##### Q19. Write a program to select all even numbers greater than 5.

```python
import numpy as np

a = np.arange(1, 11)

result = a[(a > 5) & (a % 2 == 0)]

print(result)
```

**Output**

```text
[ 6  8 10]
```

Important operators for array conditions:

| Operator | Meaning |
|---|---|
| `&` | Element-wise AND |
| `\|` | Element-wise OR |
| `~` | Element-wise NOT for Boolean arrays |

Always place individual comparison conditions inside parentheses.

**Complexity:** O(n) time and O(n) worst-case additional space.

##### Q20. What is fancy indexing?

Fancy indexing uses lists or arrays of indices to select specific elements.

```python
import numpy as np

a = np.array([10, 20, 30, 40, 50])

print(a[[0, 2, 4]])
```

**Output**

```text
[10 30 50]
```

Two-dimensional example:

```python
import numpy as np

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(a[[0, 1], [2, 0]])
```

**Output**

```text
[3 4]
```

The selected positions are `(0, 2)` and `(1, 0)`.

##### Q21. How is NumPy slicing used in face recognition?

An image can be represented as a NumPy array.

Suppose the face detector returns a bounding box containing:

- `x` — Horizontal starting position.
- `y` — Vertical starting position.
- `w` — Width.
- `h` — Height.

The face region can be extracted using:

```python
import numpy as np

image = np.zeros((480, 640), dtype=np.uint8)

x, y, w, h = 100, 50, 200, 150

face = image[y:y+h, x:x+w]

print(face.shape)
```

**Output**

```text
(150, 200)
```

The row coordinate comes first, followed by the column coordinate.

This is the same slicing principle used when extracting detected faces in your OpenCV project.

---

#### 4. Reshaping, Flattening and Transpose

##### Q22. What is `reshape()`?

`reshape()` changes the dimensions of an array while preserving its total number of elements.

```python
import numpy as np

a = np.arange(1, 7)

b = a.reshape(2, 3)

print(a)
print(b)
```

**Output**

```text
[1 2 3 4 5 6]

[[1 2 3]
 [4 5 6]]
```

The original array has six elements.

Valid shapes include:

- `(2, 3)`
- `(3, 2)`
- `(6, 1)`
- `(1, 6)`

Invalid shape: `(2, 4)` because it requires eight elements.

##### Q23. What does `-1` mean in `reshape()`?

NumPy automatically calculates the missing dimension.

```python
import numpy as np

a = np.arange(12)

print(a.reshape(3, -1))
print(a.reshape(-1, 2).shape)
print(a.reshape(-1, 1).shape)
```

**Output**

```text
[[ 0  1  2  3]
 [ 4  5  6  7]
 [ 8  9 10 11]]

(6, 2)
(12, 1)
```

For `reshape(3, -1)`:

\[
Unknown\ dimension=\frac{12}{3}=4
\]

Only one dimension can be inferred using `-1`.

##### Q24. What is the difference between `reshape(-1, 1)` and `reshape(1, -1)`?

```python
import numpy as np

a = np.array([10, 20, 30])

print(a.reshape(-1, 1))

print(a.reshape(1, -1))
```

**Output**

```text
[[10]
 [20]
 [30]]

[[10 20 30]]
```

| Operation | Shape | ML interpretation |
|---|---|---|
| `reshape(-1, 1)` | `(3, 1)` | Three samples with one feature |
| `reshape(1, -1)` | `(1, 3)` | One sample with three features |

**Interview scenario**

If you have 100 house areas and want to predict prices using only area as the input feature, use `reshape(-1, 1)`.

##### Q25. What is the difference between `flatten()` and `ravel()`?

Both convert multidimensional arrays into one-dimensional arrays.

| `flatten()` | `ravel()` |
|---|---|
| Always returns a copy | Returns a view whenever possible |
| Original remains unaffected by modifying the result | Original may change |
| Generally requires additional memory | Can be more memory efficient |

```python
import numpy as np

a = np.array([
    [1, 2],
    [3, 4]
])

b = a.flatten()
c = a.ravel()

b[0] = 100
c[1] = 200

print(a)
print(b)
print(c)
```

**Output**

```text
[[  1 200]
 [  3   4]]

[100   2   3   4]

[  1 200   3   4]
```

Here, `ravel()` shares memory with the original array.

##### Q26. What is the transpose of a matrix?

Transpose converts rows into columns and columns into rows.

```python
import numpy as np

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(a.T)
print(a.T.shape)
```

**Output**

```text
[[1 4]
 [2 5]
 [3 6]]

(3, 2)
```

Equivalent operation:

```python
np.transpose(a)
```

**Important trap**

```python
import numpy as np

a = np.array([1, 2, 3])

print(a.shape)
print(a.T.shape)
```

Output:

```text
(3,)
(3,)
```

Transposing a one-dimensional array does not convert it into a column matrix.

Use `a.reshape(-1, 1)` for that purpose.

##### Q27. Convert 100 grayscale images of size 8 × 8 into a machine learning feature matrix.

Each image contains:

\[
8\times8=64\ features
\]

For 100 images, the required shape is `(100, 64)`.

```python
import numpy as np

images = np.zeros((100, 8, 8))

X = images.reshape(100, -1)

print(images.shape)
print(X.shape)
```

**Output**

```text
(100, 8, 8)
(100, 64)
```

This is the same concept used when representing handwritten digits for KNN classification.

---

#### 5. Vectorization and Broadcasting

##### Q28. What is vectorization?

Vectorization means performing operations on complete arrays using NumPy operations without explicitly writing Python loops.

Traditional approach:

```python
nums = [1, 2, 3, 4]

result = []

for x in nums:
    result.append(x ** 2)

print(result)
```

Vectorized approach:

```python
import numpy as np

a = np.array([1, 2, 3, 4])

print(a ** 2)
```

**Output**

```text
[ 1  4  9 16]
```

Advantages:

- Faster numerical computation for large arrays.
- Shorter code.
- More readable mathematical expressions.
- Useful for large datasets and matrix operations.

Both approaches require O(n) arithmetic operations, but vectorization generally has lower execution overhead.

##### Q29. What is broadcasting?

**Broadcasting** allows NumPy to perform operations between arrays having different but compatible shapes.

Example:

```python
import numpy as np

a = np.array([1, 2, 3])

print(a + 10)
```

**Output**

```text
[11 12 13]
```

Conceptually:

\[
[1,2,3]+[10,10,10]=[11,12,13]
\]

NumPy can perform this operation without physically creating the complete repeated array.

##### Q30. What are the rules of broadcasting?

NumPy compares dimensions from **right to left**.

Two dimensions are compatible when:

- Both dimensions are equal.
- One of the dimensions is 1.
- A missing leading dimension is treated as 1.

| Shape A | Shape B | Compatible? | Output shape |
|---|---|---|---|
| `(3, 4)` | `(4,)` | Yes | `(3, 4)` |
| `(3, 4)` | `(3, 1)` | Yes | `(3, 4)` |
| `(3, 4)` | `(3,)` | No | Error |
| `(3, 1)` | `(1, 4)` | Yes | `(3, 4)` |
| `(2, 3)` | `(2, 3)` | Yes | `(2, 3)` |
| `(2, 3)` | `(2, 2)` | No | Error |
| `(5, 1, 4)` | `(3, 1)` | Yes | `(5, 3, 4)` |

##### Q31. Predict the output of broadcasting a row vector.

```python
import numpy as np

a = np.array([
    [1, 2],
    [3, 4],
    [5, 6]
])

b = np.array([10, 20])

print(a + b)
```

**Output**

```text
[[11 22]
 [13 24]
 [15 26]]
```

Working:

\[
\begin{bmatrix}
1&2\\
3&4\\
5&6
\end{bmatrix}
+
\begin{bmatrix}
10&20\\
10&20\\
10&20
\end{bmatrix}
=
\begin{bmatrix}
11&22\\
13&24\\
15&26
\end{bmatrix}
\]

The same vector is applied to every row.

##### Q32. Predict the output of broadcasting a column vector.

```python
import numpy as np

a = np.array([
    [1, 2],
    [3, 4],
    [5, 6]
])

b = np.array([
    [10],
    [20],
    [30]
])

print(a + b)
```

**Output**

```text
[[11 12]
 [23 24]
 [35 36]]
```

Each row receives its corresponding value.

##### Q33. Identify and correct the broadcasting error.

```python
import numpy as np

a = np.ones((3, 4))
b = np.array([1, 2, 3])

print(a + b)
```

**Error:** `ValueError`

The shapes `(3, 4)` and `(3,)` are incompatible because the rightmost dimensions are 4 and 3.

Correct code:

```python
import numpy as np

a = np.ones((3, 4))

b = np.array([1, 2, 3]).reshape(3, 1)

print(a + b)
```

**Output**

```text
[[2. 2. 2. 2.]
 [3. 3. 3. 3.]
 [4. 4. 4. 4.]]
```

##### Q34. What is the difference between vectorization and broadcasting?

| Vectorization | Broadcasting |
|---|---|
| Performs operations on complete arrays | Handles compatible arrays of different shapes |
| Reduces explicit Python loops | Avoids manually repeating values |
| Example `a ** 2` | Example `a + 10` |
| Focuses on efficient computation | Focuses on shape compatibility |

---

#### 6. NumPy Arithmetic and Matrix Operations

##### Q35. What is element-wise arithmetic?

NumPy performs arithmetic operations between corresponding elements.

```python
import numpy as np

a = np.array([10, 20, 30])
b = np.array([2, 4, 5])

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a ** 2)
```

**Output**

```text
[12 24 35]
[ 8 16 25]
[ 20  80 150]
[5. 5. 6.]
[100 400 900]
```

##### Q36. What is the difference between element-wise multiplication and matrix multiplication?

Consider:

\[
A=
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
\quad
B=
\begin{bmatrix}
5&6\\
7&8
\end{bmatrix}
\]

**Element-wise multiplication**

\[
A*B=
\begin{bmatrix}
1\times5&2\times6\\
3\times7&4\times8
\end{bmatrix}
\]

\[
=
\begin{bmatrix}
5&12\\
21&32
\end{bmatrix}
\]

**Matrix multiplication**

\[
AB=
\begin{bmatrix}
1(5)+2(7)&1(6)+2(8)\\
3(5)+4(7)&3(6)+4(8)
\end{bmatrix}
\]

\[
=
\begin{bmatrix}
19&22\\
43&50
\end{bmatrix}
\]

```python
import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(A * B)
print(A @ B)
```

**Output**

```text
[[ 5 12]
 [21 32]]

[[19 22]
 [43 50]]
```

##### Q37. What is the difference between `dot()`, `matmul()` and `@`?

| Operation | Purpose |
|---|---|
| `A * B` | Element-wise multiplication |
| `np.dot(A, B)` | Vector dot product or matrix product for 2D inputs |
| `np.matmul(A, B)` | Matrix multiplication, including batched matrices |
| `A @ B` | Convenient mathematical syntax for matrix multiplication |

For two-dimensional arrays, `dot()`, `matmul()` and `@` produce the same matrix product.

For higher-dimensional arrays, `dot()` and `matmul()` can behave differently.

##### Q38. Calculate the dot product of two vectors.

Given:

\[
A=[1,2,3]
\]

\[
B=[4,5,6]
\]

Formula:

\[
A\cdot B=\sum_{i=1}^{n}A_iB_i
\]

Calculation:

\[
=(1\times4)+(2\times5)+(3\times6)
\]

\[
=4+10+18=32
\]

```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(np.dot(a, b))
print(a @ b)
```

**Output**

```text
32
32
```

**Applications**

- Neural network weighted sums.
- Linear regression predictions.
- Cosine similarity.
- Feature similarity calculations.

**Complexity:** O(n) time for two vectors of length n.

##### Q39. What is the rule for finding the output shape of matrix multiplication?

If:

\[
A=(m,n)
\]

\[
B=(n,p)
\]

Then:

\[
AB=(m,p)
\]

The inner dimensions must match. The outer dimensions form the output shape.

| Matrix A | Matrix B | Output |
|---|---|---|
| `(2, 3)` | `(3, 4)` | `(2, 4)` |
| `(5, 2)` | `(2, 1)` | `(5, 1)` |
| `(100, 10)` | `(10, 5)` | `(100, 5)` |
| `(3, 4)` | `(3, 2)` | Error |
| `(4, 3)` | `(3, 4)` | `(4, 4)` |
| `(3,)` | `(3,)` | Scalar |

##### Q40. Calculate the output of a simple ML prediction using NumPy.

Suppose:

\[
X=
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
\]

\[
W=
\begin{bmatrix}
2\\
3
\end{bmatrix}
\]

Bias \(b=1\).

Prediction formula:

\[
Y=XW+b
\]

First prediction:

\[
1(2)+2(3)+1=9
\]

Second prediction:

\[
3(2)+4(3)+1=19
\]

```python
import numpy as np

X = np.array([[1, 2], [3, 4]])

W = np.array([2, 3])

b = 1

Y = X @ W + b

print(Y)
```

**Output**

```text
[ 9 19]
```

This demonstrates matrix multiplication followed by broadcasting of the bias value.

---

#### 7. NumPy Statistical Functions and Axis

##### Q41. What are the important statistical functions in NumPy?

```python
import numpy as np

a = np.array([2, 4, 6, 8])

print(np.sum(a))
print(np.mean(a))
print(np.median(a))
print(np.var(a))
print(np.std(a))
print(np.min(a))
print(np.max(a))
print(np.argmin(a))
print(np.argmax(a))
```

**Output**

```text
20
5.0
5.0
5.0
2.23606797749979
2
8
0
3
```

| Function | Purpose |
|---|---|
| `sum()` | Sum of elements |
| `mean()` | Arithmetic average |
| `median()` | Middle value |
| `var()` | Variance |
| `std()` | Standard deviation |
| `min()` | Minimum value |
| `max()` | Maximum value |
| `argmin()` | Index of minimum value |
| `argmax()` | Index of maximum value |
| `percentile()` | Specified percentile |

##### Q42. What is the difference between `max()` and `argmax()`?

```python
import numpy as np

a = np.array([10, 50, 30, 20])

print(np.max(a))
print(np.argmax(a))
```

**Output**

```text
50
1
```

- `max()` returns the maximum value.
- `argmax()` returns the index of the maximum value.

If multiple values are tied for the maximum, `argmax()` returns the first occurrence.

##### Q43. How is `argmax()` used in classification?

Suppose a model predicts the following class probabilities.

| Class | Probability |
|---|---:|
| Cat | 0.10 |
| Dog | 0.70 |
| Horse | 0.20 |

```python
import numpy as np

classes = ["Cat", "Dog", "Horse"]

probabilities = np.array([0.10, 0.70, 0.20])

index = np.argmax(probabilities)

print(index)
print(classes[index])
```

**Output**

```text
1
Dog
```

The predicted class is Dog because it has the highest probability.

##### Q44. What is `axis` in NumPy?

**One of the most important NumPy assessment topics.**

Axis specifies the dimension along which an operation is performed.

For a two-dimensional array:

| Axis | Operation | Result |
|---|---|---|
| `axis=0` | Reduce across rows | One result per column |
| `axis=1` | Reduce across columns | One result per row |
| `axis=None` | Reduce across all elements | Single result |

Consider:

| | Column 0 | Column 1 | Column 2 | Row sum, axis 1 |
|---|---:|---:|---:|---:|
| Row 0 | 1 | 2 | 3 | **6** |
| Row 1 | 4 | 5 | 6 | **15** |
| Column sum, axis 0 | **5** | **7** | **9** | **21** |

```python
import numpy as np

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(np.sum(a))

print(np.sum(a, axis=0))

print(np.sum(a, axis=1))
```

**Output**

```text
21
[5 7 9]
[ 6 15]
```

**Easy memory trick**

- `axis=0` gives column-wise results.
- `axis=1` gives row-wise results.

##### Q45. Predict the output of axis-based mean calculations.

```python
import numpy as np

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(a.mean())
print(a.mean(axis=0))
print(a.mean(axis=1))
```

**Output**

```text
3.5
[2.5 3.5 4.5]
[2. 5.]
```

Column-wise means:

\[
\frac{1+4}{2}=2.5
\]

\[
\frac{2+5}{2}=3.5
\]

\[
\frac{3+6}{2}=4.5
\]

Row-wise means:

\[
\frac{1+2+3}{3}=2
\]

\[
\frac{4+5+6}{3}=5
\]

##### Q46. What is the purpose of `keepdims=True`?

It preserves the reduced dimension with size 1.

```python
import numpy as np

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(a.sum(axis=1))

print(a.sum(axis=1, keepdims=True))
```

**Output**

```text
[ 6 15]

[[ 6]
 [15]]
```

| Operation | Output shape |
|---|---|
| `a.sum(axis=1)` | `(2,)` |
| `a.sum(axis=1, keepdims=True)` | `(2, 1)` |

This is useful when the calculated values need to be broadcast back against the original array.

##### Q47. Predict the output of `argmax()` with different axes.

```python
import numpy as np

a = np.array([
    [1, 8, 3],
    [7, 2, 9]
])

print(np.argmax(a))

print(np.argmax(a, axis=0))

print(np.argmax(a, axis=1))
```

**Output**

```text
5
[1 0 1]
[1 2]
```

Explanation:

- Without axis, NumPy returns the position of 9 in the flattened array.
- `axis=0` returns the row index of the maximum in each column.
- `axis=1` returns the column index of the maximum in each row.

##### Q48. What is the difference between population and sample standard deviation in NumPy?

Population standard deviation:

\[
\sigma=\sqrt{\frac{\sum(x_i-\mu)^2}{n}}
\]

Sample standard deviation:

\[
s=\sqrt{\frac{\sum(x_i-\bar{x})^2}{n-1}}
\]

```python
import numpy as np

a = np.array([2, 4, 6, 8])

print(np.std(a))
print(np.std(a, ddof=1))
```

**Output**

```text
2.23606797749979
2.581988897471611
```

- `ddof=0` divides by n.
- `ddof=1` divides by n − 1.

**Important MCQ:** NumPy's `std()` uses `ddof=0` by default, while Pandas Series `std()` uses `ddof=1`.

---

#### 8. Array Joining, Splitting, Sorting and Missing Values

##### Q49. What is the difference between `concatenate()` and `stack()`?

- `concatenate()` joins arrays along an existing axis.
- `stack()` creates a new axis.

```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(np.concatenate((a, b)))

print(np.stack((a, b)))

print(np.stack((a, b), axis=1))
```

**Output**

```text
[1 2 3 4 5 6]

[[1 2 3]
 [4 5 6]]

[[1 4]
 [2 5]
 [3 6]]
```

| Operation | Output shape |
|---|---|
| `concatenate((a,b))` | `(6,)` |
| `stack((a,b))` | `(2, 3)` |
| `stack((a,b), axis=1)` | `(3, 2)` |

##### Q50. What are `vstack()` and `hstack()`?

```python
import numpy as np

a = np.array([[1, 2]])
b = np.array([[3, 4]])

print(np.vstack((a, b)))

print(np.hstack((a, b)))
```

**Output**

```text
[[1 2]
 [3 4]]

[[1 2 3 4]]
```

For 2D arrays:

- `vstack()` joins vertically by adding rows.
- `hstack()` joins horizontally by adding columns.

##### Q51. What is the difference between `split()` and `array_split()`?

```python
import numpy as np

a = np.arange(6)

print(np.split(a, 3))
```

**Output**

```text
[array([0, 1]), array([2, 3]), array([4, 5])]
```

When given a number of sections, `split()` requires equal division.

```python
import numpy as np

a = np.arange(7)

print(np.array_split(a, 3))
```

**Output**

```text
[array([0, 1, 2]), array([3, 4]), array([5, 6])]
```

`array_split()` supports unequal-sized sections.

##### Q52. How do you find unique elements and their frequencies?

```python
import numpy as np

a = np.array([4, 2, 4, 8, 2])

values, counts = np.unique(a, return_counts=True)

print(values)
print(counts)
```

**Output**

```text
[2 4 8]
[2 2 1]
```

**ML application:** Checking the number of samples belonging to each class.

##### Q53. What is `np.where()`?

`np.where()` selects values according to a condition or returns the positions satisfying a condition.

```python
import numpy as np

a = np.array([4, 2, 4, 8, 2])

print(np.where(a >= 4, 1, 0))

print(np.where(a >= 4)[0])
```

**Output**

```text
[1 0 1 1 0]

[0 2 3]
```

Syntax:

```python
np.where(condition, value_if_true, value_if_false)
```

**Application:** Converting model probabilities into binary predictions.

```python
import numpy as np

p = np.array([0.2, 0.8, 0.6, 0.3])

predictions = np.where(p >= 0.5, 1, 0)

print(predictions)
```

Output:

```text
[0 1 1 0]
```

##### Q54. What is the difference between `sort()` and `argsort()`?

```python
import numpy as np

a = np.array([40, 10, 30, 20])

print(np.sort(a))

print(np.argsort(a))
```

**Output**

```text
[10 20 30 40]
[1 3 2 0]
```

- `np.sort()` returns sorted values.
- `np.argsort()` returns the indices that would sort the array.
- `a.sort()` sorts the original array in place.

**KNN application:** `argsort()` can help identify the nearest data points.

##### Q55. Write a program to find the three nearest neighbours using distances.

```python
import numpy as np

distances = np.array([5.2, 1.5, 3.1, 0.8, 2.4])

indices = np.argsort(distances)[:3]

print(indices)
print(distances[indices])
```

**Output**

```text
[3 1 4]
[0.8 1.5 2.4]
```

The three smallest distances belong to indices 3, 1 and 4.

**Complexity:** Full sorting generally requires O(n log n) time.

##### Q56. What are NaN and infinity in NumPy?

- `NaN` means Not a Number.
- `np.inf` represents positive infinity.
- `-np.inf` represents negative infinity.

```python
import numpy as np

a = np.array([1, np.nan, np.inf, -np.inf, 5])

print(np.isnan(a))

print(np.isinf(a))

print(np.isfinite(a))
```

**Output**

```text
[False  True False False False]

[False False  True  True False]

[ True False False False  True]
```

##### Q57. How do you calculate statistics while ignoring NaN values?

```python
import numpy as np

a = np.array([10, 20, np.nan, 30])

print(np.mean(a))
print(np.nanmean(a))
print(np.nanmedian(a))
print(np.nansum(a))
```

**Output**

```text
nan
20.0
20.0
60.0
```

Important functions:

- `np.nanmean()`
- `np.nanmedian()`
- `np.nansum()`
- `np.nanstd()`
- `np.nanmin()`
- `np.nanmax()`

These functions ignore NaN values. Infinite values should be handled separately when they represent invalid observations.

##### Q58. Write a program to replace NaN and infinite values with the median.

```python
import numpy as np

a = np.array([
    10, np.inf, np.nan, 30, -np.inf
])

a[~np.isfinite(a)] = np.nan

median = np.nanmedian(a)

a = np.where(np.isnan(a), median, a)

print(a)
```

**Output**

```text
[10. 20. 20. 30. 20.]
```

Working:

1. Replace non-finite values with NaN.
2. Calculate the median of valid values.
3. Replace NaN values with the calculated median.

\[
Median=\frac{10+30}{2}=20
\]

This assumes that at least one valid numerical observation exists.

##### Q59. What is the difference between a view and a copy?

| View | Copy |
|---|---|
| Shares underlying data with the original array | Has independent data |
| Modification may affect the original | Modification does not affect the original |
| Generally requires less additional memory | Requires additional memory |

```python
import numpy as np

a = np.array([10, 20, 30, 40])

b = a[1:3]
c = a[1:3].copy()

b[0] = 100
c[1] = 200

print(a)
print(b)
print(c)
```

**Output**

```text
[ 10 100  30  40]
[100  30]
[ 20 200]
```

Important rules for NumPy arrays:

- Basic slicing generally returns a view.
- Fancy indexing returns a copy.
- Boolean indexing returns a copy when retrieving values.
- `copy()` explicitly creates an independent copy.
- `reshape()` returns a view whenever possible.

---

#### 9. Solved NumPy Programming Questions

##### Q60. Write a program to perform feature-wise Min-Max normalization.

Formula:

\[
X'=\frac{X-X_{\min}}{X_{\max}-X_{\min}}
\]

```python
import numpy as np

X = np.array([
    [10, 100],
    [20, 200],
    [30, 300]
], dtype=float)

minimum = X.min(axis=0)
maximum = X.max(axis=0)

difference = maximum - minimum

difference[difference == 0] = 1

normalized = (X - minimum) / difference

print(normalized)
```

**Output**

```text
[[0.  0. ]
 [0.5 0.5]
 [1.  1. ]]
```

`axis=0` calculates separate minimum and maximum values for each feature.

Replacing a zero denominator with 1 prevents division by zero for constant features.

**Complexity:** O(mn) time for m samples and n features.

##### Q61. Write a program to standardize every feature of a dataset.

Formula:

\[
Z=\frac{X-\mu}{\sigma}
\]

```python
import numpy as np

X = np.array([
    [10, 100],
    [20, 200],
    [30, 300]
], dtype=float)

mean = X.mean(axis=0)

std = X.std(axis=0)

std[std == 0] = 1

Z = (X - mean) / std

print(np.round(Z, 2))
```

**Output**

```text
[[-1.22 -1.22]
 [ 0.    0.  ]
 [ 1.22  1.22]]
```

Each nonconstant feature is transformed to have approximately zero mean and unit population standard deviation.

In predictive ML, calculate the mean and standard deviation using training data only.

##### Q62. Write a program to calculate Euclidean distance using NumPy.

Given:

\[
A=(1,2),\quad B=(4,6)
\]

\[
d=\sqrt{(4-1)^2+(6-2)^2}
\]

\[
=\sqrt{9+16}=5
\]

```python
import numpy as np

a = np.array([1, 2])
b = np.array([4, 6])

distance = np.sqrt(np.sum((a - b) ** 2))

print(distance)
print(np.linalg.norm(a - b))
```

**Output**

```text
5.0
5.0
```

`np.linalg.norm()` calculates the Euclidean norm by default for a one-dimensional vector.

##### Q63. Write a program to find the nearest point to a given query point without loops.

```python
import numpy as np

X = np.array([
    [1, 2],
    [3, 4],
    [6, 8]
])

query = np.array([2, 2])

distances = np.linalg.norm(X - query, axis=1)

nearest = np.argmin(distances)

print(np.round(distances, 2))
print(nearest)
print(X[nearest])
```

**Output**

```text
[1.   2.24 7.21]
0
[1 2]
```

Working:

- Broadcasting subtracts the query from every point.
- `axis=1` calculates one distance per sample.
- `argmin()` identifies the smallest distance.

This is a fundamental operation of nearest-neighbour algorithms.

##### Q64. Write a program to calculate Mean Squared Error using NumPy.

Formula:

\[
MSE=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2
\]

```python
import numpy as np

actual = np.array([3, 5, 7])

predicted = np.array([2, 5, 9])

mse = np.mean((actual - predicted) ** 2)

print(round(mse, 2))
```

**Calculation**

\[
MSE=\frac{(3-2)^2+(5-5)^2+(7-9)^2}{3}
\]

\[
=\frac{1+0+4}{3}
\]

\[
=1.67
\]

**Output**

```text
1.67
```

##### Q65. Write a program to calculate classification accuracy using NumPy.

```python
import numpy as np

actual = np.array([1, 0, 1, 1, 0])

predicted = np.array([1, 0, 0, 1, 0])

accuracy = np.mean(actual == predicted)

print(accuracy * 100)
```

**Output**

```text
80.0
```

The comparison produces:

```text
[True True False True True]
```

\[
Accuracy=\frac{4}{5}\times100=80\%
\]

##### Q66. Write a program to convert a grayscale image into a binary image.

Pixels greater than 127 should become 255. Remaining pixels should become 0.

```python
import numpy as np

image = np.array([
    [20, 150, 200],
    [100, 180, 50]
], dtype=np.uint8)

binary = np.where(image > 127, 255, 0)

binary = binary.astype(np.uint8)

print(binary)
```

**Output**

```text
[[  0 255 255]
 [  0 255   0]]
```

This operation is called **binary thresholding**.

It is useful in image segmentation, document processing and object extraction.

##### Q67. Write a program to calculate the average of each channel of a color image.

```python
import numpy as np

image = np.array([
    [[10, 20, 30], [40, 50, 60]],
    [[70, 80, 90], [100, 110, 120]]
])

average = image.mean(axis=(0, 1))

print(average)
```

**Output**

```text
[55. 65. 75.]
```

The image shape is `(2, 2, 3)`.

- Axis 0 represents height.
- Axis 1 represents width.
- Axis 2 represents channels.

Reducing axes 0 and 1 leaves one average for each channel.

---

### 10. Pandas Fundamentals

##### Q68. What is Pandas? Why is it used in Machine Learning?

Pandas is a Python library used for data manipulation and analysis.

It provides two primary data structures:

- Series.
- DataFrame.

Important applications:

- Reading CSV and Excel files.
- Handling missing values.
- Removing duplicate records.
- Filtering and sorting data.
- Performing statistical analysis.
- Grouping and aggregating records.
- Encoding categorical values.
- Preparing datasets for machine learning.

```python
import pandas as pd
```

##### Q69. What is the difference between NumPy and Pandas?

| NumPy | Pandas |
|---|---|
| Numerical computing | Data analysis and manipulation |
| Main structure is ndarray | Main structures are Series and DataFrame |
| Generally homogeneous data | Different columns can have different types |
| Primarily position-based operations | Label-based and position-based operations |
| Matrix calculations | Tabular data processing |
| Useful for mathematical operations | Useful for data preprocessing |

##### Q70. What is a Pandas Series?

A Series is a one-dimensional labeled collection of values.

```python
import pandas as pd

s = pd.Series(
    [85, 90, 75],
    index=["A", "B", "C"]
)

print(s)
print(s["B"])
```

**Output**

```text
A    85
B    90
C    75
dtype: int64

90
```

A Series contains values, an index and a data type.

##### Q71. What is a DataFrame?

A DataFrame is a two-dimensional labeled table containing rows and columns.

```python
import pandas as pd

df = pd.DataFrame({
    "Name": ["Amit", "Raj", "Jay"],
    "Age": [20, 21, 19],
    "Marks": [85, 90, 75]
})

print(df)
```

**Output**

| Index | Name | Age | Marks |
|---:|---|---:|---:|
| 0 | Amit | 20 | 85 |
| 1 | Raj | 21 | 90 |
| 2 | Jay | 19 | 75 |

Each ordinary column of a DataFrame can be retrieved as a Series.

##### Q72. What is the difference between a Series and a DataFrame?

| Series | DataFrame |
|---|---|
| One-dimensional | Two-dimensional |
| Single sequence of values | Multiple columns |
| Has an index | Has index and column labels |
| Shape `(n,)` | Shape `(n, m)` |
| Example `df["Age"]` | Example `df[["Age"]]` |

##### Q73. How do you create a DataFrame using different methods?

**Using a dictionary**

```python
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B"],
    "Marks": [80, 90]
})

print(df)
```

**Using a list of lists**

```python
import pandas as pd

data = [
    ["A", 80],
    ["B", 90]
]

df = pd.DataFrame(data, columns=["Name", "Marks"])

print(df)
```

**Using a list of dictionaries**

```python
import pandas as pd

data = [
    {"Name": "A", "Marks": 80},
    {"Name": "B", "Marks": 90}
]

df = pd.DataFrame(data)

print(df)
```

All three examples produce:

| Name | Marks |
|---|---:|
| A | 80 |
| B | 90 |

##### Q74. How do you read a CSV file using Pandas?

```python
import pandas as pd

df = pd.read_csv("students.csv")

print(df.head())
```

A self-contained example:

```python
import pandas as pd
from io import StringIO

data = StringIO("""Name,Age,Marks
Amit,20,85
Raj,21,90
Jay,19,75""")

df = pd.read_csv(data)

print(df)
```

Important parameters:

| Parameter | Purpose |
|---|---|
| `sep` | Specify separator |
| `header` | Specify header row |
| `names` | Provide column names |
| `usecols` | Read selected columns |
| `nrows` | Read a limited number of rows |
| `index_col` | Select an index column |
| `na_values` | Define additional missing-value markers |
| `dtype` | Specify column data types |
| `parse_dates` | Parse date columns |

Example:

```python
pd.read_csv(
    "students.csv",
    usecols=["Age", "Marks"],
    na_values=["?", "Unknown"]
)
```

---

#### 11. Exploring and Selecting Data

##### Q75. What are the important functions for exploring a DataFrame?

| Function | Purpose |
|---|---|
| `df.head()` | First five rows by default |
| `df.tail()` | Last five rows by default |
| `df.shape` | Number of rows and columns |
| `df.size` | Total number of cells |
| `df.ndim` | Number of dimensions |
| `df.columns` | Column names |
| `df.index` | Row labels |
| `df.dtypes` | Data type of each column |
| `df.info()` | Structure, non-null counts and memory details |
| `df.describe()` | Summary statistics |
| `df.sample()` | Randomly selected rows |
| `df.nunique()` | Number of unique nonmissing values |

```python
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Age": [20, 21, 22],
    "Marks": [70, 80, 90]
})

print(df.shape)
print(df.size)
print(df.ndim)
print(df.columns.tolist())
print(df.head(2))
```

**Output**

```text
(3, 3)
9
2
['Name', 'Age', 'Marks']

  Name  Age  Marks
0    A   20     70
1    B   21     80
```

##### Q76. What is the difference between `info()` and `describe()`?

| `info()` | `describe()` |
|---|---|
| Provides structural information | Provides statistical information |
| Shows data types | Shows mean and standard deviation |
| Shows non-null counts | Shows minimum and maximum |
| Shows memory usage | Shows quartiles |
| Useful for detecting data quality problems | Useful for understanding distributions |

```python
import pandas as pd

df = pd.DataFrame({
    "Marks": [10, 20, 30, 40, 50]
})

print(df.describe())
```

Approximate output:

| Statistic | Marks |
|---|---:|
| count | 5 |
| mean | 30 |
| std | 15.81 |
| min | 10 |
| 25% | 20 |
| 50% | 30 |
| 75% | 40 |
| max | 50 |

`df.describe(include="all")` also includes descriptive information for non-numerical columns.

##### Q77. How do you select a single column and multiple columns?

```python
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Age": [20, 21, 22],
    "Marks": [70, 80, 90]
})

print(df["Age"])

print(df[["Age", "Marks"]])
```

**Output**

```text
0    20
1    21
2    22
Name: Age, dtype: int64

   Age  Marks
0   20     70
1   21     80
2   22     90
```

##### Q78. What is the difference between `df["Age"]` and `df[["Age"]]`?

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [20, 21, 22]
})

print(df["Age"].shape)

print(df[["Age"]].shape)
```

**Output**

```text
(3,)
(3, 1)
```

- Single brackets with one column name return a Series.
- A list of column names returns a DataFrame, even when the list contains one column.

**ML application**

```python
X = df[["Age"]]
```

This maintains the two-dimensional structure required by many ML estimators.

##### Q79. What is the difference between `loc` and `iloc`?

**Extremely important Pandas interview question.**

| `loc` | `iloc` |
|---|---|
| Label-based selection | Integer-position-based selection |
| Uses row and column labels | Uses numerical positions |
| Label slice includes the ending label when present | Position slice excludes the ending position |
| Supports Boolean masks | Supports positional Boolean arrays |

Consider:

| Index | Name | Marks |
|---:|---|---:|
| 10 | A | 70 |
| 20 | B | 90 |
| 30 | C | 80 |
| 40 | D | 60 |

```python
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B", "C", "D"],
    "Marks": [70, 90, 80, 60]
}, index=[10, 20, 30, 40])

print(df.loc[20, "Marks"])

print(df.iloc[1, 1])

print(df.loc[10:30, "Marks"].tolist())

print(df.iloc[0:3, 1].tolist())
```

**Output**

```text
90
90
[70, 90, 80]
[70, 90, 80]
```

`loc[10:30]` includes labels 10, 20 and 30.

`iloc[0:3]` includes positions 0, 1 and 2.

##### Q80. What is the difference between `at`, `iat`, `loc` and `iloc`?

| Method | Access type | Main purpose |
|---|---|---|
| `loc` | Labels | Select rows and columns |
| `iloc` | Positions | Select rows and columns |
| `at` | Labels | Access a single value |
| `iat` | Positions | Access a single value |

Example:

```python
import pandas as pd

df = pd.DataFrame({
    "Marks": [80, 90]
}, index=[10, 20])

print(df.at[20, "Marks"])
print(df.iat[1, 0])
```

Output:

```text
90
90
```

##### Q81. Write a program to select students who scored more than 75 marks.

```python
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B", "C", "D"],
    "Marks": [70, 90, 80, 60]
})

result = df[df["Marks"] > 75]

print(result)
```

**Output**

```text
  Name  Marks
1    B     90
2    C     80
```

The expression `df["Marks"] > 75` creates a Boolean mask.

##### Q82. Write a program to filter records using multiple conditions.

Select IT students having at least 75 marks.

```python
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B", "C", "D"],
    "Dept": ["IT", "CS", "IT", "CS"],
    "Marks": [70, 90, 80, 60]
})

result = df.loc[
    (df["Dept"] == "IT") &
    (df["Marks"] >= 75),
    ["Name", "Marks"]
]

print(result)
```

**Output**

```text
  Name  Marks
2    C     80
```

##### Q83. How do you select rows using `isin()` and `between()`?

```python
import pandas as pd

df = pd.DataFrame({
    "Dept": ["IT", "CS", "EC", "ME"],
    "Marks": [70, 85, 90, 60]
})

print(df[df["Dept"].isin(["IT", "CS"])])

print(df[df["Marks"].between(70, 85)])
```

Both filters select the first two rows in this example.

- `isin()` checks membership in a collection.
- `between()` checks a numerical range, including both boundaries by default.

##### Q84. How do you separate input features and target variables?

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [20, 21, 22],
    "Hours": [2, 4, 6],
    "Passed": [0, 1, 1]
})

X = df.drop(columns=["Passed"])

y = df["Passed"]

print(X.shape)
print(y.shape)
```

**Output**

```text
(3, 2)
(3,)
```

- `X` contains two input features.
- `y` contains the target.
- Including the target inside `X` would cause target leakage.

---

#### 12. Missing Values, Duplicates and Data Cleaning

##### Q85. What are missing values? Why do they occur?

Missing values represent unavailable or unknown information.

Common causes:

- Incomplete forms.
- Sensor failures.
- Data entry errors.
- Database integration problems.
- Unavailable historical records.

Common representations:

- `None`
- `np.nan`
- `pd.NA`
- `NaT` for missing datetime data.

##### Q86. What is the difference between `isnull()`, `isna()`, `notnull()` and `notna()`?

| Function | Purpose |
|---|---|
| `isnull()` | Detect missing values |
| `isna()` | Same as `isnull()` |
| `notnull()` | Detect available values |
| `notna()` | Same as `notnull()` |

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Age": [20, np.nan, 22],
    "City": ["Pune", "Surat", None]
})

print(df.isnull())

print(df.isnull().sum())

print(df.isnull().sum().sum())
```

**Output**

```text
     Age   City
0  False  False
1   True  False
2  False   True

Age     1
City    1
dtype: int64

2
```

**Important distinction**

- `df.isnull().sum()` gives missing values per column.
- `df.isnull().sum().sum()` gives total missing values.

##### Q87. How do you calculate the percentage of missing values in every column?

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [20, None, 22, None],
    "Marks": [80, 90, None, 70]
})

percentage = df.isna().mean() * 100

print(percentage)
```

**Output**

```text
Age      50.0
Marks    25.0
dtype: float64
```

Boolean `True` is treated as 1 and `False` as 0 during mean calculation.

##### Q88. What is `fillna()`? How do you replace missing values?

`fillna()` replaces missing values with specified values.

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [20, None, 22],
    "City": ["Pune", "Pune", None]
})

df["Age"] = df["Age"].fillna(df["Age"].median())

df["City"] = df["City"].fillna(
    df["City"].mode()[0]
)

print(df)
```

**Output**

| Index | Age | City |
|---:|---:|---|
| 0 | 20 | Pune |
| 1 | 21 | Pune |
| 2 | 22 | Pune |

Median calculation:

\[
Median=\frac{20+22}{2}=21
\]

Mode of City = Pune.

##### Q89. When should you use mean, median and mode imputation?

| Method | Suitable situation |
|---|---|
| Mean | Numerical data without significant outliers |
| Median | Skewed numerical data or data with outliers |
| Mode | Categorical data |
| Constant value | Meaningful default category or value |
| Forward fill | Ordered data where the previous value remains applicable |
| Backward fill | Ordered data where the next value is valid to use |

Consider salaries:

```text
20,000, 25,000, 30,000, 10,00,000
```

Mean:

\[
\frac{20000+25000+30000+1000000}{4}
=268750
\]

Median:

\[
\frac{25000+30000}{2}=27500
\]

The median better represents a typical salary in this example because the extreme value strongly affects the mean.

##### Q90. What is `dropna()`?

`dropna()` removes rows or columns containing missing values.

| Operation | Purpose |
|---|---|
| `df.dropna()` | Remove rows containing any missing value |
| `df.dropna(axis=1)` | Remove columns containing any missing value |
| `df.dropna(how="all")` | Remove completely missing rows |
| `df.dropna(subset=["Age"])` | Remove rows where Age is missing |
| `df.dropna(thresh=2)` | Retain rows with at least two nonmissing values |

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [20, None, 22],
    "Marks": [80, 90, 70]
})

result = df.dropna()

print(result)
```

**Output**

```text
    Age  Marks
0  20.0     80
2  22.0     70
```

##### Q91. What is the difference between `fillna()` and `dropna()`?

| `fillna()` | `dropna()` |
|---|---|
| Replaces missing values | Removes incomplete rows or columns |
| Preserves records | Can reduce dataset size |
| Can introduce imputation bias | Can introduce selection bias |
| Useful when observations are valuable | Useful when incomplete records cannot be used |

##### Q92. What are forward fill and backward fill?

```python
import pandas as pd

s = pd.Series([10, None, None, 40])

print(s.ffill().tolist())

print(s.bfill().tolist())
```

**Output**

```text
[10.0, 10.0, 10.0, 40.0]

[10.0, 40.0, 40.0, 40.0]
```

- `ffill()` uses the previous available value.
- `bfill()` uses the next available value.

Backward filling can introduce future information into time-series prediction problems.

##### Q93. How do you detect and remove duplicate records?

```python
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B", "A", "C"],
    "Marks": [80, 90, 80, 70]
})

print(df.duplicated().tolist())

print(df.duplicated().sum())

print(df.drop_duplicates())
```

**Output**

```text
[False, False, True, False]

1

  Name  Marks
0    A     80
1    B     90
3    C     70
```

Important parameters:

| Operation | Meaning |
|---|---|
| `keep="first"` | Retain the first occurrence |
| `keep="last"` | Retain the last occurrence |
| `keep=False` | Remove all occurrences of duplicated groups |
| `subset=["ID"]` | Check duplicates using ID only |

Duplicate records can cause misleading evaluation results if identical samples appear in both training and testing data.

##### Q94. How do you convert invalid numerical strings into missing values?

```python
import pandas as pd

df = pd.DataFrame({
    "Marks": ["80", "90", "unknown", "75"]
})

df["Marks"] = pd.to_numeric(
    df["Marks"],
    errors="coerce"
)

print(df)
```

**Output**

```text
   Marks
0   80.0
1   90.0
2    NaN
3   75.0
```

`errors="coerce"` converts invalid numerical values into missing values.

Similarly, invalid dates can be handled using `pd.to_datetime()`.

##### Q95. How do you handle inconsistent categorical values?

Consider:

```text
"Pune", "pune", " PUNE ", "Pune "
```

These values may be incorrectly interpreted as different categories.

```python
import pandas as pd

df = pd.DataFrame({
    "City": ["Pune", "pune", " PUNE ", "Pune "]
})

df["City"] = df["City"].str.strip().str.title()

print(df["City"].unique())
```

**Output**

```text
['Pune']
```

Important string operations:

- `str.strip()` removes surrounding whitespace.
- `str.lower()` converts to lowercase.
- `str.upper()` converts to uppercase.
- `str.title()` applies title case.
- `str.replace()` replaces matching text.

---

#### 13. DataFrame Manipulation

##### Q96. How do you add a new column to a DataFrame?

```python
import pandas as pd

df = pd.DataFrame({
    "Math": [80, 70, 90],
    "Science": [90, 60, 80]
})

df["Total"] = df["Math"] + df["Science"]

df["Average"] = df["Total"] / 2

print(df)
```

**Output**

| Math | Science | Total | Average |
|---:|---:|---:|---:|
| 80 | 90 | 170 | 85 |
| 70 | 60 | 130 | 65 |
| 90 | 80 | 170 | 85 |

Creating useful new input variables from existing data is a form of feature engineering.

##### Q97. How do you rename and delete columns?

```python
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B"],
    "Marks": [80, 90],
    "ID": [1, 2]
})

df = df.rename(columns={"Marks": "Score"})

df = df.drop(columns=["ID"])

print(df)
```

**Output**

```text
  Name  Score
0    A     80
1    B     90
```

Other operations:

```python
df.drop(index=[0])
```

Removes the row with index label 0.

```python
df.reset_index(drop=True)
```

Creates a fresh integer index without retaining the old index as a column.

##### Q98. How do you sort a DataFrame?

```python
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Marks": [70, 90, 80]
})

result = df.sort_values(
    by="Marks",
    ascending=False
)

print(result)
```

**Output**

```text
  Name  Marks
1    B     90
2    C     80
0    A     70
```

Sorting multiple columns:

```python
df.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)
```

Other useful methods:

- `sort_index()` sorts by index.
- `nlargest(3, "Marks")` returns the three largest records.
- `nsmallest(3, "Marks")` returns the three smallest records.

##### Q99. What is `value_counts()`?

It counts the frequency of unique values.

```python
import pandas as pd

df = pd.DataFrame({
    "Dept": ["IT", "CS", "IT", "IT", "CS"]
})

print(df["Dept"].value_counts())

print(df["Dept"].value_counts(normalize=True))
```

**Output**

```text
IT    3
CS    2

IT    0.6
CS    0.4
```

`normalize=True` returns relative frequencies.

**ML application:** Detecting class imbalance.

##### Q100. What is the difference between `count()`, `size`, `nunique()` and `value_counts()`?

Consider:

```python
import pandas as pd

s = pd.Series([1, 2, 2, None])
```

| Operation | Result | Meaning |
|---|---:|---|
| `s.count()` | 3 | Number of nonmissing values |
| `s.size` | 4 | Total number of elements |
| `s.nunique()` | 2 | Number of distinct nonmissing values |
| `s.value_counts()` | 2 occurs twice, 1 occurs once | Frequency of each value |
| `len(s)` | 4 | Total length |

Missing values are excluded by default from `value_counts()` and `nunique()`.

Use `dropna=False` when they need to be included.

---

#### 14. Grouping and Aggregation

##### Q101. What is `groupby()`? How does it work?

`groupby()` divides data into groups and performs operations separately on each group.

It follows the **Split–Apply–Combine** process.

1. Split records according to common values.
2. Apply a function to every group.
3. Combine the calculated results.

```python
import pandas as pd

df = pd.DataFrame({
    "Dept": ["IT", "CS", "IT", "CS"],
    "Marks": [70, 90, 80, 60]
})

result = df.groupby("Dept")["Marks"].mean()

print(result)
```

**Output**

```text
Dept
CS    75.0
IT    75.0
```

Calculation:

\[
IT=\frac{70+80}{2}=75
\]

\[
CS=\frac{90+60}{2}=75
\]

##### Q102. What is `agg()`?

`agg()` performs one or more aggregation operations.

```python
import pandas as pd

df = pd.DataFrame({
    "Dept": ["IT", "CS", "IT", "CS"],
    "Marks": [70, 90, 80, 60]
})

result = df.groupby("Dept")["Marks"].agg(
    ["mean", "max", "min", "count"]
)

print(result)
```

**Output**

| Dept | mean | max | min | count |
|---|---:|---:|---:|---:|
| CS | 75 | 90 | 60 | 2 |
| IT | 75 | 80 | 70 | 2 |

##### Q103. What is `transform()`?

`transform()` performs a group-based calculation and returns results aligned with the original rows.

```python
import pandas as pd

df = pd.DataFrame({
    "Dept": ["IT", "CS", "IT", "CS"],
    "Marks": [70, 90, 80, 60]
})

df["Dept_Avg"] = (
    df.groupby("Dept")["Marks"].transform("mean")
)

print(df)
```

**Output**

| Dept | Marks | Dept_Avg |
|---|---:|---:|
| IT | 70 | 75 |
| CS | 90 | 75 |
| IT | 80 | 75 |
| CS | 60 | 75 |

##### Q104. What is the difference between `agg()` and `transform()`?

| `agg()` | `transform()` |
|---|---|
| Returns summarized group results | Returns values aligned with the original rows |
| Usually reduces row count | Preserves row count for standard group transformations |
| Useful for summary reports | Useful for adding group-based features |
| Example department average report | Example department average beside every student |

##### Q105. Write a program to fill missing salaries using department-wise median salary.

```python
import pandas as pd

df = pd.DataFrame({
    "Dept": ["IT", "IT", "IT", "HR", "HR", "HR"],
    "Salary": [30000, None, 50000, 20000, None, 40000]
})

medians = df.groupby("Dept")["Salary"].transform("median")

df["Salary"] = df["Salary"].fillna(medians)

print(df)
```

**Output**

| Dept | Salary |
|---|---:|
| IT | 30000 |
| IT | 40000 |
| IT | 50000 |
| HR | 20000 |
| HR | 30000 |
| HR | 40000 |

This approach can preserve differences between departments.

For an ML model, group statistics must be learned from training data, with a fallback for unseen groups or groups containing no valid salaries.

---

#### 15. Combining DataFrames

##### Q106. What is `merge()` in Pandas?

`merge()` combines DataFrames using common columns or index keys, similar to SQL joins.

```python
import pandas as pd

students = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["A", "B", "C"]
})

marks = pd.DataFrame({
    "ID": [2, 3, 4],
    "Marks": [80, 90, 70]
})

result = pd.merge(
    students,
    marks,
    on="ID",
    how="inner"
)

print(result)
```

**Output**

| ID | Name | Marks |
|---:|---|---:|
| 2 | B | 80 |
| 3 | C | 90 |

Only matching IDs are included.

##### Q107. What are the different types of joins in Pandas?

Suppose:

- Left DataFrame IDs = `{1, 2, 3}`
- Right DataFrame IDs = `{2, 3, 4}`

| Join | Resulting IDs | Meaning |
|---|---|---|
| Inner | 2, 3 | Matching records |
| Left | 1, 2, 3 | All left records |
| Right | 2, 3, 4 | All right records |
| Outer | 1, 2, 3, 4 | All records from both sides |
| Cross | 9 combinations | Every left row with every right row |

```python
pd.merge(left, right, on="ID", how="inner")

pd.merge(left, right, on="ID", how="left")

pd.merge(left, right, on="ID", how="right")

pd.merge(left, right, on="ID", how="outer")
```

Missing matching values are generally represented using missing-value markers.

##### Q108. What is the difference between `merge()`, `join()` and `concat()`?

| Function | Purpose |
|---|---|
| `merge()` | Combine tables using common keys |
| `join()` | Convenient index-based joining by default |
| `concat()` | Combine tables along rows or columns |

Example of concatenation:

```python
import pandas as pd

a = pd.DataFrame({
    "Name": ["A", "B"]
})

b = pd.DataFrame({
    "Name": ["C", "D"]
})

result = pd.concat([a, b], ignore_index=True)

print(result)
```

**Output**

```text
  Name
0    A
1    B
2    C
3    D
```

- `axis=0` combines rows.
- `axis=1` combines columns using index alignment.
- `ignore_index=True` generates a new index along the concatenation axis.

##### Q109. Why does merging sometimes increase the number of records unexpectedly?

Duplicate join keys can generate multiple combinations.

Suppose the left table contains two records with ID 1 and the right table contains three records with ID 1.

\[
Resulting\ records=2\times3=6
\]

This is a many-to-many join.

To check expected relationships:

```python
import pandas as pd

a = pd.DataFrame({"ID": [1, 2]})
b = pd.DataFrame({"ID": [1, 2]})

result = pd.merge(
    a,
    b,
    on="ID",
    validate="one_to_one"
)

print(result)
```

The validation raises an error if the expected uniqueness condition is violated.

---

#### 16. Apply, Map and Categorical Data

##### Q110. What is `apply()` in Pandas?

`apply()` applies a function along a DataFrame axis or to values in a Series.

```python
import pandas as pd

df = pd.DataFrame({
    "Math": [80, 70],
    "Science": [90, 60]
})

df["Total"] = df.apply(
    lambda row: row["Math"] + row["Science"],
    axis=1
)

print(df)
```

**Output**

| Math | Science | Total |
|---:|---:|---:|
| 80 | 90 | 170 |
| 70 | 60 | 130 |

- `axis=0` applies the function to each column.
- `axis=1` applies the function to each row.

##### Q111. What is `map()` in Pandas?

Series `map()` transforms individual values using a function, dictionary or another Series.

```python
import pandas as pd

df = pd.DataFrame({
    "Result": ["Pass", "Fail", "Pass"]
})

df["Encoded"] = df["Result"].map({
    "Pass": 1,
    "Fail": 0
})

print(df)
```

**Output**

| Result | Encoded |
|---|---:|
| Pass | 1 |
| Fail | 0 |
| Pass | 1 |

Values absent from an ordinary mapping dictionary become missing values.

##### Q112. What is the difference between `apply()`, `map()` and vectorized operations?

| Method | Purpose | Example |
|---|---|---|
| `Series.map()` | Transform individual values | Category mapping |
| `DataFrame.map()` | Transform individual cells | Apply a function to every cell |
| `DataFrame.apply()` | Apply a function to rows or columns | Custom row calculation |
| Vectorized operation | Perform direct array or column operations | Mathematical processing |

Example:

```python
import pandas as pd

df = pd.DataFrame({
    "Marks": [70, 80, 90]
})

df["A"] = df["Marks"].apply(lambda x: x + 5)

df["B"] = df["Marks"].map(lambda x: x + 5)

df["C"] = df["Marks"] + 5

print(df)
```

**Output**

| Marks | A | B | C |
|---:|---:|---:|---:|
| 70 | 75 | 75 | 75 |
| 80 | 85 | 85 | 85 |
| 90 | 95 | 95 | 95 |

For simple numerical operations, vectorized calculations are generally faster and easier to read.

##### Q113. What is categorical data?

Categorical data represents groups or categories.

Two important types:

| Nominal data | Ordinal data |
|---|---|
| No natural ordering | Has a meaningful ordering |
| City, department, color | Low, medium, high |
| Red, blue, green | Poor, average, excellent |
| Commonly one-hot encoded | Can use meaningful ordinal encoding |

##### Q114. What is one-hot encoding? How does `get_dummies()` work?

One-hot encoding converts categories into separate binary columns.

```python
import pandas as pd

df = pd.DataFrame({
    "City": ["Pune", "Surat", "Pune", "Delhi"]
})

encoded = pd.get_dummies(
    df,
    columns=["City"],
    dtype=int
)

print(encoded)
```

**Output**

| City_Delhi | City_Pune | City_Surat |
|---:|---:|---:|
| 0 | 1 | 0 |
| 0 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |

Each category receives a separate column without introducing an artificial ranking.

##### Q115. What is the purpose of `drop_first=True` in `get_dummies()`?

It removes the first dummy column from each encoded categorical variable.

If a feature contains three categories:

```text
Delhi, Pune, Surat
```

Full one-hot encoding generates three columns.

Using `drop_first=True` generates two columns.

```python
import pandas as pd

df = pd.DataFrame({
    "City": ["Delhi", "Pune", "Surat"]
})

result = pd.get_dummies(
    df,
    columns=["City"],
    drop_first=True,
    dtype=int
)

print(result)
```

**Output**

| City_Pune | City_Surat |
|---:|---:|
| 0 | 0 |
| 1 | 0 |
| 0 | 1 |

Delhi becomes the reference category.

This can help avoid perfect multicollinearity in linear regression with an intercept. It is not necessary for every algorithm.

##### Q116. Why can assigning numbers like Delhi = 0, Pune = 1 and Surat = 2 be problematic?

The model may interpret numerical categories as having an order or measurable distance.

For example:

\[
Distance(Delhi,Surat)=2
\]

\[
Distance(Delhi,Pune)=1
\]

These distances have no meaningful relationship to the city names.

This is particularly problematic for distance-based algorithms such as KNN and K-Means.

One-hot encoding is generally more suitable for nominal input features.

##### Q117. How do you divide continuous ages into categories?

Use `pd.cut()`.

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [5, 15, 25, 45, 70]
})

df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 12, 19, 59, float("inf")],
    labels=["Child", "Teen", "Adult", "Senior"],
    include_lowest=True
)

print(df)
```

**Output**

| Age | Age_Group |
|---:|---|
| 5 | Child |
| 15 | Teen |
| 25 | Adult |
| 45 | Adult |
| 70 | Senior |

This process is called **discretization** or **binning**.

- `pd.cut()` divides data using specified boundaries or equal-width intervals.
- `pd.qcut()` divides data using quantiles, aiming for approximately equal record counts.

---

#### 17. Correlation and Descriptive Statistics

##### Q118. What is correlation?

Correlation measures the strength and direction of a relationship between variables.

Pearson correlation measures linear relationships.

\[
-1\leq r\leq1
\]

| Correlation | Interpretation |
|---:|---|
| +1 | Perfect positive linear relationship |
| +0.8 | Strong positive relationship |
| +0.2 | Weak positive relationship |
| 0 | No linear relationship |
| −0.8 | Strong negative relationship |
| −1 | Perfect negative linear relationship |

Example:

- Study hours increase and marks increase — positive correlation.
- Product price increases and demand decreases — negative correlation.

##### Q119. How do you calculate correlation using Pandas?

```python
import pandas as pd

df = pd.DataFrame({
    "Hours": [1, 2, 3, 4],
    "Marks": [10, 20, 30, 40],
    "Errors": [4, 3, 2, 1]
})

print(df.corr())
```

**Output**

| | Hours | Marks | Errors |
|---|---:|---:|---:|
| Hours | 1.0 | 1.0 | −1.0 |
| Marks | 1.0 | 1.0 | −1.0 |
| Errors | −1.0 | −1.0 | 1.0 |

Important observations:

- Hours and Marks have perfect positive correlation.
- Hours and Errors have perfect negative correlation.
- A nonconstant feature has correlation 1 with itself.
- The correlation matrix is symmetric.

##### Q120. Does zero correlation mean two variables are independent?

**No.**

Zero Pearson correlation indicates the absence of a linear relationship. A nonlinear relationship may still exist.

Consider:

\[
Y=X^2
\]

| X | Y |
|---:|---:|
| −2 | 4 |
| −1 | 1 |
| 0 | 0 |
| 1 | 1 |
| 2 | 4 |

The Pearson correlation is zero, even though Y is completely determined by X.

##### Q121. What is the difference between correlation and causation?

- **Correlation** means two variables are statistically associated.
- **Causation** means changing one variable produces a change in another.

Example:

Ice cream sales and electricity consumption may both increase during summer.

The temperature can influence both variables. Increased ice cream sales alone do not establish the cause of increased electricity consumption.

##### Q122. What is the difference between Pearson, Spearman and Kendall correlation?

| Correlation | Measures | Suitable for |
|---|---|---|
| Pearson | Linear relationship | Numerical data |
| Spearman | Monotonic relationship using ranks | Ranked or nonlinear monotonic data |
| Kendall | Agreement between rankings | Ordinal or ranked data |

Pandas syntax:

```python
df.corr(method="pearson")

df.corr(method="spearman")

df.corr(method="kendall")
```

##### Q123. How do you export processed data using Pandas?

```python
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B"],
    "Marks": [80, 90]
})

df.to_csv("processed_data.csv", index=False)
```

Generated CSV content:

```text
Name,Marks
A,80
B,90
```

`index=False` prevents the DataFrame index from becoming an unnecessary additional column.

Other useful export methods:

| Function | Format |
|---|---|
| `to_csv()` | CSV |
| `to_excel()` | Excel |
| `to_json()` | JSON |
| `to_numpy()` | NumPy array |

---

### 18. Practical Pandas Data-Cleaning Problems

##### Q124. Write a complete program to clean a dataset containing missing values, duplicates, inconsistent categories and invalid numerical values.

**Input dataset**

| ID | Age | City | Score |
|---:|---:|---|---|
| 1 | 20 | `" Pune "` | 80 |
| 2 | Missing | `"pune"` | 90 |
| 2 | Missing | `"pune"` | 90 |
| 3 | 24 | Missing | bad |
| 4 | 26 | `"Surat"` | 70 |

**Approach**

1. Load the dataset.
2. Standardize city names.
3. Convert invalid numerical values into NaN.
4. Remove duplicate records.
5. Fill missing numerical data using median.
6. Fill missing categories using mode.
7. Verify the cleaned dataset.

```python
import pandas as pd
from io import StringIO

data = StringIO("""ID,Age,City,Score
1,20, Pune ,80
2,,pune,90
2,,pune,90
3,24,,bad
4,26,Surat,70""")

df = pd.read_csv(data)

df["City"] = df["City"].str.strip().str.title()

df["Score"] = pd.to_numeric(
    df["Score"],
    errors="coerce"
)

df = df.drop_duplicates().copy()

for col in ["Age", "Score"]:
    df[col] = df[col].fillna(df[col].median())

df["City"] = df["City"].fillna(
    df["City"].mode()[0]
)

df = df.reset_index(drop=True)

print(df)

print("Missing:", df.isna().sum().sum())

print("Duplicates:", df.duplicated().sum())
```

**Output**

| ID | Age | City | Score |
|---:|---:|---|---:|
| 1 | 20 | Pune | 80 |
| 2 | 24 | Pune | 90 |
| 3 | 24 | Pune | 80 |
| 4 | 26 | Surat | 70 |

```text
Missing: 0
Duplicates: 0
```

**Calculation**

Age values after removing duplicates:

```text
20, 24, 26
```

Median = 24.

Valid scores:

```text
70, 80, 90
```

Median = 80.

Most frequent city = Pune.

This is a standalone cleaning exercise. For model evaluation, split the data before learning imputation statistics.

##### Q125. Write a program to preprocess a Titanic-style dataset.

**Problem**

- Fill missing Age values using median.
- Fill missing Embarked values using mode.
- Remove PassengerId.
- One-hot encode Sex and Embarked.
- Separate features and target.

The following example uses a small illustrative dataset.

```python
import pandas as pd

df = pd.DataFrame({
    "PassengerId": [1, 2, 3, 4],
    "Age": [22, 38, None, 35],
    "Sex": ["male", "female", "female", "male"],
    "Embarked": ["S", "C", "S", None],
    "Survived": [0, 1, 1, 0]
})

df["Age"] = df["Age"].fillna(
    df["Age"].median()
)

df["Embarked"] = df["Embarked"].fillna(
    df["Embarked"].mode()[0]
)

df = df.drop(columns=["PassengerId"])

df = pd.get_dummies(
    df,
    columns=["Sex", "Embarked"],
    dtype=int
)

X = df.drop(columns=["Survived"])

y = df["Survived"]

print(X)
print(y.tolist())
```

**Output**

| Age | Sex_female | Sex_male | Embarked_C | Embarked_S |
|---:|---:|---:|---:|---:|
| 22 | 0 | 1 | 0 | 1 |
| 38 | 1 | 0 | 1 | 0 |
| 35 | 1 | 0 | 0 | 1 |
| 35 | 0 | 1 | 0 | 1 |

```text
[0, 1, 1, 0]
```

**Why remove PassengerId?**

It is primarily an identifier. Its numerical order has no direct passenger characteristic to explain survival.

**Why use one-hot encoding for Embarked?**

Embarkation ports are nominal categories without a natural ranking.

##### Q126. Write a program to find the student with the highest marks in each department.

```python
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B", "C", "D"],
    "Dept": ["IT", "CS", "IT", "CS"],
    "Marks": [70, 90, 80, 60]
})

indices = df.groupby("Dept")["Marks"].idxmax()

result = df.loc[indices]

print(result)
```

**Output**

| Name | Dept | Marks |
|---|---|---:|
| B | CS | 90 |
| C | IT | 80 |

`idxmax()` returns the index label of the first maximum value in each group.

##### Q127. Write a program to calculate the survival percentage of each passenger category.

```python
import pandas as pd

df = pd.DataFrame({
    "Sex": ["Male", "Female", "Male", "Female"],
    "Survived": [0, 1, 1, 1]
})

result = df.groupby("Sex")["Survived"].mean() * 100

print(result)
```

**Output**

```text
Female    100.0
Male       50.0
```

Because survival is encoded using 0 and 1, its mean represents the proportion of survivors.

These percentages apply only to this illustrative dataset.

##### Q128. Write a program to detect outliers using the IQR method.

Given data:

```text
10, 12, 14, 16, 18, 20, 100
```

Formula:

\[
IQR=Q_3-Q_1
\]

\[
Lower\ limit=Q_1-1.5(IQR)
\]

\[
Upper\ limit=Q_3+1.5(IQR)
\]

Using Pandas' default linear quantile calculation:

\[
Q_1=13,\quad Q_3=19
\]

\[
IQR=19-13=6
\]

\[
Lower=13-1.5(6)=4
\]

\[
Upper=19+1.5(6)=28
\]

100 is greater than 28 and is therefore flagged as an outlier.

```python
import pandas as pd

s = pd.Series([10, 12, 14, 16, 18, 20, 100])

Q1 = s.quantile(0.25)

Q3 = s.quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR

upper = Q3 + 1.5 * IQR

outliers = s[(s < lower) | (s > upper)]

print(outliers.tolist())
```

**Output**

```text
[100]
```

An outlier should be investigated before removal because it may represent a valid rare observation.

##### Q129. Write a program to normalize multiple numerical columns using Pandas.

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [20, 30, 40],
    "Salary": [20000, 40000, 60000]
})

difference = df.max() - df.min()

difference = difference.replace(0, 1)

normalized = (df - df.min()) / difference

print(normalized)
```

**Output**

| Age | Salary |
|---:|---:|
| 0.0 | 0.0 |
| 0.5 | 0.5 |
| 1.0 | 1.0 |

##### Q130. Write a program to convert a Pandas DataFrame into NumPy arrays for ML.

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [20, 21, 22],
    "Marks": [70, 80, 90],
    "Passed": [0, 1, 1]
})

X = df[["Age", "Marks"]].to_numpy()

y = df["Passed"].to_numpy()

print(X)
print(y)

print(X.shape)
print(y.shape)
```

**Output**

```text
[[20 70]
 [21 80]
 [22 90]]

[0 1 1]

(3, 2)
(3,)
```

`to_numpy()` removes the DataFrame's row and column labels from the returned array.

---

### 19. Matplotlib and Seaborn

##### Q131. What is data visualization? Why is it important in Machine Learning?

Data visualization represents data using graphical methods.

It helps identify:

- Trends.
- Patterns.
- Relationships between features.
- Missing observations.
- Outliers.
- Class imbalance.
- Data distributions.
- Model performance.

Visualization is an important part of **Exploratory Data Analysis (EDA)**.

##### Q132. What is the difference between Matplotlib and Seaborn?

| Matplotlib | Seaborn |
|---|---|
| General-purpose plotting library | Statistical visualization library |
| Provides detailed customization | Provides convenient statistical plotting |
| More manual configuration | Built-in styles and grouping features |
| Supports many plot types | Strong integration with Pandas |
| Lower-level plotting control | Higher-level statistical interface |

Seaborn is built on top of Matplotlib.

```python
import matplotlib.pyplot as plt
import seaborn as sns
```

##### Q133. Which chart should be used for which type of problem?

| Visualization | Purpose | Example |
|---|---|---|
| Line plot | Trends and ordered changes | Training loss across epochs |
| Bar chart | Compare categories | Average marks by department |
| Pie chart | Proportional contribution | Percentage of each category |
| Histogram | Numerical distribution | Passenger age distribution |
| Scatter plot | Relationship between numerical features | Hours studied versus marks |
| Boxplot | Spread, median and potential outliers | Salary outliers |
| Heatmap | Matrix values represented through colors | Feature correlation |
| Count plot | Category frequencies | Number of survivors |

The following six plots use the same illustrative student dataset to demonstrate how the choice of chart changes the information presented.

![Six Matplotlib and Seaborn chart examples](files/Phase2-Chart-Comparison.png)

[Phase2-Chart-Comparison.png](files/Phase2-Chart-Comparison.png)

##### Q134. What is a line plot? Write a program to visualize training loss.

A line plot connects data points in a meaningful order to display changes or trends.

```python
import matplotlib.pyplot as plt

epochs = [1, 2, 3, 4, 5]

loss = [0.9, 0.7, 0.5, 0.3, 0.2]

plt.plot(epochs, loss, marker="o")

plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.title("Training Loss")

plt.grid(True)

plt.show()
```

**Expected output**

A downward line connecting loss values from 0.9 to 0.2.

**Interpretation**

The training loss decreases as training progresses.

A decreasing training loss alone does not guarantee good performance on unseen data. Validation performance should also be examined.

Important parameters:

| Parameter | Purpose |
|---|---|
| `marker="o"` | Display circular markers |
| `color="red"` | Set line color |
| `linestyle="--"` | Dashed line |
| `label` | Legend description |
| `linewidth` | Line thickness |

##### Q135. What is a bar chart? Write a program to compare average marks.

A bar chart compares quantities across categories.

```python
import matplotlib.pyplot as plt

departments = ["IT", "CS", "EC"]

marks = [75, 85, 70]

plt.bar(departments, marks)

plt.xlabel("Department")
plt.ylabel("Average Marks")
plt.title("Department Comparison")

plt.show()
```

**Expected output**

Three bars representing IT, CS and EC, with CS having the highest average marks.

**Applications**

- Comparing model accuracies.
- Comparing sales by product category.
- Comparing department performance.
- Visualizing feature importance.

##### Q136. What is a pie chart? Write a program to visualize class proportions.

A pie chart represents how categories contribute to a complete total.

```python
import matplotlib.pyplot as plt

labels = ["Survived", "Not Survived"]

values = [40, 60]

plt.pie(
    values,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Survival Distribution")

plt.show()
```

**Expected output**

- Survived = 40%.
- Not Survived = 60%.

`autopct` formats percentage labels.

Pie charts are most useful when there are relatively few categories.

##### Q137. What is a histogram?

A histogram displays the distribution of numerical data using intervals called bins.

```python
import matplotlib.pyplot as plt

ages = [10, 12, 15, 20, 22, 25, 30, 35, 40, 45]

plt.hist(
    ages,
    bins=[10, 20, 30, 40, 50],
    edgecolor="black"
)

plt.xlabel("Age")
plt.ylabel("Frequency")
plt.title("Age Distribution")

plt.show()
```

**Expected frequencies**

| Age interval | Frequency |
|---|---:|
| 10 to below 20 | 3 |
| 20 to below 30 | 3 |
| 30 to below 40 | 2 |
| 40 to 50 | 2 |

Histograms help identify:

- Skewness.
- Multiple peaks.
- Concentration of values.
- Gaps.
- Potential extreme values.

##### Q138. What is the difference between a histogram and a bar chart?

| Histogram | Bar chart |
|---|---|
| Numerical intervals | Categories |
| Displays distribution | Compares quantities |
| Bars usually touch | Bars usually have gaps |
| Interval order is meaningful | Category order can often change |
| Example age distribution | Example students per department |

##### Q139. What are the common types of distributions?

| Distribution | Characteristics |
|---|---|
| Normal | Symmetric bell-shaped distribution |
| Right-skewed | Longer tail on the right |
| Left-skewed | Longer tail on the left |
| Uniform | Similar frequency across intervals |
| Bimodal | Two prominent peaks |

Common relationships for typical unimodal distributions:

- Symmetric normal distribution — Mean = Median = Mode.
- Right-skewed — Mean often exceeds median.
- Left-skewed — Mean is often below median.

Salary and property-price datasets frequently show right-skewed distributions.

##### Q140. What is KDE in Seaborn?

KDE stands for **Kernel Density Estimation**.

It estimates a smooth probability density curve from observed numerical data.

```python
import seaborn as sns
import matplotlib.pyplot as plt

ages = [18, 20, 21, 22, 22, 23, 24, 25, 28, 30]

sns.histplot(
    ages,
    bins=5,
    kde=True
)

plt.title("Age Distribution")

plt.show()
```

**Expected output**

A histogram with a smooth distribution curve.

KDE is useful for understanding the general shape of a distribution. Its appearance depends on the smoothing bandwidth.

##### Q141. What is a scatter plot?

A scatter plot represents observations using points based on two numerical variables.

```python
import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5]

marks = [40, 50, 60, 75, 90]

plt.scatter(hours, marks)

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Hours vs Marks")

plt.show()
```

**Expected output**

Five data points forming an upward trend.

**Interpretation**

Students studying more hours tend to have higher marks in this sample.

Applications:

- Identifying positive and negative relationships.
- Visualizing clustering.
- Identifying outliers.
- Examining relationships between features and targets.

##### Q142. What is the purpose of `hue` in Seaborn?

`hue` assigns different colors according to another variable.

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Hours": [1, 2, 3, 4, 5, 6],
    "Marks": [40, 50, 55, 65, 80, 90],
    "Dept": ["IT", "CS", "IT", "CS", "IT", "CS"]
})

sns.scatterplot(
    data=df,
    x="Hours",
    y="Marks",
    hue="Dept"
)

plt.show()
```

**Expected output**

A scatter plot containing two differently colored groups representing IT and CS.

In your Iris clustering practical, the same approach can visualize different cluster labels using different colors.

##### Q143. What is a boxplot?

A boxplot summarizes the distribution of numerical data using quartiles, the median, whiskers and potential outliers.

Important components:

| Component | Meaning |
|---|---|
| Q1 | 25th percentile |
| Q2 | Median or 50th percentile |
| Q3 | 75th percentile |
| IQR | Difference between Q3 and Q1 |
| Box | Middle 50% of observations |
| Whiskers | Typically extend to the most extreme observations within the IQR limits |
| Individual points beyond whiskers | Potential outliers |

```python
import seaborn as sns
import matplotlib.pyplot as plt

data = [10, 12, 14, 16, 18, 20, 100]

sns.boxplot(x=data)

plt.title("Outlier Detection")

plt.show()
```

**Expected output**

The value 100 appears as a separate point beyond the upper whisker.

##### Q144. What is a correlation heatmap?

A correlation heatmap represents correlation coefficients using different colors.

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Hours": [1, 2, 3, 4, 5, 6],
    "Marks": [45, 50, 55, 60, 65, 95],
    "Dept": ["IT", "CS"] * 3
})

correlation = df.corr(numeric_only=True)

sns.heatmap(
    correlation,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.title("Correlation Heatmap")

plt.show()
```

**Expected correlation values**

| | Hours | Marks |
|---|---:|---:|
| Hours | 1.00 | 0.90 |
| Marks | 0.90 | 1.00 |

Important parameters:

| Parameter | Purpose |
|---|---|
| `annot=True` | Display numerical values inside cells |
| `fmt=".2f"` | Display two decimal places |
| `cmap="coolwarm"` | Select the color scheme |
| `vmin=-1` | Minimum color scale value |
| `vmax=1` | Maximum color scale value |
| `numeric_only=True` | Calculate correlations using numerical columns |

**Interpretation**

Hours and Marks have a strong positive linear relationship in the example.

##### Q145. Why is a correlation heatmap useful during preprocessing?

It helps identify:

- Highly correlated input features.
- Potentially redundant information.
- Relationships between numerical features and the target.
- Possible multicollinearity.

For example, storing temperature in both Celsius and Fahrenheit creates perfectly correlated features.

Removing one may simplify some models.

High correlation alone does not automatically justify removing a feature. The decision depends on the model and the problem.

##### Q146. What is the difference between `countplot()` and `barplot()` in Seaborn?

| `countplot()` | `barplot()` |
|---|---|
| Counts observations in categories | Calculates an estimate of a numerical variable |
| Useful for categorical frequency | Useful for group comparisons |
| Example number of passengers by class | Example average age by class |

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Dept": ["IT", "CS", "IT", "IT"],
    "Marks": [70, 90, 80, 60]
})

fig, ax = plt.subplots(1, 2, figsize=(9, 4))

sns.countplot(
    data=df,
    x="Dept",
    ax=ax[0]
)

sns.barplot(
    data=df,
    x="Dept",
    y="Marks",
    errorbar=None,
    ax=ax[1]
)

plt.tight_layout()
plt.show()
```

**Expected output**

| Department | Count | Average marks |
|---|---:|---:|
| IT | 3 | 70 |
| CS | 1 | 90 |

##### Q147. How do you create multiple graphs in one figure?

Use `plt.subplots()`.

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]

y = [10, 20, 15, 30]

fig, ax = plt.subplots(2, 2, figsize=(9, 7))

ax[0, 0].plot(x, y)
ax[0, 0].set_title("Line Plot")

ax[0, 1].bar(x, y)
ax[0, 1].set_title("Bar Chart")

ax[1, 0].scatter(x, y)
ax[1, 0].set_title("Scatter Plot")

ax[1, 1].hist(y, bins=4)
ax[1, 1].set_title("Histogram")

plt.tight_layout()

plt.show()
```

**Expected output**

A single figure containing four graphs arranged in two rows and two columns.

- `fig` represents the complete figure.
- `ax` contains individual plotting areas.
- `figsize` specifies figure dimensions in inches.
- `tight_layout()` helps prevent overlapping labels.

##### Q148. How do you save a graph as an image?

```python
import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [10, 20, 30])

plt.title("Sample Graph")

plt.savefig(
    "graph.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
```

- `dpi=300` specifies output resolution.
- `bbox_inches="tight"` reduces unnecessary surrounding whitespace.
- Calling `savefig()` before `show()` avoids losing the figure in environments that close plots after displaying them.

---

### 20. Important NumPy and Pandas MCQs

##### Q149. What is the shape of `np.array([1, 2, 3])`?

A. `(1, 3)` 
B. `(3, 1)` 
C. `(3,)` 
D. `(3, 3)`

**Correct answer — C. `(3,)`**

It is a one-dimensional array containing three elements.

##### Q150. What is the shape of `np.array([[1, 2, 3]])`?

A. `(3,)` 
B. `(1, 3)` 
C. `(3, 1)` 
D. `(1,)`

**Correct answer — B. `(1, 3)`**

The nested brackets create one row and three columns.

##### Q151. What is the output shape of `np.arange(24).reshape(2, 3, -1)`?

A. `(2, 3, 3)` 
B. `(2, 3, 4)` 
C. `(2, 3, 6)` 
D. Error

**Correct answer — B. `(2, 3, 4)`**

\[
\frac{24}{2\times3}=4
\]

##### Q152. Which operation performs matrix multiplication?

A. `A * B` 
B. `A + B` 
C. `A @ B` 
D. `A ** B`

**Correct answer — C. `A @ B`**

The `@` operator performs matrix multiplication according to NumPy's matrix multiplication rules.

##### Q153. What is the shape of the result when arrays of shape `(4, 1)` and `(1, 5)` are added?

A. `(4, 5)` 
B. `(1, 1)` 
C. `(5, 4)` 
D. Error

**Correct answer — A. `(4, 5)`**

Broadcasting expands compatible dimensions of size 1.

##### Q154. Which pair of shapes is incompatible for broadcasting?

A. `(3, 4)` and `(4,)` 
B. `(3, 4)` and `(3, 1)` 
C. `(3, 4)` and `(3,)` 
D. `(3, 4)` and `(1, 4)`

**Correct answer — C.**

The rightmost dimensions 4 and 3 are unequal, and neither is 1.

##### Q155. If an array has shape `(5, 3)`, what is the shape of `a.mean(axis=0)`?

A. `(5,)` 
B. `(3,)` 
C. `(5, 3)` 
D. `(1, 5)`

**Correct answer — B. `(3,)`**

Axis 0 is reduced, leaving one mean per column.

##### Q156. If an array has shape `(5, 3)`, what is the shape of `a.sum(axis=1, keepdims=True)`?

A. `(5,)` 
B. `(3,)` 
C. `(5, 1)` 
D. `(1, 3)`

**Correct answer — C. `(5, 1)`**

The reduced dimension is retained with size 1.

##### Q157. What is the output shape of matrix multiplication between `(100, 20)` and `(20, 10)`?

A. `(100, 20)` 
B. `(20, 10)` 
C. `(100, 10)` 
D. `(20, 20)`

**Correct answer — C. `(100, 10)`**

The inner dimensions match, and the outer dimensions determine the result.

##### Q158. Which function always creates a flattened copy?

A. `ravel()` 
B. `flatten()` 
C. `reshape()` 
D. `transpose()`

**Correct answer — B. `flatten()`**

##### Q159. Which function returns the index of the largest element?

A. `maximum()` 
B. `max()` 
C. `argmax()` 
D. `argsort()`

**Correct answer — C. `argmax()`**

##### Q160. Which function creates five evenly spaced values between 0 and 1, including both endpoints?

A. `np.arange(0, 1, 5)` 
B. `np.linspace(0, 1, 5)` 
C. `np.zeros(5)` 
D. `np.random.random(5)`

**Correct answer — B.**

Output:

```text
[0.   0.25 0.5  0.75 1.  ]
```

##### Q161. What is the result of `np.nan == np.nan`?

A. True 
B. False 
C. None 
D. Error

**Correct answer — B. False**

Use `np.isnan()` to check for numerical NaN values.

##### Q162. Which function calculates the mean while ignoring NaN values?

A. `np.mean()` 
B. `np.average()` 
C. `np.nanmean()` 
D. `np.ignoremean()`

**Correct answer — C. `np.nanmean()`**

##### Q163. Which Pandas function is used to obtain summary statistics?

A. `info()` 
B. `describe()` 
C. `shape()` 
D. `head()`

**Correct answer — B. `describe()`**

##### Q164. Which expression returns a two-dimensional DataFrame?

A. `df["Age"]` 
B. `df.Age` 
C. `df[["Age"]]` 
D. `df["Age"].to_numpy()`

**Correct answer — C. `df[["Age"]]`**

##### Q165. Which function performs integer-position-based selection?

A. `loc` 
B. `iloc` 
C. `at` 
D. `groupby`

**Correct answer — B. `iloc`**

##### Q166. Which expression returns the number of missing values in every column?

A. `df.count()` 
B. `df.isnull()` 
C. `df.isnull().sum()` 
D. `df.dropna()`

**Correct answer — C. `df.isnull().sum()`**

##### Q167. What is the default behavior of `df.dropna()`?

A. Remove every column 
B. Remove rows containing at least one missing value 
C. Replace missing values with zero 
D. Remove duplicate rows

**Correct answer — B.**

Its default settings include `axis=0` and `how="any"`.

##### Q168. Which method should be used to calculate category frequencies?

A. `value_counts()` 
B. `describe()` 
C. `unique()` 
D. `sort_values()`

**Correct answer — A. `value_counts()`**

##### Q169. Which Pandas operation preserves the original row count while calculating group means?

A. `groupby().mean()` 
B. `groupby().agg()` 
C. `groupby().transform("mean")` 
D. `drop_duplicates()`

**Correct answer — C.**

It broadcasts the group mean back to each corresponding row.

##### Q170. Which method is suitable for encoding nominal categorical features?

A. `get_dummies()` 
B. `describe()` 
C. `corr()` 
D. `dropna()`

**Correct answer — A. `get_dummies()`**

##### Q171. Which graph is most suitable for detecting potential numerical outliers?

A. Pie chart 
B. Line plot 
C. Boxplot 
D. Count plot

**Correct answer — C. Boxplot**

##### Q172. Which graph is most suitable for visualizing the relationship between two continuous variables?

A. Scatter plot 
B. Pie chart 
C. Bar chart 
D. Count plot

**Correct answer — A. Scatter plot**

##### Q173. Which graph is most suitable for visualizing a correlation matrix?

A. Histogram 
B. Heatmap 
C. Line plot 
D. Pie chart

**Correct answer — B. Heatmap**

##### Q174. Which chart is most suitable for visualizing the distribution of passenger ages?

A. Histogram 
B. Pie chart 
C. Line chart 
D. Count plot of passenger IDs

**Correct answer — A. Histogram**

---

### 21. Tricky Output-Prediction Questions

##### Q175. Predict the output.

```python
import numpy as np

a = np.arange(1, 10, 2)

print(a)
```

**Output**

```text
[1 3 5 7 9]
```

The starting value is 1, the step is 2 and the stop value 10 is excluded.

##### Q176. Predict the output.

```python
import numpy as np

a = np.array([1, 2, 3])

b = np.array([4, 5, 6])

print(a + b)

print(a * b)

print(a @ b)
```

**Output**

```text
[5 7 9]
[ 4 10 18]
32
```

The first two operations are element-wise. The third calculates a vector dot product.

##### Q177. Predict the output.

```python
import numpy as np

a = np.arange(12).reshape(3, 4)

print(a[1, 2])

print(a[:, -1])

print(a[-1, :-1])
```

**Output**

```text
6
[ 3  7 11]
[ 8  9 10]
```

Original matrix:

\[
\begin{bmatrix}
0&1&2&3\\
4&5&6&7\\
8&9&10&11
\end{bmatrix}
\]

##### Q178. Predict the output of the following array modification.

```python
import numpy as np

a = np.array([10, 20, 30])

b = a[:2]

b[0] = 100

print(a)
```

**Output**

```text
[100  20  30]
```

Basic slicing created a view of the original array.

##### Q179. Predict the output of fancy indexing.

```python
import numpy as np

a = np.array([10, 20, 30])

b = a[[0, 1]]

b[0] = 100

print(a)
```

**Output**

```text
[10 20 30]
```

Fancy indexing created an independent copy.

##### Q180. Predict the output.

```python
import numpy as np

a = np.array([
    [1, 2],
    [3, 4]
])

print(a.sum(axis=0))

print(a.sum(axis=1))

print(a.sum())
```

**Output**

```text
[4 6]
[3 7]
10
```

##### Q181. Predict the output.

```python
import numpy as np

a = np.array([1, 2, 3])

print(a[:, None] + a)
```

**Output**

```text
[[2 3 4]
 [3 4 5]
 [4 5 6]]
```

`a[:, None]` changes the shape from `(3,)` to `(3, 1)`.

Broadcasting between `(3, 1)` and `(3,)` produces `(3, 3)`.

##### Q182. Predict the output.

```python
import numpy as np

a = np.array([10, 20, 30, 40])

print(np.where(a > 20, a, 0))
```

**Output**

```text
[ 0  0 30 40]
```

Values greater than 20 are retained. Remaining values become zero.

##### Q183. Predict the output.

```python
import numpy as np

a = np.array([4, 1, 3, 2])

print(np.argsort(a))

print(a[np.argsort(a)])
```

**Output**

```text
[1 3 2 0]
[1 2 3 4]
```

`argsort()` returns sorting indices. Using those indices retrieves values in sorted order.

##### Q184. Predict the output.

```python
import numpy as np

a = np.array([1, 2, 3, 4])

print(np.mean(a > 2))
```

**Output**

```text
0.5
```

The Boolean array is:

```text
[False False True True]
```

\[
Mean=\frac{0+0+1+1}{4}=0.5
\]

##### Q185. Predict the output of Pandas index alignment.

```python
import pandas as pd

a = pd.Series([10, 20], index=["a", "b"])

b = pd.Series([2, 3], index=["b", "c"])

print(a + b)
```

**Output**

```text
a     NaN
b    22.0
c     NaN
dtype: float64
```

Pandas aligns values by index labels.

Only label `b` exists in both Series.

##### Q186. Predict the output.

```python
import pandas as pd

df = pd.DataFrame({
    "A": [1, 2, 3],
    "B": [4, 5, 6]
})

print(df.iloc[1, 0])

print(df.loc[0:1, "B"].tolist())

print(df.iloc[0:1, 1].tolist())
```

**Output**

```text
2
[4, 5]
[4]
```

`loc` includes the ending label, while `iloc` excludes the ending position.

##### Q187. Predict the output.

```python
import pandas as pd

df = pd.DataFrame({
    "A": [1, 2, None],
    "B": [4, None, 6]
})

print(df.shape)

print(df.dropna().shape)

print(df.dropna(axis=1).shape)
```

**Output**

```text
(3, 2)
(1, 2)
(3, 0)
```

Only the first row is complete. Both columns contain missing values.

##### Q188. Predict the output.

```python
import pandas as pd

df = pd.DataFrame({
    "A": [1, 2, 2, 3, 3]
})

print(df["A"].nunique())

print(df.duplicated().sum())

print(df.drop_duplicates().shape)
```

**Output**

```text
3
2
(3, 1)
```

There are three unique values and two repeated occurrences beyond the first occurrences.

##### Q189. Predict the output.

```python
import pandas as pd

df = pd.DataFrame({
    "A": [1, 2, 3],
    "B": [4, 5, 6]
})

print(df.sum(axis=0).tolist())

print(df.sum(axis=1).tolist())
```

**Output**

```text
[6, 15]
[5, 7, 9]
```

The axis principle is the same as NumPy for these reductions.

---

### 22. Important Debugging and Interview Questions

##### Q190. Identify and correct the NumPy reshape error.

```python
import numpy as np

a = np.arange(10)

print(a.reshape(3, 3))
```

**Error:** `ValueError`

The array contains ten elements, but a 3 × 3 matrix requires nine.

Correct code:

```python
import numpy as np

a = np.arange(10)

print(a.reshape(2, 5))
```

**Output**

```text
[[0 1 2 3 4]
 [5 6 7 8 9]]
```

##### Q191. Identify and correct the Boolean filtering error.

```python
import numpy as np

a = np.array([1, 2, 3, 4, 5])

print(a[(a > 1) and (a < 5)])
```

**Error:** `ValueError` because the truth value of a multi-element array is ambiguous.

Python's `and` expects a single truth value.

Correct code:

```python
import numpy as np

a = np.array([1, 2, 3, 4, 5])

print(a[(a > 1) & (a < 5)])
```

**Output**

```text
[2 3 4]
```

##### Q192. Identify and correct the NaN comparison problem.

```python
import numpy as np

a = np.array([10, np.nan, 30])

print(a[a == np.nan])
```

**Incorrect output**

```text
[]
```

NaN does not compare equal to itself.

Correct code:

```python
import numpy as np

a = np.array([10, np.nan, 30])

print(a[np.isnan(a)])
```

**Output**

```text
[nan]
```

##### Q193. Identify and correct the DataFrame shape error.

```python
import pandas as pd

df = pd.DataFrame({
    "A": [1, 2, 3]
})

print(df.shape())
```

**Error:** `TypeError`

`shape` is an attribute containing a tuple.

Correct code:

```python
import pandas as pd

df = pd.DataFrame({
    "A": [1, 2, 3]
})

print(df.shape)
```

**Output**

```text
(3, 1)
```

##### Q194. Identify and correct the column-selection error.

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [20, 21],
    "Marks": [80, 90]
})

print(df["Age", "Marks"])
```

**Error:** `KeyError` for this ordinary DataFrame.

Python interprets `("Age", "Marks")` as a single tuple key.

Correct code:

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [20, 21],
    "Marks": [80, 90]
})

print(df[["Age", "Marks"]])
```

**Output**

```text
   Age  Marks
0   20     80
1   21     90
```

##### Q195. Why does the following code fail to update missing values?

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [20, None, 30]
})

df["Age"].fillna(25)

print(df)
```

**Problem**

`fillna()` returns a new Series by default. The result was discarded.

Correct code:

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [20, None, 30]
})

df["Age"] = df["Age"].fillna(25)

print(df)
```

**Output**

```text
    Age
0  20.0
1  25.0
2  30.0
```

##### Q196. What is chained assignment in Pandas? How can you avoid it?

Problematic code:

```python
df[df["Marks"] < 40]["Result"] = "Fail"
```

The first selection can produce a temporary DataFrame. Modifying it may fail to update the original DataFrame.

Use `.loc` for direct assignment.

```python
import pandas as pd

df = pd.DataFrame({
    "Marks": [30, 50, 70]
})

df["Result"] = "Pass"

df.loc[df["Marks"] < 40, "Result"] = "Fail"

print(df)
```

**Output**

| Marks | Result |
|---:|---|
| 30 | Fail |
| 50 | Pass |
| 70 | Pass |

##### Q197. A machine learning model reports that it expected a 2D array but received a 1D array. How would you fix it?

Problem:

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [20, 21, 22]
})

X = df["Age"]

print(X.shape)
```

Output:

```text
(3,)
```

Correct Pandas solution:

```python
X = df[["Age"]]
```

Correct NumPy solution:

```python
import numpy as np

X = np.array([20, 21, 22])

X = X.reshape(-1, 1)

print(X.shape)
```

**Output**

```text
(3, 1)
```

Each age is now represented as one sample containing one feature.

##### Q198. Why can subtracting predictions of shape `(3, 1)` from actual values of shape `(3,)` produce an incorrect MSE?

```python
import numpy as np

actual = np.array([1, 2, 3])

predicted = np.array([
    [1],
    [2],
    [3]
])

difference = actual - predicted

print(difference)
print(difference.shape)
```

**Output**

```text
[[ 0  1  2]
 [-1  0  1]
 [-2 -1  0]]

(3, 3)
```

Broadcasting produces nine differences instead of three corresponding differences.

Correct code:

```python
import numpy as np

actual = np.array([1, 2, 3])

predicted = np.array([[1], [2], [3]])

predicted = predicted.ravel()

mse = np.mean((actual - predicted) ** 2)

print(mse)
```

**Output**

```text
0.0
```

This is an important example of a logical error that can produce an incorrect ML result without raising an exception.

##### Q199. Why should you avoid calculating the mean, median and standard deviation of the entire dataset before train-test splitting?

Doing so introduces **data leakage**.

The test dataset contributes information to preprocessing calculations. This can make evaluation results overly optimistic.

Incorrect approach:

```python
mean = X.mean()

X = X.fillna(mean)

# Split after preprocessing
```

Correct approach using an illustrative training and testing dataset:

```python
import pandas as pd

train = pd.Series([10, 20, None, 30])

test = pd.Series([None, 100])

mean = train.mean()

train = train.fillna(mean)

test = test.fillna(mean)

print(train.tolist())
print(test.tolist())
```

**Output**

```text
[10.0, 20.0, 20.0, 30.0]
[20.0, 100.0]
```

The training mean is 20. The same learned value is applied to both datasets.

##### Q200. A dataset contains 1,000 rows and 10 features. You need to inspect it, handle missing values, detect duplicates, examine correlations and prepare it for ML. How would you approach this in a technical interview?

**Answer**

I would first inspect the dataset using `head()`, `shape`, `info()` and `describe()` to understand its structure and data types.

Then I would:

1. Check missing values using `isna().sum()`.
2. Check duplicate records using `duplicated().sum()`.
3. Correct invalid numerical and categorical values.
4. Examine distributions using histograms.
5. Detect potential outliers using boxplots and the IQR method.
6. Examine numerical feature relationships using a correlation heatmap.
7. Separate input features and the target variable.
8. Split the data into training and testing sets.
9. Learn missing-value imputation, categorical encoding and feature scaling from training data.
10. Apply the same fitted transformations to testing data.
11. Verify the final array dimensions and check for remaining invalid values before training the model.

---

## #5 · User · 12/21/2026, 4:59:57 PM

Start Next Phase

---

## #6 · ChatGPT · 12/21/2026, 5:01:01 PM · gpt-6.3-astra-wm

### Phase 3 — AI/ML Fundamentals, Mathematics and Data Preprocessing

#### 1. Artificial Intelligence and Machine Learning Fundamentals

##### Q1. What is Artificial Intelligence (AI)?

Artificial Intelligence is a branch of computer science that enables machines to perform tasks that normally require human intelligence.

These tasks include:

- Learning from experience.
- Understanding language.
- Recognizing objects and faces.
- Reasoning and decision-making.
- Solving problems.
- Planning and prediction.

**Examples**

- Face recognition systems.
- Self-driving vehicles.
- ChatGPT.
- Intelligent surveillance cameras.
- Recommendation systems.

##### Q2. What is Machine Learning (ML)?

Machine Learning is a subset of Artificial Intelligence that enables computers to learn patterns from data and make predictions or decisions without explicitly programming every rule.

**Example**

Suppose we want to identify spam emails.

1. Collect emails labeled as spam and non-spam.
2. Extract useful features from emails.
3. Train a machine learning algorithm.
4. Learn patterns associated with spam.
5. Predict whether a new email is spam.

##### Q3. What is Deep Learning (DL)?

Deep Learning is a subset of Machine Learning that uses artificial neural networks containing multiple layers to learn complex patterns from data.

It can automatically learn useful representations from raw input data.

**Examples**

- Face recognition using deep neural networks.
- Object detection using YOLO.
- Speech recognition.
- Medical image classification.
- Large language models.

##### Q4. What is Generative AI?

Generative AI refers to AI systems that learn patterns and distributions from training data to generate new content.

It can generate:

- Text.
- Images.
- Audio.
- Videos.
- Source code.
- Test cases.

**Examples**

- ChatGPT generating explanations.
- Gemini generating Python test cases.
- Image generation models producing images.

Your TestForge AI project uses generative AI through Gemini to suggest additional test cases and edge cases.

##### Q5. What is the relationship between AI, ML, Deep Learning and Generative AI?

```mermaid
flowchart TD
    A["Artificial Intelligence"] --> B["Machine Learning"]
    A --> C["Rule-based AI and search"]
    B --> D["Traditional ML"]
    B --> E["Deep Learning"]
    D --> F["Decision Trees, KNN, SVM"]
    E --> G["CNNs and Transformers"]
    E --> H["Modern Generative AI"]
    H --> I["Text, image and code generation"]
```

Most modern generative AI systems use deep learning. Generative modeling also existed before modern deep neural networks.

##### Q6. What is the difference between AI, ML, Deep Learning and Generative AI?

| Feature | AI | ML | Deep Learning | Generative AI |
|---|---|---|---|---|
| Meaning | Machine intelligence | Learning from data | Learning using multilayer neural networks | Generating new content |
| Scope | Broadest field | Subset of AI | Subset of ML | AI application category |
| Data requirement | Depends on approach | Varies | Often large | Often large for foundation-model training |
| Feature extraction | Depends on approach | Often manual | Often automatically learned | Learned representations |
| Computational cost | Varies | Generally moderate | Often high | Often high |
| Example | Chess-playing system | Spam classifier | CNN face detector | ChatGPT |

##### Q7. What is the difference between traditional programming and Machine Learning?

| Traditional Programming | Machine Learning |
|---|---|
| Programmer defines rules | Algorithm learns patterns |
| Requires explicit logic | Requires training data and an objective |
| Rules are manually updated | Model can be retrained |
| Suitable for clearly defined problems | Suitable for complex pattern-based problems |
| Example calculator | Example face recognition |

**Traditional programming**

\[
Data+Rules\rightarrow Output
\]

**Machine learning training**

\[
Data+Expected\ Outputs\rightarrow Learned\ Model
\]

**Machine learning prediction**

\[
New\ Data+Learned\ Model\rightarrow Prediction
\]

##### Q8. Why do we need Machine Learning when traditional programming already exists?

Some problems have too many variations to manually define every possible rule.

For example, face recognition must handle:

- Different lighting conditions.
- Different facial expressions.
- Different camera angles.
- Changes in appearance.
- Different distances from the camera.

Machine learning can learn useful patterns from examples and apply them to new observations.

##### Q9. Is every AI system a Machine Learning system?

**No.**

AI also includes techniques such as:

- Rule-based expert systems.
- Search algorithms.
- Knowledge representation.
- Logical reasoning.
- Planning algorithms.

For example, a rule-based system that makes decisions using predefined conditions can be an AI system without learning from data.

##### Q10. Is every Deep Learning system a Machine Learning system?

**Yes.**

Deep Learning is a subset of Machine Learning.

However, algorithms such as KNN, Decision Trees and Linear Regression are machine learning techniques that do not require deep neural networks.

---

### 2. Types of Machine Learning

##### Q11. What are the main types of Machine Learning?

| Learning type | Training information | Objective |
|---|---|---|
| Supervised learning | Labeled data | Predict known target types |
| Unsupervised learning | Unlabeled data | Discover hidden patterns |
| Semi-supervised learning | Small labeled and large unlabeled datasets | Improve learning with limited labels |
| Reinforcement learning | Rewards and penalties | Learn effective actions |

##### Q12. What is supervised learning?

Supervised learning is a type of machine learning in which a model learns from labeled examples containing input features and expected outputs.

Example dataset:

| Study Hours | Attendance | Result |
|---:|---:|---|
| 2 | 50% | Fail |
| 4 | 75% | Pass |
| 6 | 90% | Pass |
| 1 | 40% | Fail |

The model learns the relationship between study hours, attendance and examination results.

**Main types**

- Classification.
- Regression.

**Algorithms**

- Linear Regression.
- Logistic Regression.
- Decision Tree.
- KNN.
- Naive Bayes.
- SVM.
- Random Forest.

##### Q13. What is unsupervised learning?

Unsupervised learning uses data without predefined target labels to discover patterns, groups or relationships.

**Example**

A company has customer information containing:

- Age.
- Income.
- Spending amount.

The model groups customers according to their similarities without being given predefined customer categories.

**Main applications**

- Clustering.
- Association rule mining.
- Dimensionality reduction.
- Certain anomaly detection methods.

**Algorithms**

- K-Means.
- DBSCAN.
- Hierarchical clustering.
- PCA.
- Apriori.

##### Q14. What is semi-supervised learning?

Semi-supervised learning uses a small amount of labeled data together with a larger amount of unlabeled data.

**Example**

A company has:

- 1,000 labeled images.
- 50,000 unlabeled images.

Manually labeling every image would be expensive.

A possible approach is:

1. Train an initial model using labeled images.
2. Predict labels for unlabeled images.
3. Select sufficiently reliable predictions.
4. Add these pseudo-labeled examples to the training process.
5. Retrain the model.

**Advantage:** Reduces manual labeling requirements.

**Limitation:** Incorrect pseudo-labels can reinforce model mistakes.

##### Q15. What is reinforcement learning?

Reinforcement Learning (RL) is a learning approach in which an agent interacts with an environment and learns through rewards and penalties.

The objective is to maximize expected cumulative reward.

```mermaid
flowchart LR
    A["Agent"] -->|Action| B["Environment"]
    B -->|New state and reward| A
```

Important components:

| Component | Meaning |
|---|---|
| Agent | Decision-maker |
| Environment | Surroundings in which the agent operates |
| State | Current situation |
| Action | Decision taken by the agent |
| Reward | Feedback received |
| Policy | Strategy for selecting actions |

**Example:** A robot learns to reach a destination by receiving positive rewards for progress and negative rewards for collisions.

##### Q16. What is the difference between supervised, unsupervised and reinforcement learning?

| Feature | Supervised | Unsupervised | Reinforcement |
|---|---|---|---|
| Labels | Available | Unavailable | Rewards and feedback |
| Objective | Predict outputs | Discover patterns | Maximize cumulative reward |
| Learning method | Learn from examples | Learn from data structure | Learn through interaction |
| Output | Class or numerical value | Groups or relationships | Policy or action |
| Example | Spam detection | Customer segmentation | Robot navigation |
| Algorithm | KNN | K-Means | Q-Learning |

##### Q17. What is classification?

Classification is a supervised learning task in which a model predicts a discrete category.

Examples:

- Spam or non-spam.
- Fraudulent or genuine transaction.
- Person or vehicle.
- Recognized person identity.
- Handwritten digit from 0 to 9.

##### Q18. What are the different types of classification?

| Type | Meaning | Example |
|---|---|---|
| Binary classification | Two possible classes | Spam or non-spam |
| Multiclass classification | More than two classes, one selected | Digit classification |
| Multilabel classification | Multiple labels can apply simultaneously | Image containing a person and a car |

**Important distinction**

- Multiclass — One image belongs to one of several classes.
- Multilabel — One image can belong to multiple classes simultaneously.

##### Q19. What is regression?

Regression is a supervised learning task used to predict a continuous numerical value.

Examples:

- House price prediction.
- Salary prediction.
- Temperature prediction.
- Sales forecasting.
- Electricity consumption prediction.

Common algorithms:

- Linear Regression.
- Decision Tree Regressor.
- Random Forest Regressor.
- Support Vector Regression.

##### Q20. What is the difference between classification and regression?

| Classification | Regression |
|---|---|
| Predicts categories | Predicts numerical quantities |
| Discrete output | Usually continuous output |
| Example pass or fail | Example predicted marks |
| Logistic Regression | Linear Regression |
| Accuracy, Precision, Recall, F1 | MAE, MSE, RMSE, R² |

**Important MCQ:** Logistic Regression is primarily a classification algorithm despite having regression in its name.

##### Q21. What is clustering?

Clustering is an unsupervised learning technique that groups similar data points together.

A useful clustering generally has:

- High similarity within a cluster.
- Low similarity between different clusters.

Examples:

- Customer segmentation.
- Grouping similar documents.
- Image segmentation.
- Grouping flowers using petal measurements.

Algorithms include K-Means, DBSCAN and hierarchical clustering.

##### Q22. What is the difference between classification and clustering?

| Classification | Clustering |
|---|---|
| Supervised learning | Unsupervised learning |
| Requires target labels for training | Does not require target labels for training |
| Predicts predefined categories | Discovers groups |
| Example identify flower species | Group similar flowers |
| KNN, SVM | K-Means, DBSCAN |

Your Digits practical using KNN is a classification problem. Your Iris practical using K-Means is a clustering problem.

##### Q23. What is association rule mining?

Association rule mining discovers items or events that frequently occur together.

Example:

\[
Bread\rightarrow Butter
\]

This indicates that customers purchasing bread may also frequently purchase butter.

Important measures:

- Support.
- Confidence.
- Lift.

Common algorithm: Apriori.

**Applications**

- Market basket analysis.
- Product recommendations.
- Cross-selling.
- Purchasing pattern discovery.

##### Q24. What is anomaly detection?

Anomaly detection identifies unusual observations that differ significantly from expected patterns.

Examples:

- Unusual financial transactions.
- Abnormal network activity.
- Unexpected movement in surveillance footage.
- Faulty sensor readings.

Anomaly detection can be supervised, semi-supervised or unsupervised depending on the available training information.

##### Q25. Identify the appropriate learning type for the following problems.

| Problem | Learning type |
|---|---|
| Predict house prices | Regression |
| Identify spam emails | Classification |
| Group customers by purchasing behavior | Clustering |
| Predict handwritten digits | Multiclass classification |
| Find products frequently purchased together | Association rule mining |
| Teach a robot through rewards | Reinforcement learning |
| Detect unusual sensor measurements without labels | Unsupervised anomaly detection |
| Train using labeled and unlabeled images | Semi-supervised learning |
| Predict employee salary | Regression |
| Detect whether an image contains a vehicle | Binary classification |
| Locate every person in an image | Object detection |

---

### 3. Essential Machine Learning Terminology

##### Q26. What are a dataset, sample, feature, target and label?

Consider the following dataset.

| Age | Study Hours | Attendance | Passed |
|---:|---:|---:|---:|
| 20 | 2 | 60 | 0 |
| 21 | 5 | 85 | 1 |
| 22 | 6 | 90 | 1 |
| 20 | 1 | 40 | 0 |

| Term | Meaning | Example |
|---|---|---|
| Dataset | Complete collection of observations | Entire table |
| Sample | One observation | One student |
| Feature | Input variable | Age, Study Hours, Attendance |
| Target | Variable to predict | Passed |
| Label | Known target value of an observation | 0 or 1 |
| Feature vector | Features of one observation | `[20, 2, 60]` |

##### Q27. What are X and y in Machine Learning?

- `X` represents the input features.
- `y` represents the target variable.

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [20, 21, 22, 20],
    "Hours": [2, 5, 6, 1],
    "Attendance": [60, 85, 90, 40],
    "Passed": [0, 1, 1, 0]
})

X = df.drop(columns=["Passed"])

y = df["Passed"]

print(X.shape)
print(y.shape)
```

**Output**

```text
(4, 3)
(4,)
```

There are four samples and three input features.

Generally:

\[
X.shape=(Number\ of\ samples,Number\ of\ features)
\]

##### Q28. What is the difference between independent and dependent variables?

| Independent variable | Dependent variable |
|---|---|
| Input feature | Target output |
| Usually represented by X | Usually represented by y |
| Used to make predictions | Value being predicted |
| Example house area | Example house price |

##### Q29. What is the difference between an algorithm and a model?

- **Algorithm:** The mathematical procedure used to learn from data.
- **Model:** The result obtained after applying a learning algorithm to training data.

Example:

Linear Regression is an algorithm.

After training, suppose we obtain:

\[
Price=5000\times Area+100000
\]

This learned equation represents a trained model.

##### Q30. What is training?

Training is the process of learning patterns or parameters from training data.

For many supervised learning algorithms:

1. Receive input data.
2. Generate predictions.
3. Calculate prediction error using a loss function.
4. Update model parameters.
5. Repeat until a stopping condition is satisfied.

Different algorithms have different training procedures. For example, KNN primarily stores training examples.

##### Q31. What is inference?

Inference is the process of using a trained model to make predictions on new data.

Example:

A face recognition model is trained using enrolled face samples.

When a new camera image is provided, the model predicts the person's identity.

This prediction process is inference.

##### Q32. What is the difference between training and inference?

| Training | Inference |
|---|---|
| Learns from training examples | Uses the learned model |
| May update parameters | Usually keeps model parameters fixed |
| Often computationally expensive | Often requires low latency |
| Uses training data | Uses new input |
| Example training a face recognizer | Recognizing a captured face |

##### Q33. What are model parameters and hyperparameters?

**Parameters** are values learned from training data.

**Hyperparameters** are configuration values that control the learning process or model structure.

| Algorithm | Parameters learned | Hyperparameters |
|---|---|---|
| Linear Regression | Coefficients and intercept | Whether to fit an intercept |
| Logistic Regression | Weights and bias | Regularization strength |
| KNN | Stored training information | Number of neighbours |
| K-Means | Cluster centroids | Number of clusters |
| Decision Tree | Splitting features and thresholds | Maximum depth |
| Neural Network | Weights and biases | Learning rate, layers, batch size |

##### Q34. What is the difference between parametric and non-parametric models?

| Parametric | Non-parametric |
|---|---|
| Uses a predefined functional form or fixed parameter structure | Model complexity can grow with available data |
| Usually requires a fixed number of parameters for a fixed input dimension | May store or learn increasingly complex structures |
| Often simpler and faster | Often more flexible |
| Linear Regression, Logistic Regression | KNN, unrestricted Decision Trees |

Non-parametric models can still contain parameters and hyperparameters.

##### Q35. What is the difference between instance-based and model-based learning?

| Instance-based learning | Model-based learning |
|---|---|
| Retains training examples | Learns a representation of the relationship |
| Compares new inputs with stored examples | Uses the learned representation |
| Training is often inexpensive | Training may require significant computation |
| Prediction can be expensive | Prediction may be faster |
| Example KNN | Example Linear Regression |

##### Q36. What is lazy learning and eager learning?

- **Lazy learning:** Delays much of the computation until a prediction is requested.
- **Eager learning:** Learns a model before receiving prediction requests.

| Lazy learning | Eager learning |
|---|---|
| KNN | Decision Tree |
| Typically faster fitting | May require longer fitting |
| Typically slower prediction | Often faster prediction |
| Stores training instances | Learns a model structure |

##### Q37. What is generalization?

Generalization is the ability of a trained model to perform well on new, unseen data from the intended application.

Example:

| Model | Training accuracy | Testing accuracy |
|---|---:|---:|
| A | 99% | 72% |
| B | 94% | 92% |

Model B demonstrates better generalization on this test set.

##### Q38. What are overfitting and underfitting?

**Overfitting**

The model learns training data too closely, including noise and accidental patterns.

- High training performance.
- Significantly lower validation performance.
- Often associated with excessive model complexity.

**Underfitting**

The model fails to learn important underlying patterns.

- Poor training performance.
- Poor validation performance.
- Often associated with insufficient model complexity.

| Condition | Training performance | Validation performance |
|---|---|---|
| Underfitting | Low | Low |
| Good fit | High | High |
| Overfitting | Very high | Significantly lower |

##### Q39. What is the bias-variance trade-off?

- **Bias:** Error caused by overly restrictive assumptions or insufficient flexibility.
- **Variance:** Sensitivity of a model to changes in its training dataset.

| Property | High bias | High variance |
|---|---|---|
| Common problem | Underfitting | Overfitting |
| Model complexity | Often too low | Often too high |
| Training error | High | Low |
| Validation error | High | High |
| Possible solution | Improve features or model flexibility | Regularization, more data or simpler model |

The objective is to achieve good generalization by balancing bias and variance.

##### Q40. What is the complete Machine Learning lifecycle?

```mermaid
flowchart TD
    A["Define the problem"] --> B["Collect and validate data"]
    B --> C["Create training and test sets"]
    C --> D["Explore training data"]
    D --> E["Preprocess and engineer features"]
    E --> F["Select and train a model"]
    F --> G["Validate and tune"]
    G --> H{"Performance acceptable?"}
    H -->|No| E
    H -->|Yes| I["Evaluate on held-out test data"]
    I --> J["Deploy the model"]
    J --> K["Monitor performance"]
    K --> L["Retrain when needed"]
    L --> B
```

| Step | Purpose |
|---|---|
| Problem definition | Decide what must be predicted |
| Data collection | Obtain relevant examples |
| Data validation | Check data types, quality and consistency |
| Data splitting | Reserve independent evaluation data |
| EDA | Understand distributions and relationships |
| Preprocessing | Handle missing values, encoding and scaling |
| Feature engineering | Create useful input variables |
| Model training | Learn patterns |
| Validation | Compare and tune models |
| Testing | Estimate final generalization performance |
| Deployment | Make predictions available to users |
| Monitoring | Detect performance degradation |
| Retraining | Update the model when required |

---

### 4. Essential Mathematics and Statistics

#### Mean, Median, Mode, Variance and Standard Deviation

##### Q41. What is the mean?

The mean is the arithmetic average of all observations.

\[
\mu=\frac{\sum_{i=1}^{n}x_i}{n}
\]

Given:

\[
X=[2,4,4,6,9]
\]

\[
Mean=\frac{2+4+4+6+9}{5}
\]

\[
=\frac{25}{5}=\boxed{5}
\]

The mean is sensitive to extreme values.

##### Q42. What is the median?

The median is the middle value after sorting the data.

**Odd number of observations**

\[
[2,4,4,6,9]
\]

Median = **4**.

**Even number of observations**

\[
[2,4,6,8]
\]

\[
Median=\frac{4+6}{2}=\boxed{5}
\]

The median is more resistant to outliers than the mean.

##### Q43. What is the mode?

The mode is the most frequently occurring value.

Given:

\[
[2,4,4,6,9]
\]

Mode = **4**.

A dataset can have multiple modes.

Mode is particularly useful for categorical data.

##### Q44. What is the difference between mean, median and mode?

| Mean | Median | Mode |
|---|---|---|
| Arithmetic average | Middle value | Most frequent value |
| Sensitive to outliers | Resistant to extreme values | Depends on frequency |
| Numerical data | Numerical or ordered data | Numerical and categorical data |
| Average marks | Typical salary | Most common city |

##### Q45. What is variance?

Variance measures how far observations are spread around their mean using squared deviations.

Population variance:

\[
\sigma^2=\frac{\sum_{i=1}^{n}(x_i-\mu)^2}{n}
\]

Sample variance:

\[
s^2=\frac{\sum_{i=1}^{n}(x_i-\bar{x})^2}{n-1}
\]

Higher variance indicates greater spread.

##### Q46. What is standard deviation?

Standard deviation is the square root of variance.

\[
\sigma=\sqrt{\sigma^2}
\]

It measures the spread of observations in the original unit of measurement.

If marks are measured in marks:

- Variance is measured in squared marks.
- Standard deviation is measured in marks.

##### Q47. Calculate the mean, median, mode, variance and standard deviation of `[2, 4, 4, 6, 9]`.

**Step 1 — Mean**

\[
\mu=\frac{2+4+4+6+9}{5}=5
\]

**Step 2 — Median**

Middle element = 4.

**Step 3 — Mode**

Most frequent element = 4.

**Step 4 — Squared deviations**

| \(x\) | \(x-\mu\) | \((x-\mu)^2\) |
|---:|---:|---:|
| 2 | −3 | 9 |
| 4 | −1 | 1 |
| 4 | −1 | 1 |
| 6 | 1 | 1 |
| 9 | 4 | 16 |
| Total | 0 | 28 |

**Step 5 — Population variance**

\[
\sigma^2=\frac{28}{5}=5.6
\]

**Step 6 — Population standard deviation**

\[
\sigma=\sqrt{5.6}=2.366
\]

**Final answer**

| Measure | Value |
|---|---:|
| Mean | 5 |
| Median | 4 |
| Mode | 4 |
| Population variance | 5.6 |
| Population standard deviation | 2.366 |
| Sample variance | 7 |
| Sample standard deviation | 2.646 |

##### Q48. Write a Python program to calculate these statistical measures.

```python
import numpy as np
from statistics import mode

x = np.array([2, 4, 4, 6, 9])

print("Mean:", np.mean(x))
print("Median:", np.median(x))
print("Mode:", mode(x.tolist()))

print("Population variance:", np.var(x))
print("Population SD:", round(np.std(x), 3))

print("Sample variance:", np.var(x, ddof=1))
print("Sample SD:", round(np.std(x, ddof=1), 3))
```

**Output**

```text
Mean: 5.0
Median: 4.0
Mode: 4
Population variance: 5.6
Population SD: 2.366
Sample variance: 7.0
Sample SD: 2.646
```

##### Q49. What happens to mean and variance when a constant is added or multiplied?

Suppose:

\[
Y=aX+b
\]

Then:

\[
Mean(Y)=aMean(X)+b
\]

\[
Variance(Y)=a^2Variance(X)
\]

\[
SD(Y)=|a|SD(X)
\]

Example:

If the original mean is 10 and variance is 4, and

\[
Y=3X+5
\]

Then:

\[
Mean(Y)=3(10)+5=35
\]

\[
Variance(Y)=3^2(4)=36
\]

\[
SD(Y)=\sqrt{36}=6
\]

**Important MCQ:** Adding a constant changes the mean but does not change the variance.

##### Q50. What does a standard deviation of zero indicate?

All observations have the same value.

Example:

\[
[5,5,5,5]
\]

Mean = 5.

Every deviation from the mean is zero.

Therefore:

\[
Variance=0
\]

\[
Standard\ deviation=0
\]

A feature that is constant across all training observations generally provides no information for distinguishing those observations.

---

#### Percentiles, Quartiles and IQR

##### Q51. What is a percentile?

A percentile is a value indicating the relative position of observations in a dataset.

For example, scoring at the 90th percentile means the score is approximately as high as or higher than 90% of the reference scores, depending on the percentile convention.

**Percentage and percentile are different.**

| Percentage | Percentile |
|---|---|
| Proportion of total marks obtained | Relative position among observations |
| 80 marks out of 100 = 80% | 90th percentile indicates a high relative position |

##### Q52. What are quartiles?

Quartiles divide ordered data into four sections.

| Quartile | Percentile | Meaning |
|---|---:|---|
| Q1 | 25th | Lower quartile |
| Q2 | 50th | Median |
| Q3 | 75th | Upper quartile |

##### Q53. What is the Interquartile Range (IQR)?

IQR measures the spread of the middle 50% of observations.

\[
IQR=Q_3-Q_1
\]

It is useful for detecting potential outliers because it is resistant to extreme values.

##### Q54. Detect outliers using IQR for the following dataset.

\[
[2,4,6,8,10,12,14,16,50]
\]

Using the default linear percentile calculation in NumPy:

**Step 1 — Calculate quartiles**

\[
Q_1=6
\]

\[
Q_2=10
\]

\[
Q_3=14
\]

**Step 2 — Calculate IQR**

\[
IQR=14-6=8
\]

**Step 3 — Calculate lower boundary**

\[
Lower=Q_1-1.5(IQR)
\]

\[
=6-1.5(8)=-6
\]

**Step 4 — Calculate upper boundary**

\[
Upper=Q_3+1.5(IQR)
\]

\[
=14+1.5(8)=26
\]

Any value below −6 or above 26 is flagged.

**Answer:** 50 is a potential outlier.

##### Q55. Write a Python program to detect outliers using IQR.

```python
import numpy as np

x = np.array([2, 4, 6, 8, 10, 12, 14, 16, 50])

Q1 = np.percentile(x, 25)
Q3 = np.percentile(x, 75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = x[(x < lower) | (x > upper)]

print(Q1, Q3)
print(IQR)
print(outliers)
```

**Output**

```text
6.0 14.0
8.0
[50]
```

Different textbook quartile conventions can produce slightly different numerical boundaries. Follow the method specified in the question.

---

### 5. Probability and Bayes' Theorem

##### Q56. What is probability?

Probability measures the likelihood of an event occurring.

For equally likely outcomes:

\[
P(A)=\frac{Number\ of\ favourable\ outcomes}
{Total\ number\ of\ outcomes}
\]

Range:

\[
0\leq P(A)\leq1
\]

- Probability 0 represents an impossible event in a finite sample space.
- Probability 1 represents a certain event.

##### Q57. What is the probability of obtaining an even number when rolling a fair die?

Sample space:

\[
S=\{1,2,3,4,5,6\}
\]

Even outcomes:

\[
A=\{2,4,6\}
\]

\[
P(A)=\frac{3}{6}=\boxed{\frac12}
\]

##### Q58. What is the complement rule of probability?

\[
P(A^c)=1-P(A)
\]

Example:

If a classifier makes correct predictions with probability 0.90, the probability of an incorrect prediction is:

\[
1-0.90=0.10
\]

**Answer:** 10%.

##### Q59. What is the addition rule of probability?

\[
P(A\cup B)=P(A)+P(B)-P(A\cap B)
\]

Example:

\[
P(A)=0.6,\quad P(B)=0.5
\]

\[
P(A\cap B)=0.2
\]

Then:

\[
P(A\cup B)=0.6+0.5-0.2
\]

\[
=\boxed{0.9}
\]

##### Q60. What is the difference between independent and mutually exclusive events?

| Independent events | Mutually exclusive events |
|---|---|
| One event does not affect the probability of the other | Both events cannot occur together |
| \(P(A\cap B)=P(A)P(B)\) | \(P(A\cap B)=0\) |
| Results of two independent coin tosses | Getting 2 and 5 on one die roll |

Two mutually exclusive events having positive probabilities cannot be independent.

##### Q61. What is conditional probability?

Conditional probability is the probability of an event occurring when another event is already known to have occurred.

\[
P(A|B)=\frac{P(A\cap B)}{P(B)}
\]

Where:

- \(P(A|B)\) is the probability of A given B.
- \(P(A\cap B)\) is the probability of both events occurring.
- \(P(B)>0\).

##### Q62. A class contains 100 students. Sixty students study ML, and 30 study both ML and AI. Find the probability that a student studies AI given that the student studies ML.

Given:

\[
P(ML)=\frac{60}{100}=0.6
\]

\[
P(AI\cap ML)=\frac{30}{100}=0.3
\]

Using conditional probability:

\[
P(AI|ML)=\frac{P(AI\cap ML)}{P(ML)}
\]

\[
=\frac{0.3}{0.6}=0.5
\]

**Answer:** 50%.

##### Q63. What is Bayes' theorem?

Bayes' theorem calculates the probability of a hypothesis after observing new evidence.

\[
\boxed{P(A|B)=\frac{P(B|A)P(A)}{P(B)}}
\]

| Term | Name | Meaning |
|---|---|---|
| \(P(A)\) | Prior | Initial probability |
| \(P(B\mid A)\) | Likelihood | Probability of evidence given the hypothesis |
| \(P(B)\) | Evidence | Overall probability of the observation |
| \(P(A\mid B)\) | Posterior | Updated probability after observing evidence |

Applications include:

- Spam detection.
- Naive Bayes classification.
- Fault detection.
- Pattern recognition.
- Probabilistic decision-making.

##### Q64. Solve a Bayes' theorem problem involving spam detection.

Suppose:

- 20% of emails are spam.
- 80% of spam emails contain the word “Free.”
- 10% of non-spam emails contain the word “Free.”

Find the probability that an email is spam given that it contains “Free.”

**Step 1 — Given probabilities**

\[
P(S)=0.2
\]

\[
P(N)=0.8
\]

\[
P(F|S)=0.8
\]

\[
P(F|N)=0.1
\]

**Step 2 — Calculate overall probability of Free**

\[
P(F)=P(F|S)P(S)+P(F|N)P(N)
\]

\[
=(0.8)(0.2)+(0.1)(0.8)
\]

\[
=0.16+0.08=0.24
\]

**Step 3 — Apply Bayes' theorem**

\[
P(S|F)=\frac{P(F|S)P(S)}{P(F)}
\]

\[
=\frac{0.8\times0.2}{0.24}
\]

\[
=\frac{0.16}{0.24}=0.6667
\]

**Answer:** Approximately **66.67%**.

##### Q65. A surveillance camera detects 90% of actual intrusions. Only 1% of monitored events are intrusions, and 5% of normal events generate false alerts. If an alert occurs, what is the probability of an actual intrusion?

Given:

\[
P(I)=0.01
\]

\[
P(N)=0.99
\]

\[
P(A|I)=0.90
\]

\[
P(A|N)=0.05
\]

Calculate the total probability of an alert:

\[
P(A)=(0.90)(0.01)+(0.05)(0.99)
\]

\[
=0.009+0.0495=0.0585
\]

Apply Bayes' theorem:

\[
P(I|A)=\frac{0.90\times0.01}{0.0585}
\]

\[
=\frac{0.009}{0.0585}=0.1538
\]

**Answer:** Approximately **15.38%**.

**Easier interpretation using 10,000 events**

| Event | Number |
|---|---:|
| Actual intrusions | 100 |
| Normal events | 9,900 |
| Correct intrusion alerts | 90 |
| False alerts | 495 |
| Total alerts | 585 |

\[
\frac{90}{585}\times100=15.38\%
\]

Although the system detects 90% of actual intrusions, most alerts are false in this example because actual intrusions are rare.

This demonstrates why precision and false-positive rates are important in intelligent surveillance.

---

### 6. Covariance, Correlation and Normal Distribution

##### Q66. What is covariance?

Covariance measures the direction in which two variables change together.

Population covariance:

\[
Cov(X,Y)=\frac{\sum(X_i-\bar X)(Y_i-\bar Y)}{n}
\]

Sample covariance:

\[
Cov_s(X,Y)=\frac{\sum(X_i-\bar X)(Y_i-\bar Y)}{n-1}
\]

| Covariance | Interpretation |
|---|---|
| Positive | Variables tend to increase together |
| Negative | One tends to decrease when the other increases |
| Zero | No linear association |

Covariance depends on the units of the variables.

##### Q67. What is correlation?

Correlation measures the direction and strength of a relationship between variables.

Pearson correlation:

\[
r=\frac{Cov(X,Y)}{\sigma_X\sigma_Y}
\]

The covariance and standard deviations must use compatible conventions.

Range:

\[
-1\leq r\leq1
\]

| Value | Meaning |
|---:|---|
| +1 | Perfect positive linear relationship |
| 0 | No linear relationship |
| −1 | Perfect negative linear relationship |

##### Q68. Calculate covariance and correlation for X = `[1, 2, 3]` and Y = `[2, 4, 6]`.

**Step 1 — Calculate means**

\[
\bar X=\frac{1+2+3}{3}=2
\]

\[
\bar Y=\frac{2+4+6}{3}=4
\]

**Step 2 — Calculate deviations**

| X | Y | \(X-\bar X\) | \(Y-\bar Y\) | Product |
|---:|---:|---:|---:|---:|
| 1 | 2 | −1 | −2 | 2 |
| 2 | 4 | 0 | 0 | 0 |
| 3 | 6 | 1 | 2 | 2 |
| Total | | | | 4 |

**Step 3 — Calculate sample covariance**

\[
Cov_s(X,Y)=\frac{4}{3-1}=2
\]

**Step 4 — Calculate sample standard deviations**

\[
s_X=\sqrt{\frac{1+0+1}{2}}=1
\]

\[
s_Y=\sqrt{\frac{4+0+4}{2}}=2
\]

**Step 5 — Calculate correlation**

\[
r=\frac{2}{1\times2}=1
\]

**Answer**

- Sample covariance = 2.
- Population covariance = \(4/3\).
- Correlation = 1.
- Perfect positive linear relationship.

##### Q69. Write a program to calculate covariance and correlation.

```python
import numpy as np

x = np.array([1, 2, 3])
y = np.array([2, 4, 6])

print(np.cov(x, y))

print(np.corrcoef(x, y))
```

**Output**

```text
[[1. 2.]
 [2. 4.]]

[[1. 1.]
 [1. 1.]]
```

The diagonal of the covariance matrix contains sample variances.

The off-diagonal elements contain sample covariance.

##### Q70. What is the difference between covariance and correlation?

| Covariance | Correlation |
|---|---|
| Indicates direction of linear relationship | Indicates direction and standardized strength |
| Depends on units | Unitless |
| No fixed universal range | Between −1 and +1 |
| Difficult to compare across differently scaled features | Easier to compare |
| Used in covariance matrices and PCA | Used in relationship analysis |

##### Q71. What is a normal distribution?

A normal distribution is a continuous, symmetric, bell-shaped probability distribution.

Important properties:

- Mean, median and mode are equal.
- Symmetric around the mean.
- Total area under the curve is 1.
- Determined by mean and standard deviation.
- Most observations are concentrated near the mean.

##### Q72. What is the 68–95–99.7 rule?

For normally distributed data:

| Range | Approximate observations |
|---|---:|
| Mean ± 1 standard deviation | 68% |
| Mean ± 2 standard deviations | 95% |
| Mean ± 3 standard deviations | 99.7% |

Suppose:

\[
\mu=50,\quad\sigma=10
\]

Then:

- 68% of observations lie between 40 and 60.
- 95% lie between 30 and 70.
- 99.7% lie between 20 and 80.

##### Q73. What is a Z-score?

A Z-score measures how many standard deviations an observation is away from the mean.

\[
Z=\frac{X-\mu}{\sigma}
\]

Given:

\[
X=80,\quad\mu=60,\quad\sigma=10
\]

\[
Z=\frac{80-60}{10}=2
\]

**Answer:** The observation is two standard deviations above the mean.

| Z-score | Meaning |
|---:|---|
| 0 | Equal to mean |
| +1 | One standard deviation above mean |
| −2 | Two standard deviations below mean |
| +3 | Three standard deviations above mean |

A common outlier-detection rule flags observations where \(|Z|>3\), particularly for approximately normal data.

---

### 7. Vectors, Matrices and Distance Measures

##### Q74. What are scalars, vectors, matrices and tensors?

| Term | Meaning | Example |
|---|---|---|
| Scalar | Single value | 5 |
| Vector | One-dimensional numerical collection | `[1, 2, 3]` |
| Matrix | Two-dimensional collection | Dataset |
| Tensor | General multidimensional numerical array | Batch of images |

**AI/ML applications**

- Scalar — Learning rate.
- Vector — Features of one student.
- Matrix — Features of all students.
- Higher-dimensional tensor — Collection of color images.

##### Q75. What is the dot product?

The dot product multiplies corresponding vector elements and adds the results.

\[
A\cdot B=\sum A_iB_i
\]

Given:

\[
A=[1,2,3]
\]

\[
B=[4,5,6]
\]

\[
A\cdot B=1(4)+2(5)+3(6)
\]

\[
=4+10+18=\boxed{32}
\]

Applications include neural network calculations, linear regression and cosine similarity.

##### Q76. What is the magnitude or norm of a vector?

The L2 norm represents the Euclidean length of a vector.

\[
\|A\|_2=\sqrt{\sum A_i^2}
\]

Given:

\[
A=[3,4]
\]

\[
\|A\|_2=\sqrt{3^2+4^2}
\]

\[
=\sqrt{25}=\boxed{5}
\]

##### Q77. What is Euclidean distance?

Euclidean distance is the straight-line distance between two points.

\[
d(A,B)=\sqrt{\sum_{i=1}^{n}(A_i-B_i)^2}
\]

Given:

\[
A=(1,2),\quad B=(4,6)
\]

\[
d=\sqrt{(4-1)^2+(6-2)^2}
\]

\[
=\sqrt{9+16}=\boxed{5}
\]

Applications:

- KNN.
- K-Means.
- Similarity measurement.
- Clustering.

##### Q78. What is Manhattan distance?

Manhattan distance is the sum of absolute differences between corresponding coordinates.

\[
d(A,B)=\sum_{i=1}^{n}|A_i-B_i|
\]

Given:

\[
A=(1,2),\quad B=(4,6)
\]

\[
d=|4-1|+|6-2|
\]

\[
=3+4=\boxed{7}
\]

##### Q79. What is the difference between Euclidean and Manhattan distance?

| Euclidean distance | Manhattan distance |
|---|---|
| Straight-line distance | Sum of coordinate-wise distances |
| L2 distance | L1 distance |
| Uses squared differences | Uses absolute differences |
| More influenced by large coordinate differences | Less influenced by an individual large difference |
| Common in standard K-Means | Can be used in KNN |

##### Q80. What is cosine similarity?

Cosine similarity measures the similarity in direction between two nonzero vectors.

\[
Cosine\ Similarity=
\frac{A\cdot B}{\|A\|\|B\|}
\]

| Value | Meaning |
|---:|---|
| 1 | Same direction |
| 0 | Perpendicular vectors |
| −1 | Opposite directions |

It is useful when vector direction is more important than magnitude.

Applications:

- Document similarity.
- Recommendation systems.
- Text embeddings.
- Face embedding comparisons.
- Semantic search.

##### Q81. Calculate cosine similarity between A = `[1, 2]` and B = `[2, 4]`.

**Step 1 — Dot product**

\[
A\cdot B=1(2)+2(4)=10
\]

**Step 2 — Magnitudes**

\[
\|A\|=\sqrt{1^2+2^2}=\sqrt5
\]

\[
\|B\|=\sqrt{2^2+4^2}=\sqrt{20}
\]

**Step 3 — Cosine similarity**

\[
\frac{10}{\sqrt5\times\sqrt{20}}
\]

\[
=\frac{10}{10}=\boxed{1}
\]

The vectors have different magnitudes but the same direction.

##### Q82. Write a program to calculate Euclidean distance, Manhattan distance and cosine similarity.

```python
import numpy as np

a = np.array([1, 2])
b = np.array([2, 4])

euclidean = np.linalg.norm(a - b)

manhattan = np.sum(np.abs(a - b))

cosine = np.dot(a, b) / (
    np.linalg.norm(a) * np.linalg.norm(b)
)

print(round(euclidean, 3))
print(manhattan)
print(round(cosine, 3))
```

**Output**

```text
2.236
3
1.0
```

All three calculations require O(n) arithmetic operations for vectors containing n elements.

Cosine similarity is mathematically undefined if either vector has zero magnitude.

##### Q83. Why is cosine similarity useful in modern face recognition systems?

Modern face recognition models can convert a face image into a numerical feature vector called an embedding.

The system can:

1. Generate an embedding for an enrolled face.
2. Generate an embedding for a new face.
3. Compare the embeddings using cosine similarity.
4. Apply a validated decision threshold.
5. Accept or reject a possible match.

Your current Face Recognition System uses LBPH distance-based matching. Embedding-based similarity would be a possible future improvement.

---

### 8. Loss Functions and Gradient Descent

##### Q84. What is a loss function?

A loss function measures the difference between a model's prediction and the expected output.

During training, many algorithms attempt to minimize a loss function.

| Problem | Common loss function |
|---|---|
| Regression | Mean Squared Error |
| Regression with extreme errors | Mean Absolute Error or Huber loss |
| Binary classification | Binary cross-entropy |
| Multiclass classification | Categorical cross-entropy |
| SVM classification | Hinge loss |

##### Q85. What is the difference between a loss function and a cost function?

- A loss function often measures error for an individual observation.
- A cost or objective function often aggregates losses over multiple observations and may include regularization.

The terminology is sometimes used interchangeably.

\[
Cost=\frac{1}{n}\sum_{i=1}^{n}Loss_i
\]

##### Q86. What is Mean Squared Error (MSE)?

MSE calculates the average squared difference between actual and predicted values.

\[
MSE=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2
\]

Given:

| Actual | Predicted | Error | Squared error |
|---:|---:|---:|---:|
| 3 | 2 | 1 | 1 |
| 5 | 5 | 0 | 0 |
| 7 | 9 | −2 | 4 |

\[
MSE=\frac{1+0+4}{3}
\]

\[
=\boxed{1.667}
\]

Squaring prevents positive and negative errors from cancelling each other and penalizes large errors more strongly.

##### Q87. What is Mean Absolute Error (MAE)?

MAE calculates the average absolute difference between actual and predicted values.

\[
MAE=\frac{1}{n}\sum|y_i-\hat y_i|
\]

Using the previous example:

\[
MAE=\frac{|1|+|0|+|-2|}{3}
\]

\[
=\frac{3}{3}=\boxed{1}
\]

MAE is generally less sensitive to extreme prediction errors than MSE.

##### Q88. What is binary cross-entropy loss?

Binary cross-entropy measures the error between a true binary label and its predicted probability.

\[
L=-[y\ln(p)+(1-y)\ln(1-p)]
\]

Where:

- \(y\) is the actual label, either 0 or 1.
- \(p\) is the predicted probability of class 1.

If \(y=1\):

\[
L=-\ln(p)
\]

If \(y=0\):

\[
L=-\ln(1-p)
\]

##### Q89. Calculate binary cross-entropy when the actual label is 1.

**Case 1 — Predicted probability = 0.8**

\[
L=-\ln(0.8)
\]

\[
=\boxed{0.2231}
\]

**Case 2 — Predicted probability = 0.2**

\[
L=-\ln(0.2)
\]

\[
=\boxed{1.6094}
\]

The model receives a larger penalty when it confidently predicts the wrong class.

##### Q90. What is gradient descent?

Gradient descent is an optimization algorithm used to minimize a loss function by repeatedly updating model parameters.

Update formula:

\[
\boxed{\theta_{new}=\theta_{old}-\alpha
\frac{\partial J}{\partial\theta}}
\]

Where:

| Symbol | Meaning |
|---|---|
| \(\theta\) | Model parameter |
| \(\alpha\) | Learning rate |
| \(J\) | Cost function |
| \(\frac{\partial J}{\partial\theta}\) | Gradient of the cost |

##### Q91. How does gradient descent work?

1. Initialize weights and biases.
2. Calculate model predictions.
3. Calculate the loss.
4. Compute the gradient of the loss.
5. Update parameters in the opposite direction of the gradient.
6. Repeat until a stopping condition is satisfied.

The gradient points in the direction of steepest local increase. Moving in the opposite direction with an appropriate step can reduce the loss.

##### Q92. Solve one iteration of gradient descent.

Given:

\[
J(w)=(w-3)^2
\]

Initial weight:

\[
w=0
\]

Learning rate:

\[
\alpha=0.1
\]

**Step 1 — Calculate the derivative**

\[
\frac{dJ}{dw}=2(w-3)
\]

**Step 2 — Substitute the initial weight**

\[
Gradient=2(0-3)=-6
\]

**Step 3 — Update the weight**

\[
w_{new}=w-\alpha(Gradient)
\]

\[
=0-0.1(-6)
\]

\[
=\boxed{0.6}
\]

**Step 4 — Calculate new loss**

\[
J(0.6)=(0.6-3)^2
\]

\[
=(-2.4)^2=5.76
\]

| Iteration | Weight | Loss |
|---:|---:|---:|
| Initial | 0 | 9 |
| 1 | 0.6 | 5.76 |
| 2 | 1.08 | 3.6864 |
| 3 | 1.464 | 2.3593 |

The weight gradually approaches 3, where the loss is zero.

##### Q93. Write a Python program to implement basic gradient descent.

```python
w = 0.0

learning_rate = 0.1

for i in range(3):

    gradient = 2 * (w - 3)

    w = w - learning_rate * gradient

    loss = (w - 3) ** 2

    print(
        round(w, 3),
        round(loss, 4)
    )
```

**Output**

```text
0.6 5.76
1.08 3.6864
1.464 2.3593
```

For this single-parameter example, t iterations require O(t) time and O(1) auxiliary space.

##### Q94. What is the learning rate?

The learning rate is a hyperparameter that controls the size of each parameter update.

| Learning rate | Effect |
|---|---|
| Too small | Very slow learning |
| Appropriate | Stable progress toward a minimum |
| Too large | May overshoot or oscillate |
| Extremely large | May cause divergence |

A larger learning rate does not automatically produce faster successful training.

##### Q95. What is convergence?

Convergence occurs when an optimization process approaches a stable solution.

Possible stopping conditions include:

- Loss changes become very small.
- Gradients become sufficiently small.
- Parameter updates become negligible.
- Maximum iterations are reached.
- Validation performance stops improving.

Convergence does not guarantee that the best possible global solution has been found.

##### Q96. What are the different types of gradient descent?

| Type | Data used per update | Advantages | Limitations |
|---|---|---|---|
| Batch Gradient Descent | Entire training dataset | Stable gradient | Expensive for large datasets |
| Stochastic Gradient Descent | One sample | Frequent updates | Noisy gradient |
| Mini-Batch Gradient Descent | Small group of samples | Efficient and balanced | Requires batch-size selection |

Mini-batch gradient descent is widely used in deep learning.

##### Q97. What is the difference between epoch, batch size and iteration?

- **Epoch:** One complete pass through the training dataset.
- **Batch size:** Number of samples processed together.
- **Iteration:** One parameter-update step, assuming one update per batch.

Example:

- Training samples = 1,000.
- Batch size = 100.
- Epochs = 10.

\[
Iterations\ per\ epoch=\frac{1000}{100}=10
\]

\[
Total\ iterations=10\times10=\boxed{100}
\]

##### Q98. A dataset contains 1,050 samples, batch size is 100 and training runs for five epochs. Calculate the number of iterations.

Assume the final incomplete batch is retained.

\[
Iterations\ per\ epoch=
\left\lceil\frac{1050}{100}\right\rceil
\]

\[
=\lceil10.5\rceil=11
\]

\[
Total\ iterations=11\times5=\boxed{55}
\]

---

### 9. Data Preprocessing and Exploratory Data Analysis

##### Q99. What is data preprocessing?

Data preprocessing is the process of converting raw data into a suitable format for analysis and machine learning.

Major steps:

- Data cleaning.
- Missing-value handling.
- Duplicate removal.
- Data type correction.
- Outlier handling.
- Categorical encoding.
- Feature scaling.
- Feature engineering.
- Dimensionality reduction where appropriate.

##### Q100. Why is data preprocessing important?

Raw datasets may contain:

- Missing values.
- Duplicate observations.
- Incorrect values.
- Different measurement units.
- Inconsistent categories.
- Outliers.
- Irrelevant features.

Proper preprocessing can improve:

- Data quality.
- Training stability.
- Model performance.
- Computational efficiency.
- Generalization.
- Reliability of evaluation.

##### Q101. What is Exploratory Data Analysis (EDA)?

EDA is the process of examining and understanding data before building a model.

Its objectives include:

- Understanding dataset structure.
- Identifying missing values.
- Understanding feature distributions.
- Detecting outliers.
- Examining correlations.
- Identifying class imbalance.
- Discovering potentially useful features.

##### Q102. What steps would you follow to perform EDA using Python?

```python
import pandas as pd

df = pd.DataFrame({
    "Age": [20, 21, 22, None, 25],
    "Marks": [70, 80, 85, 90, 95],
    "Passed": [0, 1, 1, 1, 1]
})

print(df.head())

print(df.shape)

df.info()

print(df.describe())

print(df.isnull().sum())

print(df.duplicated().sum())

print(df["Passed"].value_counts())

print(df.corr(numeric_only=True))
```

Important observations from this example:

- Five records and three columns.
- One missing Age value.
- No duplicate rows.
- Four positive labels and one negative label.

For predictive ML, detailed exploratory decisions should primarily be based on the training data.

##### Q103. What are the different types of data in Machine Learning?

```mermaid
flowchart TD
    A["Data"] --> B["Numerical"]
    A --> C["Categorical"]
    B --> D["Discrete"]
    B --> E["Continuous"]
    C --> F["Nominal"]
    C --> G["Ordinal"]
    D --> H["Number of students"]
    E --> I["Height or temperature"]
    F --> J["City or color"]
    G --> K["Low, medium, high"]
```

| Type | Meaning | Example |
|---|---|---|
| Discrete | Countable numerical values | Number of vehicles |
| Continuous | Numerical measurements | Height, weight |
| Nominal | Categories without natural order | City, blood group |
| Ordinal | Categories with meaningful order | Poor, average, good |

##### Q104. Is every numerical column a numerical feature?

**No.**

Some numbers represent identifiers or categories.

Examples:

- Student enrollment number.
- Postal code.
- Employee ID.
- Phone number.
- Vehicle registration number.

Performing mathematical calculations on these identifiers usually has no useful interpretation.

Their treatment depends on their actual meaning.

##### Q105. What are noisy data and inconsistent data?

- **Noisy data:** Contains random errors or unwanted variation.
- **Inconsistent data:** Represents equivalent information using different formats or values.

Examples:

| Problem | Example |
|---|---|
| Noise | Random sensor fluctuations |
| Invalid value | Age = −20 |
| Inconsistent category | Pune, PUNE, pune |
| Inconsistent unit | Height recorded in centimeters and meters |
| Duplicate | Same transaction recorded twice |

---

### 10. Handling Missing Values, Duplicates and Outliers

##### Q106. What are the different types of missing data?

| Type | Full form | Meaning |
|---|---|---|
| MCAR | Missing Completely At Random | Missingness is independent of observed and missing values |
| MAR | Missing At Random | Missingness can be explained by observed information |
| MNAR | Missing Not At Random | Missingness still depends on the missing information itself |

Examples:

- MCAR — Random data loss caused by an unrelated recording failure.
- MAR — Age entries are missing more frequently in a known customer group.
- MNAR — People with unusually high salaries are less willing to disclose their salary.

##### Q107. What are the different techniques for handling missing values?

| Technique | Suitable situation |
|---|---|
| Remove rows | Few incomplete records and acceptable information loss |
| Remove columns | Feature is largely unavailable and has limited usefulness |
| Mean imputation | Numerical feature without major outliers |
| Median imputation | Skewed numerical feature |
| Mode imputation | Categorical feature |
| Constant imputation | Meaningful default such as Unknown |
| KNN imputation | Similar observations can help estimate missing values |
| Missing indicator | Whether a value is missing may itself contain information |

##### Q108. Why is median imputation preferred when data contains outliers?

Consider:

\[
[20,22,24,26,1000]
\]

Mean:

\[
\frac{20+22+24+26+1000}{5}
\]

\[
=\frac{1092}{5}=218.4
\]

Median:

\[
24
\]

The mean is strongly influenced by 1000. The median remains representative of most values.

##### Q109. How do you perform missing-value imputation using Scikit-learn?

Use `SimpleImputer`.

```python
import numpy as np
from sklearn.impute import SimpleImputer

X_train = np.array([
    [20],
    [np.nan],
    [30],
    [40]
])

X_test = np.array([
    [np.nan],
    [100]
])

imputer = SimpleImputer(strategy="median")

train_clean = imputer.fit_transform(X_train)

test_clean = imputer.transform(X_test)

print(train_clean.ravel())
print(test_clean.ravel())
```

**Output**

```text
[20. 30. 30. 40.]
[ 30. 100.]
```

The training median is 30.

The same value is used to fill missing observations in both datasets.

Important strategies:

```python
SimpleImputer(strategy="mean")

SimpleImputer(strategy="median")

SimpleImputer(strategy="most_frequent")

SimpleImputer(strategy="constant", fill_value=0)
```

##### Q110. Should missing target values be filled using the mean or mode?

Generally, no.

The target represents the correct answer that a supervised model must learn.

Artificially filling unknown target values can introduce incorrect labels.

Possible approaches include:

- Recovering the correct labels.
- Excluding unlabeled observations from ordinary supervised training.
- Using a suitable semi-supervised learning technique.

##### Q111. Why should duplicate records be handled before train-test splitting?

Suppose the same image or transaction appears in both training and testing data.

The model may recognize an observation it has already seen, resulting in misleadingly high test performance.

However, repeated observations are not always errors.

For example, two customers may legitimately purchase the same product at the same price.

Use identifiers, timestamps and domain knowledge to distinguish genuine repeated observations from accidental duplicates.

##### Q112. What is an outlier?

An outlier is an observation that differs substantially from the majority of observations.

Example:

\[
[10,12,14,16,18,500]
\]

500 is a potential outlier.

Possible causes:

- Measurement errors.
- Data entry mistakes.
- Rare but genuine observations.
- Fraudulent activity.
- Sensor malfunction.

##### Q113. What are different methods of detecting outliers?

| Method | Working principle |
|---|---|
| IQR | Detect values outside quartile-based boundaries |
| Z-score | Measure distance from mean in standard deviations |
| Boxplot | Visually identify extreme observations |
| Scatter plot | Identify isolated points |
| Isolation Forest | Identify observations that are easy to isolate |
| DBSCAN | Can identify low-density observations as noise |

##### Q114. What is the difference between IQR and Z-score outlier detection?

| IQR | Z-score |
|---|---|
| Uses quartiles | Uses mean and standard deviation |
| More resistant to extreme values | Sensitive to extreme values |
| Useful for skewed data | Commonly used for approximately normal data |
| Threshold usually 1.5 × IQR | Common threshold is absolute Z-score greater than 3 |

##### Q115. How can outliers be handled?

- Correct invalid measurements.
- Remove confirmed erroneous observations.
- Cap extreme values using suitable boundaries.
- Apply appropriate transformations.
- Use robust scaling.
- Use models less sensitive to outliers.
- Retain genuine rare observations when they are important.

##### Q116. Write a program to cap extreme observations using IQR.

```python
import numpy as np

x = np.array([2, 4, 6, 8, 10, 12, 14, 16, 50])

Q1, Q3 = np.percentile(x, [25, 75])

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

result = np.clip(x, lower, upper)

print(result)
```

**Output**

```text
[ 2.  4.  6.  8. 10. 12. 14. 16. 26.]
```

The value 50 is capped at 26.

In a predictive application, calculate the boundaries using training data and reuse them for future observations. Capping should have a valid justification.

##### Q117. Should outliers always be removed?

**No.**

In applications such as fraud detection, equipment failure detection and surveillance anomaly detection, unusual observations may represent exactly what the model needs to identify.

Removing them without investigation could eliminate valuable information.

---

### 11. Categorical Data Encoding

##### Q118. What is encoding? Why is it required?

Encoding converts categorical information into a numerical representation that machine learning algorithms can process.

Example:

```text
Red, Green, Blue
```

Many standard ML algorithms operate on numerical input features, so categorical information requires an appropriate numerical representation.

##### Q119. What are the main types of categorical encoding?

- Label encoding.
- Ordinal encoding.
- One-hot encoding.
- Binary mapping.
- Frequency encoding.

For this assessment, give the highest priority to label encoding, ordinal encoding and one-hot encoding.

##### Q120. What is Label Encoding?

Label encoding assigns a numerical identifier to each class.

Example:

| Target label | Encoded value |
|---|---:|
| Cat | 0 |
| Dog | 1 |
| Horse | 2 |

```python
from sklearn.preprocessing import LabelEncoder

y = ["Dog", "Cat", "Horse", "Dog"]

encoder = LabelEncoder()

encoded = encoder.fit_transform(y)

print(encoded)

print(encoder.classes_)

print(encoder.inverse_transform(encoded))
```

**Output**

```text
[1 0 2 1]

['Cat' 'Dog' 'Horse']

['Dog' 'Cat' 'Horse' 'Dog']
```

`LabelEncoder` is designed for encoding target labels.

##### Q121. Why should `LabelEncoder` generally be avoided for nominal input features?

Suppose:

| City | Encoded value |
|---|---:|
| Delhi | 0 |
| Pune | 1 |
| Surat | 2 |

A distance-based model can interpret these values as having meaningful distances.

\[
Distance(Delhi,Surat)=2
\]

\[
Distance(Delhi,Pune)=1
\]

The city names do not naturally possess this numerical relationship.

Use one-hot encoding for ordinary nominal input features unless there is a justified alternative.

##### Q122. What is ordinal encoding?

Ordinal encoding assigns numerical values according to a meaningful category order.

Example:

| Size | Encoded value |
|---|---:|
| Small | 0 |
| Medium | 1 |
| Large | 2 |

```python
from sklearn.preprocessing import OrdinalEncoder

X = [
    ["High"],
    ["Low"],
    ["Medium"]
]

encoder = OrdinalEncoder(
    categories=[["Low", "Medium", "High"]]
)

result = encoder.fit_transform(X)

print(result)
```

**Output**

```text
[[2.]
 [0.]
 [1.]]
```

The order is explicitly provided because alphabetical order may not represent the intended ranking.

##### Q123. What is One-Hot Encoding?

One-hot encoding creates a separate binary column for each category.

Original data:

| City |
|---|
| Delhi |
| Pune |
| Surat |
| Pune |

Encoded data:

| Delhi | Pune | Surat |
|---:|---:|---:|
| 1 | 0 | 0 |
| 0 | 1 | 0 |
| 0 | 0 | 1 |
| 0 | 1 | 0 |

Advantages:

- Avoids artificial numerical ordering.
- Suitable for nominal features.
- Easy to understand.

Disadvantages:

- Can create many columns.
- Can increase memory usage.
- May cause high dimensionality for features with thousands of categories.

##### Q124. How do you perform One-Hot Encoding using Scikit-learn?

```python
from sklearn.preprocessing import OneHotEncoder

X_train = [
    ["Delhi"],
    ["Pune"],
    ["Surat"]
]

X_test = [
    ["Pune"],
    ["Vadodara"]
]

encoder = OneHotEncoder(
    handle_unknown="ignore",
    sparse_output=False
)

encoder.fit(X_train)

print(encoder.get_feature_names_out(["City"]))

print(encoder.transform(X_test))
```

**Output**

```text
['City_Delhi' 'City_Pune' 'City_Surat']

[[0. 1. 0.]
 [0. 0. 0.]]
```

Vadodara was absent from the training dataset.

`handle_unknown="ignore"` allows the encoder to handle this unseen category by producing zeros for its encoded columns.

##### Q125. What is the difference between LabelEncoder, OrdinalEncoder and OneHotEncoder?

| Property | LabelEncoder | OrdinalEncoder | OneHotEncoder |
|---|---|---|---|
| Main purpose | Target labels | Ordered categorical features | Nominal categorical features |
| Typical input | 1D | 2D | 2D |
| Output | Integer class IDs | Ordered numerical codes | Binary indicator columns |
| Example | Cat, Dog | Low, Medium, High | Delhi, Pune, Surat |
| Creates extra columns | No | No | Yes |

##### Q126. What is the dummy variable trap?

The dummy variable trap occurs when all dummy columns of a categorical feature are included along with an intercept, creating perfect multicollinearity in an ordinary linear model.

Example:

\[
Delhi+Pune+Surat=1
\]

One dummy column can be calculated from the remaining columns.

Possible solution:

```python
from sklearn.preprocessing import OneHotEncoder

encoder = OneHotEncoder(drop="first")
```

With three categories, two output columns remain.

Dropping a category is useful in certain regression settings, but it is not compulsory for all models.

##### Q127. What happens if a dataset contains 1,000 unique cities and we apply one-hot encoding?

It may generate 1,000 additional indicator columns.

Possible problems:

- High dimensionality.
- Increased memory consumption.
- Increased training time.
- Sparse representations.
- Increased overfitting risk.

Possible solutions:

- Group rare categories.
- Use sparse representations.
- Use frequency-based encoding where appropriate.
- Use algorithms supporting categorical features.
- Use carefully designed target encoding with leakage prevention.

##### Q128. Which encoding method should be used for the following features?

| Feature | Appropriate encoding |
|---|---|
| City | One-hot encoding |
| Department | One-hot encoding |
| Product color | One-hot encoding |
| Education level | Ordinal encoding |
| Customer satisfaction | Ordinal encoding |
| Low, medium, high | Ordinal encoding |
| Yes or No | Binary mapping |
| Target flower species | Label encoding if numerical labels are needed |
| Titanic Embarked | One-hot encoding |
| Titanic Survived | Existing binary target can be retained |

---

### 12. Feature Scaling

##### Q129. What is feature scaling?

Feature scaling transforms numerical features to comparable scales.

Example:

| Age | Salary |
|---:|---:|
| 20 | 20,000 |
| 25 | 50,000 |
| 30 | 80,000 |

Salary contains much larger numerical values than age.

Without scaling, salary can dominate distance calculations even when both features are important.

##### Q130. Why is feature scaling important in KNN and K-Means?

Both algorithms commonly use distance measurements.

Consider three observations:

| Point | Age | Salary |
|---|---:|---:|
| Query | 25 | 50,000 |
| A | 26 | 60,000 |
| B | 40 | 50,100 |

Distance from Query to A:

\[
\sqrt{(26-25)^2+(60000-50000)^2}
\]

\[
=\sqrt{1+100000000}\approx10000
\]

Distance from Query to B:

\[
\sqrt{(40-25)^2+(50100-50000)^2}
\]

\[
=\sqrt{225+10000}\approx101.12
\]

The salary difference dominates the distance.

Scaling prevents the measurement units alone from controlling the result.

##### Q131. What is normalization?

In the context of feature scaling, normalization commonly refers to Min-Max scaling.

It transforms values into a specified range, usually 0 to 1.

\[
\boxed{X'=\frac{X-X_{min}}{X_{max}-X_{min}}}
\]

##### Q132. Perform Min-Max normalization on `[10, 20, 30, 40, 50]`.

Given:

\[
Min=10,\quad Max=50
\]

\[
Range=50-10=40
\]

| Original value | Calculation | Normalized value |
|---:|---|---:|
| 10 | `(10−10)/40` | 0 |
| 20 | `(20−10)/40` | 0.25 |
| 30 | `(30−10)/40` | 0.50 |
| 40 | `(40−10)/40` | 0.75 |
| 50 | `(50−10)/40` | 1 |

**Answer**

\[
[0,0.25,0.5,0.75,1]
\]

##### Q133. How do you normalize data into a range other than 0 to 1?

General formula:

\[
X'=a+\frac{(X-X_{min})(b-a)}
{X_{max}-X_{min}}
\]

Where \([a,b]\) is the required range.

Example:

Normalize 30 from the original range `[10, 50]` into `[-1, 1]`.

\[
X'=-1+\frac{(30-10)(1-(-1))}{50-10}
\]

\[
=-1+\frac{20(2)}{40}
\]

\[
=-1+1=\boxed{0}
\]

##### Q134. What is standardization?

Standardization transforms values using the feature mean and standard deviation.

\[
\boxed{Z=\frac{X-\mu}{\sigma}}
\]

For a nonconstant training feature:

- Mean becomes approximately 0.
- Population standard deviation becomes approximately 1.
- Values can be positive or negative.
- There is no fixed minimum or maximum.

##### Q135. Perform standardization on `[10, 20, 30, 40, 50]`.

**Step 1 — Calculate mean**

\[
\mu=\frac{10+20+30+40+50}{5}=30
\]

**Step 2 — Calculate variance**

\[
\sigma^2=
\frac{(-20)^2+(-10)^2+0^2+10^2+20^2}{5}
\]

\[
=\frac{400+100+0+100+400}{5}
\]

\[
=200
\]

**Step 3 — Calculate standard deviation**

\[
\sigma=\sqrt{200}=14.142
\]

**Step 4 — Calculate standardized values**

| Original | Calculation | Standardized |
|---:|---|---:|
| 10 | `(10−30)/14.142` | −1.414 |
| 20 | `(20−30)/14.142` | −0.707 |
| 30 | `(30−30)/14.142` | 0 |
| 40 | `(40−30)/14.142` | 0.707 |
| 50 | `(50−30)/14.142` | 1.414 |

**Answer**

\[
[-1.414,-0.707,0,0.707,1.414]
\]

##### Q136. What is Robust Scaling?

Robust scaling uses the median and the interquartile range.

\[
\boxed{X'=\frac{X-Median}{Q_3-Q_1}}
\]

It is less sensitive to extreme values than Min-Max scaling and standardization.

##### Q137. Perform Robust Scaling on `[10, 20, 30, 40, 50]`.

Given:

\[
Median=30
\]

\[
Q_1=20,\quad Q_3=40
\]

\[
IQR=40-20=20
\]

| Value | Calculation | Result |
|---:|---|---:|
| 10 | `(10−30)/20` | −1 |
| 20 | `(20−30)/20` | −0.5 |
| 30 | `(30−30)/20` | 0 |
| 40 | `(40−30)/20` | 0.5 |
| 50 | `(50−30)/20` | 1 |

**Answer**

\[
[-1,-0.5,0,0.5,1]
\]

##### Q138. What is the difference between normalization, standardization and Robust Scaling?

| Feature | Min-Max Scaling | Standardization | Robust Scaling |
|---|---|---|---|
| Formula | \((x-min)/(max-min)\) | \((x-\mu)/\sigma\) | \((x-median)/IQR\) |
| Uses | Minimum and maximum | Mean and SD | Median and IQR |
| Output range | Usually 0 to 1 for training data | No fixed range | No fixed range |
| Outlier sensitivity | High | Sensitive | Lower |
| Center | No required center | Mean becomes 0 | Median becomes 0 |
| Scikit-learn class | `MinMaxScaler` | `StandardScaler` | `RobustScaler` |
| Suitable for | Bounded feature transformation | Many distance-based and gradient-based models | Outlier-heavy numerical data |

##### Q139. Write a program to apply all three scaling techniques using Scikit-learn.

```python
import numpy as np

from sklearn.preprocessing import (
    MinMaxScaler,
    StandardScaler,
    RobustScaler
)

X_train = np.array([
    [10],
    [20],
    [30],
    [40],
    [50]
])

X_test = np.array([[60]])

scalers = [
    MinMaxScaler(),
    StandardScaler(),
    RobustScaler()
]

for scaler in scalers:

    train = scaler.fit_transform(X_train)

    test = scaler.transform(X_test)

    print(type(scaler).__name__)

    print(train.ravel().round(3).tolist())

    print(test.ravel().round(3).tolist())
```

**Verified output**

```text
MinMaxScaler
[0.0, 0.25, 0.5, 0.75, 1.0]
[1.25]

StandardScaler
[-1.414, -0.707, 0.0, 0.707, 1.414]
[2.121]

RobustScaler
[-1.0, -0.5, 0.0, 0.5, 1.0]
[1.5]
```

##### Q140. Can MinMaxScaler produce a value greater than 1?

**Yes.**

Suppose the training minimum is 10 and the training maximum is 50.

A new test observation has value 60.

\[
X'=\frac{60-10}{50-10}
\]

\[
=\frac{50}{40}=\boxed{1.25}
\]

Min-Max scaling maps the fitted training range to the selected output range. New observations outside the training range can produce values outside it.

`MinMaxScaler(clip=True)` can clip transformed values to the selected range when required.

##### Q141. Does standardization convert every dataset into a normal distribution?

**No.**

Standardization changes the center and scale of the distribution.

It does not automatically change a skewed distribution into a normal distribution.

A heavily right-skewed feature generally remains right-skewed after standardization.

##### Q142. What is the difference between `Normalizer` and `MinMaxScaler`?

This is an important Scikit-learn MCQ.

| Normalizer | MinMaxScaler |
|---|---|
| Operates on individual samples | Operates on individual features |
| Scales each row to a chosen unit norm | Scales each column using training minimum and maximum |
| Useful for direction-based similarity | Useful for comparable feature ranges |

Example of L2 normalization:

\[
X=[3,4]
\]

\[
\|X\|=\sqrt{3^2+4^2}=5
\]

\[
X'=[3/5,4/5]=[0.6,0.8]
\]

```python
from sklearn.preprocessing import Normalizer

X = [[3, 4]]

print(Normalizer().fit_transform(X))
```

**Output**

```text
[[0.6 0.8]]
```

##### Q143. Which ML algorithms require feature scaling?

| Algorithm | Scaling importance | Reason |
|---|---|---|
| KNN | Very high | Distance calculation |
| K-Means | Very high | Centroid distance |
| SVM | High | Margin and kernel calculations |
| Logistic Regression | Usually important | Optimization and regularization |
| Linear Regression | Useful, particularly with gradient descent or regularization | Numerical conditioning |
| Neural Networks | Usually important | Training stability |
| PCA | Usually important for differently scaled features | Variance sensitivity |
| DBSCAN | High when using distance | Neighbourhood distances |
| Decision Tree | Usually unnecessary | Threshold-based splitting |
| Random Forest | Usually unnecessary | Tree-based decisions |
| Gaussian Naive Bayes | Generally unnecessary for ordinary feature scaling | Per-feature distribution modeling |

##### Q144. Why do Decision Trees and Random Forests generally not require feature scaling?

Decision Trees select splits based on feature thresholds and the ordering of values.

Suppose the original decision is:

```text
Age < 30
```

After a strictly increasing scaling transformation, an equivalent threshold can separate the same observations.

The relative ordering is preserved.

Therefore, ordinary feature scaling generally does not change the underlying tree partitions.

---

### 13. Feature Engineering, Selection and Extraction

##### Q145. What is feature engineering?

Feature engineering is the process of creating or transforming input features to make useful patterns easier for a model to learn.

Examples:

| Original data | Engineered feature |
|---|---|
| Date of birth | Age |
| Purchase history | Average transaction amount |
| Timestamp | Hour, day, month |
| Height and weight | BMI |
| Titanic SibSp and Parch | Family size |
| Image pixels | Texture or edge descriptors |

##### Q146. Write a program to create new features using Titanic-style data.

```python
import pandas as pd

df = pd.DataFrame({
    "SibSp": [1, 0, 2],
    "Parch": [0, 0, 1]
})

df["FamilySize"] = (
    df["SibSp"] + df["Parch"] + 1
)

df["IsAlone"] = (
    df["FamilySize"] == 1
).astype(int)

print(df)
```

**Output**

| SibSp | Parch | FamilySize | IsAlone |
|---:|---:|---:|---:|
| 1 | 0 | 2 | 0 |
| 0 | 0 | 1 | 1 |
| 2 | 1 | 4 | 0 |

- `SibSp` represents siblings or spouses.
- `Parch` represents parents or children.
- Adding 1 includes the passenger.

##### Q147. What is feature selection?

Feature selection identifies and retains useful existing input features while removing irrelevant or redundant features.

Advantages:

- Reduces training time.
- Can reduce overfitting.
- Improves interpretability.
- Reduces unnecessary computation.
- Can improve generalization.

##### Q148. What are the different types of feature selection?

| Method | Working principle | Examples |
|---|---|---|
| Filter | Uses statistical properties independently of the final model | Correlation, chi-square, mutual information |
| Wrapper | Tests different feature subsets with a model | Recursive Feature Elimination |
| Embedded | Selects features during model fitting | Lasso, tree-based selection |

##### Q149. What is feature extraction?

Feature extraction transforms original features into new representations containing useful information.

Examples:

- PCA converting correlated features into principal components.
- LBPH extracting local texture information from faces.
- CNN extracting visual patterns from images.
- Text embeddings representing text numerically.

##### Q150. What is the difference between feature engineering, selection and extraction?

| Feature engineering | Feature selection | Feature extraction |
|---|---|---|
| Creates or transforms useful features | Retains useful existing features | Derives a new representation |
| Uses domain knowledge or transformations | Removes unnecessary variables | Combines or transforms information |
| Example family size | Remove irrelevant ID | PCA components |
| May increase feature count | Reduces feature count | Often reduces dimensionality |

##### Q151. What is dimensionality reduction?

Dimensionality reduction reduces the number of input dimensions while attempting to retain useful information.

It can be performed using:

- Feature selection.
- Feature extraction.
- PCA.
- Other learned representations.

Advantages include:

- Lower memory requirements.
- Faster computation.
- Easier visualization.
- Reduced redundancy.
- Potentially better generalization.

##### Q152. What is the curse of dimensionality?

The curse of dimensionality refers to difficulties arising when the number of features becomes very large.

Problems include:

- Data points become sparse.
- More training observations may be required.
- Distance measurements can become less informative.
- Computational requirements increase.
- Overfitting risk can increase.

It is especially relevant to algorithms such as KNN and distance-based clustering.

---

### 14. Principal Component Analysis (PCA)

##### Q153. What is PCA?

**Principal Component Analysis (PCA)** is an unsupervised linear dimensionality reduction technique that transforms original features into new, mutually orthogonal directions called principal components.

The components are selected to preserve as much variance as possible.

##### Q154. Why is PCA used?

- Reduce the number of features.
- Remove linear redundancy between features.
- Reduce computational requirements.
- Visualize high-dimensional datasets in two or three dimensions.
- Reduce certain types of noise.

##### Q155. What is a principal component?

A principal component is a new feature formed from a linear combination of original centered features.

- PC1 captures the maximum possible variance.
- PC2 captures the maximum remaining variance while being perpendicular to PC1.
- Subsequent components follow the same principle.

For example, suppose height and weight are strongly correlated.

PCA may produce:

\[
PC_1=0.7(Height)+0.714(Weight)
\]

Here, the coefficients and centered feature values are illustrative.

##### Q156. Explain the working of PCA step by step.

1. Center the numerical features around their means.
2. Standardize features when their units or scales differ significantly.
3. Calculate the covariance matrix, or use an equivalent singular value decomposition approach.
4. Find the principal directions.
5. Calculate the variance explained by each direction.
6. Arrange components in decreasing order of explained variance.
7. Select the required number of components.
8. Project the original data onto the selected components.

The mathematical projection is:

\[
Z=X_{centered}W
\]

Where:

- \(X_{centered}\) represents centered input data.
- \(W\) contains the selected principal directions.
- \(Z\) represents the reduced dataset.

##### Q157. What are eigenvalues and eigenvectors in PCA?

- **Eigenvector:** Represents a principal direction.
- **Eigenvalue:** Represents the amount of variance along that direction.

The component having the highest eigenvalue becomes the first principal component.

##### Q158. What is explained variance ratio?

Explained variance ratio indicates the proportion of total variance captured by each principal component.

\[
Explained\ Variance\ Ratio_i=
\frac{\lambda_i}{\sum\lambda}
\]

Where \(\lambda_i\) is the eigenvalue corresponding to component i.

##### Q159. A dataset has eigenvalues 5, 3, 1 and 1. Calculate the variance explained by each principal component.

**Step 1 — Total variance**

\[
5+3+1+1=10
\]

**Step 2 — Individual explained variance**

| Component | Eigenvalue | Explained variance | Cumulative variance |
|---|---:|---:|---:|
| PC1 | 5 | 50% | 50% |
| PC2 | 3 | 30% | 80% |
| PC3 | 1 | 10% | 90% |
| PC4 | 1 | 10% | 100% |

**Questions and answers**

- Components required to retain 80% variance — 2.
- Components required to retain 90% variance — 3.
- Variance lost when retaining two components — 20%.

##### Q160. Why should feature scaling often be performed before PCA?

PCA identifies directions containing the highest variance.

Suppose:

- Age ranges from 18 to 60.
- Salary ranges from 20,000 to 2,00,000.

Salary may dominate principal components simply because of its measurement scale.

Standardization makes the features comparable when their differing units should not determine their importance.

Scikit-learn PCA centers features automatically, but it does not automatically standardize every feature to unit variance.

##### Q161. Write a complete Python program to perform PCA on the Iris dataset.

**Objective:** Reduce four features into two principal components.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

X, y = load_iris(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)

X_test_scaled = scaler.transform(X_test)

pca = PCA(n_components=2)

X_train_pca = pca.fit_transform(X_train_scaled)

X_test_pca = pca.transform(X_test_scaled)

print(X_train.shape)

print(X_train_pca.shape)

print(X_test_pca.shape)

print(pca.explained_variance_ratio_.round(4))

print(round(pca.explained_variance_ratio_.sum(), 4))
```

**Verified output**

```text
(120, 4)
(120, 2)
(30, 2)
[0.7268 0.2307]
0.9574
```

**Interpretation**

- The original dataset contains four features.
- PCA reduces them to two components.
- PC1 captures approximately 72.68% of training variance.
- PC2 captures approximately 23.07%.
- Together, the components retain approximately 95.74% of training variance.

These are results from this specific training split and preprocessing configuration.

##### Q162. What is the relationship between PCA and clustering?

PCA can help clustering by:

- Reducing redundant dimensions.
- Reducing computational cost.
- Making clusters easier to visualize.
- Removing low-variance directions when appropriate.

A common workflow is:

1. Standardize the dataset.
2. Apply clustering.
3. Reduce the data to two dimensions using PCA for visualization.
4. Plot the transformed observations using cluster labels.

Another approach is to perform PCA before clustering.

These approaches can produce different results because PCA can change distances between observations.

##### Q163. What are the limitations of PCA?

- Principal components may be difficult to interpret.
- Some information is lost when components are removed.
- Standard PCA captures linear relationships.
- It is sensitive to feature scale and outliers.
- High variance does not always mean high predictive importance.
- PCA ignores target labels during ordinary fitting.

##### Q164. Can PCA improve classification accuracy?

Possibly, depending on the dataset.

PCA may improve accuracy when it removes noise and redundant dimensions.

It may reduce accuracy when low-variance features contain important information for distinguishing classes.

The correct approach is to compare performance with and without PCA using validation data.

---

### 15. Train-Test Split and Validation

##### Q165. Why do we divide a dataset into training and testing sets?

Training and testing on the same observations can produce overly optimistic results.

An independent test set helps estimate whether the model can generalize to unseen data.

##### Q166. What is the difference between training, validation and testing data?

| Training set | Validation set | Testing set |
|---|---|---|
| Used to learn model parameters | Used to compare and tune models | Used for final evaluation |
| Fits preprocessing transformations | Evaluates candidate configurations | Measures performance on held-out data |
| Usually largest portion | Used during development | Reserved until choices are finalized |

Example division:

| Dataset | Percentage | Records from 1,000 |
|---|---:|---:|
| Training | 70% | 700 |
| Validation | 15% | 150 |
| Testing | 15% | 150 |

There is no universally correct split ratio.

##### Q167. What is the difference between validation and testing?

- Validation data helps select models, hyperparameters and decision thresholds.
- Testing data estimates the final model's performance after those choices have been completed.

Repeatedly choosing models based on testing performance makes the test score less reliable.

##### Q168. How do you split a dataset using Scikit-learn?

```python
import numpy as np

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

X, y = load_iris(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print(X_train.shape)
print(X_test.shape)
print(y_train.shape)
print(y_test.shape)

print(np.bincount(y_test))
```

**Verified output**

```text
(120, 4)
(30, 4)
(120,)
(30,)
[10 10 10]
```

Important parameters:

| Parameter | Purpose |
|---|---|
| `X` | Input features |
| `y` | Target variable |
| `test_size=0.2` | Reserve 20% for testing |
| `random_state=42` | Reproduce the split |
| `shuffle=True` | Shuffle observations before splitting |
| `stratify=y` | Preserve approximate class proportions |

##### Q169. A dataset contains 2,000 observations and 15 features. Calculate the resulting shapes after an 80–20 split.

Training observations:

\[
2000\times0.8=1600
\]

Testing observations:

\[
2000\times0.2=400
\]

| Variable | Shape |
|---|---|
| `X_train` | `(1600, 15)` |
| `X_test` | `(400, 15)` |
| `y_train` | `(1600,)` |
| `y_test` | `(400,)` |

##### Q170. How do you create a 70–15–15 training, validation and testing split?

First, reserve 30% of the dataset.

Then divide that 30% equally into validation and testing sets.

```python
import numpy as np
from sklearn.model_selection import train_test_split

X = np.arange(1000).reshape(-1, 1)

y = np.array([0, 1] * 500)

X_train, X_temp, y_train, y_temp = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42,
    stratify=y
)

X_val, X_test, y_val, y_test = train_test_split(
    X_temp,
    y_temp,
    test_size=0.5,
    random_state=42,
    stratify=y_temp
)

print(len(X_train))
print(len(X_val))
print(len(X_test))
```

**Output**

```text
700
150
150
```

##### Q171. What is stratified sampling?

Stratified sampling preserves approximately the same class proportions in each split.

Suppose a dataset contains:

| Class | Records | Percentage |
|---|---:|---:|
| Normal | 900 | 90% |
| Abnormal | 100 | 10% |

After an 80–20 stratified split:

| Class | Training | Testing |
|---|---:|---:|
| Normal | 720 | 180 |
| Abnormal | 80 | 20 |
| Total | 800 | 200 |

This ensures both datasets represent the original class distribution.

##### Q172. Does `stratify=y` balance an imbalanced dataset?

**No.**

Stratification preserves approximate class proportions.

If the original dataset contains 90% majority and 10% minority observations, both splits retain approximately that distribution.

Actual class balancing requires techniques such as resampling or class weighting.

##### Q173. What is the purpose of `random_state=42`?

It allows reproducible randomized operations.

Using the same data, configuration and random state produces the same split under the same implementation.

It is useful for:

- Comparing algorithms.
- Reproducing experiments.
- Debugging results.
- Ensuring consistent evaluation conditions.

It does not automatically improve accuracy.

##### Q174. When should you avoid random train-test splitting?

Avoid ordinary random splitting when observations have important dependencies.

| Scenario | Appropriate approach |
|---|---|
| Future sales prediction | Chronological split |
| Multiple images from the same person | Group or session-aware split |
| Multiple records from the same patient | Patient-level split |
| Consecutive video frames | Video or session-level split |
| Multiple measurements from one device | Device-aware split when evaluating new devices |

##### Q175. Why is random image splitting potentially incorrect in a face recognition project?

Suppose 100 face images are collected consecutively for each person.

Adjacent frames may be almost identical.

Randomly splitting these frames into training and testing sets can place nearly identical images in both sets.

This may inflate recognition performance.

A stronger evaluation would use:

- Enrollment images from one session.
- Test images from another session.
- Different lighting conditions.
- Different camera angles.
- Unknown individuals to test incorrect acceptance.

For evaluating recognition of enrolled identities, the same people can appear in both sets, but the actual capture sessions should be independent.

---

### 16. Class Imbalance and Sampling Techniques

##### Q176. What is class imbalance?

Class imbalance occurs when certain classes contain substantially more observations than others.

Example:

| Class | Records |
|---|---:|
| Normal activity | 990 |
| Intrusion | 10 |

The majority class contains 99% of the dataset.

##### Q177. Why is accuracy misleading for imbalanced datasets?

Suppose a classifier predicts Normal for every observation.

| Result | Count |
|---|---:|
| Correct normal predictions | 990 |
| Correct intrusion predictions | 0 |
| Missed intrusions | 10 |

\[
Accuracy=\frac{990}{1000}\times100
\]

\[
=\boxed{99\%}
\]

However:

\[
Intrusion\ Recall=\frac{0}{10}=0\%
\]

The classifier has 99% accuracy but fails to identify any intrusion.

More informative evaluation methods include:

- Precision.
- Recall.
- F1-score.
- Confusion matrix.
- Precision-recall curve.
- Balanced accuracy.

##### Q178. What are the different techniques for handling class imbalance?

- Random oversampling.
- Random undersampling.
- SMOTE.
- Class weighting.
- Decision-threshold adjustment.
- Collecting more minority-class examples.
- Using suitable evaluation metrics.

##### Q179. What is random oversampling?

Random oversampling increases the number of minority-class observations by selecting existing minority examples repeatedly.

Before oversampling:

| Class | Count |
|---|---:|
| Majority | 900 |
| Minority | 100 |

After balancing through oversampling:

| Class | Count |
|---|---:|
| Majority | 900 |
| Minority | 900 |

Advantages:

- Preserves majority-class information.
- Easy to implement.

Disadvantages:

- Repeated samples can cause overfitting.
- Increases dataset size and computation.

##### Q180. What is random undersampling?

Random undersampling reduces the number of majority-class observations.

Before undersampling:

| Class | Count |
|---|---:|
| Majority | 900 |
| Minority | 100 |

After balancing through undersampling:

| Class | Count |
|---|---:|
| Majority | 100 |
| Minority | 100 |

Advantages:

- Reduces training time.
- Reduces majority-class dominance.

Disadvantages:

- May discard valuable information.
- Can be unsuitable for small datasets.

##### Q181. What is SMOTE?

SMOTE stands for **Synthetic Minority Over-sampling Technique**.

It generates new minority-class observations by interpolating between existing minority-class examples.

##### Q182. Explain the working of SMOTE.

1. Select a minority-class observation.
2. Find its nearest minority-class neighbours.
3. Randomly select one of those neighbours.
4. Select a random interpolation factor between 0 and 1.
5. Generate a synthetic observation between both points.
6. Repeat until the desired sampling ratio is achieved.

Formula:

\[
X_{new}=X_i+\lambda(X_{neighbor}-X_i)
\]

Where:

\[
0\leq\lambda\leq1
\]

##### Q183. Calculate a synthetic observation using SMOTE.

Given:

\[
X_i=(2,4)
\]

\[
X_{neighbor}=(6,8)
\]

\[
\lambda=0.5
\]

Apply the formula:

\[
X_{new}=(2,4)+0.5[(6,8)-(2,4)]
\]

\[
=(2,4)+0.5(4,4)
\]

\[
=(2,4)+(2,2)
\]

\[
=\boxed{(4,6)}
\]

The generated observation lies halfway between the original observations.

##### Q184. What are the advantages and disadvantages of SMOTE?

**Advantages**

- Generates additional minority examples.
- Reduces reliance on exact duplicates.
- Can improve minority-class recognition.

**Disadvantages**

- Can generate unrealistic observations.
- Can increase overlap between classes.
- May amplify noisy minority examples.
- Requires enough minority observations to identify neighbours.
- Ordinary SMOTE is inappropriate for directly interpolating nominal categories.

For mixed numerical and categorical data, techniques such as SMOTENC may be more appropriate.

##### Q185. What is the difference between oversampling, undersampling and SMOTE?

| Feature | Oversampling | Undersampling | SMOTE |
|---|---|---|---|
| Main action | Duplicate minority examples | Remove majority examples | Create synthetic minority examples |
| Dataset size | Increases | Decreases | Increases |
| Information loss | No direct removal | Possible | No direct removal |
| Main risk | Overfitting | Information loss | Unrealistic synthetic samples |
| Implementation | Simple | Simple | More complex |

##### Q186. Write a program to perform basic random oversampling using NumPy.

```python
import numpy as np

X = np.arange(10).reshape(-1, 1)

y = np.array([0] * 8 + [1] * 2)

minority_indices = np.flatnonzero(y == 1)

rng = np.random.default_rng(42)

extra_indices = rng.choice(
    minority_indices,
    size=6,
    replace=True
)

X_balanced = np.vstack([X, X[extra_indices]])

y_balanced = np.concatenate([y, y[extra_indices]])

print(np.bincount(y))

print(np.bincount(y_balanced))

print(X_balanced.shape)
```

**Output**

```text
[8 2]
[8 8]
(16, 1)
```

This example demonstrates oversampling on a training dataset. Six minority observations are added through sampling with replacement.

##### Q187. What is class weighting?

Class weighting assigns a higher penalty to mistakes involving selected classes.

For example, incorrectly classifying a rare intrusion may receive a larger penalty during training.

```python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression(
    class_weight="balanced"
)
```

The balanced class-weight formula is:

\[
Weight_c=\frac{n}{k\times n_c}
\]

Where:

- \(n\) is the total number of training observations.
- \(k\) is the number of classes.
- \(n_c\) is the number of observations in class c.

##### Q188. Calculate balanced class weights for 900 normal and 100 abnormal observations.

Total observations:

\[
n=1000
\]

Number of classes:

\[
k=2
\]

Normal class weight:

\[
W_0=\frac{1000}{2\times900}=0.556
\]

Abnormal class weight:

\[
W_1=\frac{1000}{2\times100}=5
\]

The minority-class weight is nine times the majority-class weight.

##### Q189. Should SMOTE be applied before or after train-test splitting?

**Apply SMOTE only to training data after splitting.**

Applying SMOTE before splitting can introduce related synthetic and original observations across training and testing sets.

This can cause:

- Data leakage.
- Artificially high evaluation scores.
- Unrealistic evaluation class distributions.

During cross-validation, oversampling should be performed separately within each training fold.

---

### 17. Data Leakage and Target Leakage

##### Q190. What is data leakage?

Data leakage occurs when a model or preprocessing procedure gains access to information that would be unavailable during real-world prediction or independent evaluation.

It can produce misleadingly high performance during testing.

##### Q191. What are common examples of data leakage?

| Mistake | Why it causes leakage |
|---|---|
| Scaling before splitting | Test statistics influence training transformations |
| Imputing before splitting | Test observations influence imputation values |
| PCA before splitting | Test data influences principal directions |
| Feature selection using all labels | Test targets influence selected features |
| SMOTE before splitting | Related observations may appear across splits |
| Duplicate images across splits | Model sees near-identical examples |
| Choosing K using test accuracy | Test results influence model selection |
| Using future information | Predictors contain unavailable future data |

##### Q192. What is target leakage?

Target leakage occurs when an input feature directly or indirectly reveals the target or contains information that becomes available only after the prediction should have been made.

Example:

Suppose a model predicts whether a student will pass an examination.

Features include:

- Study hours.
- Attendance.
- Previous semester marks.
- Final examination result.

The final examination result directly reveals the target and should be excluded.

##### Q193. What is the difference between data leakage and target leakage?

| Data leakage | Target leakage |
|---|---|
| Broad category of unintended information access | A specific type of leakage involving target-related information |
| May involve test-set statistics or dependence between samples | Often involves inappropriate input variables |
| Example fitting a scaler on all data | Example predicting loan default using future recovery records |

Target leakage is one form of data leakage.

##### Q194. Identify the mistake in the following preprocessing code.

```python
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

X = [[10], [20], [30], [40], [50]]
y = [0, 0, 1, 1, 1]

scaler = StandardScaler()

X = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

**Mistake**

The scaler learns the mean and standard deviation of the complete dataset before splitting.

The test observation influences the training transformation.

**Correct implementation**

```python
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

X = [[10], [20], [30], [40], [50]]
y = [0, 0, 1, 1, 1]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)

X_test = scaler.transform(X_test)

print(X_train.shape)
print(X_test.shape)
```

**Output**

```text
(4, 1)
(1, 1)
```

##### Q195. Why should we avoid using `fit_transform()` separately on training and testing data?

Incorrect:

```python
X_train = scaler.fit_transform(X_train)

X_test = scaler.fit_transform(X_test)
```

The second call learns a new mean and standard deviation from testing data.

This creates inconsistent feature representations.

Correct:

```python
X_train = scaler.fit_transform(X_train)

X_test = scaler.transform(X_test)
```

Both datasets use the same learned training statistics.

##### Q196. What is the difference between `fit()`, `transform()` and `fit_transform()`?

| Function | Purpose |
|---|---|
| `fit()` | Learn required parameters from data |
| `transform()` | Apply previously learned parameters |
| `fit_transform()` | Learn and transform the supplied data |

Example:

```python
import numpy as np
from sklearn.preprocessing import StandardScaler

X_train = np.array([[10], [20], [30]])

X_test = np.array([[40]])

scaler = StandardScaler()

scaler.fit(X_train)

print(scaler.mean_)

print(scaler.transform(X_test).round(3))
```

**Output**

```text
[20.]

[[2.449]]
```

The training mean is 20.

\[
\sigma=\sqrt{\frac{100+0+100}{3}}=8.165
\]

\[
Z=\frac{40-20}{8.165}=2.449
\]

##### Q197. Which preprocessing operations must be fitted only on training data?

| Operation | Learn from training data only? |
|---|---|
| Mean imputation | Yes |
| Median imputation | Yes |
| Mode imputation | Yes |
| StandardScaler | Yes |
| MinMaxScaler | Yes |
| RobustScaler | Yes |
| OneHotEncoder category discovery | Yes |
| PCA | Yes |
| Statistical feature selection | Yes |
| Learned outlier boundaries | Yes |
| SMOTE | Apply only to training observations |
| Removing known unnecessary ID columns | Can use a predefined rule |
| Correcting known units | Can use a predefined rule |
| Removing surrounding whitespace | Can use a predefined rule |
| Dividing uint8 image pixels by a fixed 255 | Can use a predefined rule |

**Easy rule to remember:** Any preprocessing operation that learns information from the dataset should learn it from training data only.

---

### 18. Pipeline and ColumnTransformer

##### Q198. What is a Pipeline in Scikit-learn?

A Pipeline combines multiple preprocessing and modeling steps into a single object.

Example workflow:

1. Handle missing values.
2. Standardize numerical features.
3. Train a classification model.
4. Predict new observations using the same transformations.

Advantages:

- Reduces data leakage.
- Keeps preprocessing consistent.
- Simplifies code.
- Supports cross-validation.
- Supports hyperparameter tuning.
- Makes deployment easier.

##### Q199. Write a simple Pipeline using StandardScaler and Logistic Regression.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score

X, y = load_iris(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(max_iter=1000))
])

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print(round(accuracy * 100, 2))
```

**Verified output**

```text
93.33
```

This execution correctly classified 28 of 30 test observations.

\[
Accuracy=\frac{28}{30}\times100=93.33\%
\]

The result belongs to this particular example and split. It is separate from your original academic practical results.

##### Q200. What happens internally when `model.fit()` is called on a Pipeline?

For the previous example:

1. The scaler learns the training mean and standard deviation.
2. The scaler transforms training features.
3. The transformed features are passed to Logistic Regression.
4. Logistic Regression learns its parameters.

##### Q201. What happens internally when `model.predict()` is called on a Pipeline?

1. New input is received.
2. The fitted scaler transforms the input using training statistics.
3. The trained classifier receives the transformed input.
4. The classifier generates predictions.

The scaler and classifier are not retrained during ordinary prediction.

##### Q202. What is `ColumnTransformer`?

`ColumnTransformer` allows different preprocessing operations to be applied to different columns.

Suppose the dataset contains:

| Age | Salary | City | Department |
|---:|---:|---|---|
| 20 | 30000 | Pune | IT |
| 25 | 50000 | Surat | HR |

The numerical columns may require:

- Median imputation.
- Standardization.

The categorical columns may require:

- Mode imputation.
- One-hot encoding.

`ColumnTransformer` performs these separate transformations and combines their outputs.

```mermaid
flowchart TD
    A["Original dataset"] --> B["Numerical columns"]
    A --> C["Categorical columns"]
    B --> D["Median imputation"]
    C --> E["Mode imputation"]
    D --> F["StandardScaler"]
    E --> G["OneHotEncoder"]
    F --> H["Combined feature matrix"]
    G --> H
    H --> I["ML model"]
    I --> J["Prediction"]
```

##### Q203. What is the difference between Pipeline and ColumnTransformer?

| Pipeline | ColumnTransformer |
|---|---|
| Applies operations sequentially | Applies different transformations to selected column groups |
| Output of one step becomes input to the next | Combines transformed column outputs |
| Used for complete preprocessing and training workflows | Used for heterogeneous features |
| Example scaling followed by classification | Example scaling Age and encoding City |

Both can be combined within the same ML workflow.

##### Q204. Write a complete program using Pipeline and ColumnTransformer for numerical and categorical data.

**Problem**

A training dataset contains:

- Missing numerical values.
- Missing categorical values.
- Numerical features requiring standardization.
- Categorical features requiring one-hot encoding.
- A binary target.
- An unseen category in new input.

**Complete implementation**

```python
import numpy as np
import pandas as pd

from sklearn.impute import SimpleImputer

from sklearn.preprocessing import (
    StandardScaler,
    OneHotEncoder
)

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

X_train = pd.DataFrame({
    "age": [20, 22, np.nan, 26, 28, 30],
    "city": ["A", "A", "B", np.nan, "B", "A"]
})

y_train = [0, 0, 0, 1, 1, 1]

X_test = pd.DataFrame({
    "age": [21, 29],
    "city": ["A", "C"]
})

numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

category_pipeline = Pipeline([
    ("imputer", SimpleImputer(
        strategy="most_frequent"
    )),
    ("encoder", OneHotEncoder(
        handle_unknown="ignore"
    ))
])

preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, ["age"]),
    ("cat", category_pipeline, ["city"])
])

model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression())
])

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(predictions.tolist())
```

**Verified output**

```text
[0, 1]
```

**Working**

| Step | Operation |
|---|---|
| 1 | Replace missing age using training median |
| 2 | Standardize age |
| 3 | Replace missing city using training mode |
| 4 | Convert cities into one-hot columns |
| 5 | Combine numerical and categorical features |
| 6 | Train Logistic Regression |
| 7 | Transform new observations using learned preprocessing |
| 8 | Predict output classes |

City C is handled successfully even though it was absent during training.

This small dataset demonstrates the preprocessing workflow and does not establish real-world prediction accuracy.

##### Q205. What is the purpose of `remainder` in ColumnTransformer?

`remainder` specifies what should happen to columns that are not explicitly selected for transformation.

| Parameter | Behavior |
|---|---|
| `remainder="drop"` | Discard unspecified columns |
| `remainder="passthrough"` | Retain unspecified columns |

The default behavior is `"drop"`.

Use `"passthrough"` only when the remaining features are appropriate model inputs.

##### Q206. How does a Pipeline prevent data leakage during cross-validation?

Suppose we use five-fold cross-validation.

For every fold, the Pipeline:

1. Selects the training and validation portions.
2. Fits preprocessing operations using the current training fold.
3. Transforms the current training fold.
4. Trains the model.
5. Transforms the validation fold using the training-fold statistics.
6. Evaluates the model.

Each fold receives independently fitted preprocessing operations.

This prevents validation observations from influencing the scaler, imputer or PCA transformation during fitting.

---

### 19. Important Technical MCQs

##### Q207. Which of the following is a subset of Machine Learning?

A. Artificial Intelligence 
B. Deep Learning 
C. Database Management 
D. Operating System

**Correct answer — B. Deep Learning**

Deep Learning uses multilayer neural networks to learn representations from data.

##### Q208. Which algorithm is an unsupervised learning algorithm?

A. Logistic Regression 
B. Linear Regression 
C. K-Means 
D. KNN Classifier

**Correct answer — C. K-Means**

It groups observations without requiring predefined class labels.

##### Q209. Which problem is a regression problem?

A. Detecting spam 
B. Predicting house prices 
C. Identifying handwritten digits 
D. Classifying flowers

**Correct answer — B. Predicting house prices**

The output is a numerical quantity.

##### Q210. Which learning technique uses rewards and penalties?

A. Supervised learning 
B. Unsupervised learning 
C. Reinforcement learning 
D. Dimensionality reduction

**Correct answer — C. Reinforcement learning**

##### Q211. Which of the following is a hyperparameter?

A. Learned regression coefficient 
B. Learned neural network bias 
C. Number of neighbours in KNN 
D. Learned cluster centroid

**Correct answer — C. Number of neighbours in KNN**

K is configured before fitting or selected using validation.

##### Q212. Which measure of central tendency is usually most suitable for numerical data containing extreme outliers?

A. Mean 
B. Median 
C. Variance 
D. Standard deviation

**Correct answer — B. Median**

The median depends on the ordering of observations and is resistant to extreme values.

##### Q213. Which statistical measure has the same unit as the original feature and measures spread?

A. Variance 
B. Standard deviation 
C. Correlation 
D. Probability

**Correct answer — B. Standard deviation**

##### Q214. What is the variance of `[7, 7, 7, 7]`?

A. 7 
B. 49 
C. 1 
D. 0

**Correct answer — D. 0**

All observations are equal to the mean.

##### Q215. If variance is 25, what is the standard deviation?

A. 625 
B. 12.5 
C. 5 
D. 50

**Correct answer — C. 5**

\[
SD=\sqrt{25}=5
\]

##### Q216. What is the range of Pearson correlation?

A. 0 to 1 
B. −1 to +1 
C. −∞ to +∞ 
D. 1 to 100

**Correct answer — B. −1 to +1**

##### Q217. A correlation coefficient of −0.95 represents what relationship?

A. Strong positive 
B. Weak negative 
C. Strong negative 
D. No relationship

**Correct answer — C. Strong negative**

The magnitude is close to 1, and the negative sign indicates the opposite direction of association.

##### Q218. Does a correlation coefficient of zero guarantee independence?

A. Yes 
B. No 
C. Only for categorical variables 
D. Always for continuous variables

**Correct answer — B. No**

A nonlinear relationship may exist even when Pearson correlation is zero.

##### Q219. Which theorem is used to update a probability after observing new evidence?

A. Pythagoras theorem 
B. Bayes' theorem 
C. Central limit theorem 
D. Mean value theorem

**Correct answer — B. Bayes' theorem**

##### Q220. What is the Euclidean distance between `(0, 0)` and `(3, 4)`?

A. 3 
B. 4 
C. 5 
D. 7

**Correct answer — C. 5**

\[
\sqrt{3^2+4^2}=\sqrt{25}=5
\]

##### Q221. What is the Manhattan distance between `(0, 0)` and `(3, 4)`?

A. 5 
B. 7 
C. 12 
D. 25

**Correct answer — B. 7**

\[
|3|+|4|=7
\]

##### Q222. What is the cosine similarity between two perpendicular nonzero vectors?

A. 1 
B. −1 
C. 0 
D. 0.5

**Correct answer — C. 0**

The angle between them is 90 degrees.

\[
\cos(90^\circ)=0
\]

##### Q223. What happens when the gradient descent learning rate is too high?

A. Training always converges faster 
B. The model may overshoot or diverge 
C. The gradient becomes zero automatically 
D. Accuracy becomes 100%

**Correct answer — B.**

Large updates can repeatedly move past the minimum.

##### Q224. Which loss function is commonly used for binary classification?

A. Mean Squared Error 
B. Binary Cross-Entropy 
C. Euclidean Distance 
D. Silhouette Score

**Correct answer — B. Binary Cross-Entropy**

##### Q225. Which technique converts numerical features to approximately zero mean and unit variance?

A. Min-Max normalization 
B. Standardization 
C. One-hot encoding 
D. PCA

**Correct answer — B. Standardization**

##### Q226. Which scaler is generally more resistant to extreme outliers?

A. StandardScaler 
B. MinMaxScaler 
C. RobustScaler 
D. LabelEncoder

**Correct answer — C. RobustScaler**

It uses the median and IQR.

##### Q227. Which algorithm is generally least affected by ordinary feature scaling?

A. KNN 
B. K-Means 
C. SVM 
D. Decision Tree

**Correct answer — D. Decision Tree**

It primarily uses ordered threshold comparisons.

##### Q228. Which encoding technique is suitable for the categories Small, Medium and Large?

A. Ordinal Encoding 
B. Random Encoding 
C. PCA 
D. Standardization

**Correct answer — A. Ordinal Encoding**

These categories possess a meaningful order.

##### Q229. Which Scikit-learn encoder is designed specifically for target labels?

A. OneHotEncoder 
B. LabelEncoder 
C. StandardScaler 
D. OrdinalEncoder

**Correct answer — B. LabelEncoder**

##### Q230. A categorical feature contains five categories. How many columns are generated by ordinary full one-hot encoding?

A. 1 
B. 4 
C. 5 
D. 10

**Correct answer — C. 5**

With one category dropped, four columns would remain.

##### Q231. What is the main objective of PCA?

A. Maximize classification accuracy directly 
B. Reduce dimensions while preserving maximum variance 
C. Replace missing values 
D. Balance classes

**Correct answer — B.**

##### Q232. Which principal component captures the highest variance?

A. Last principal component 
B. Second principal component 
C. First principal component 
D. All components equally

**Correct answer — C. First principal component**

##### Q233. Which dataset should be used for hyperparameter tuning?

A. Testing dataset 
B. Validation dataset 
C. Production dataset 
D. Entire dataset including test targets

**Correct answer — B. Validation dataset**

Cross-validation on training data can also be used.

##### Q234. What is the primary purpose of `stratify=y`?

A. Increase the number of observations 
B. Remove duplicate observations 
C. Preserve approximate target class proportions 
D. Standardize input features

**Correct answer — C.**

##### Q235. Which technique creates synthetic minority-class observations?

A. PCA 
B. SMOTE 
C. StandardScaler 
D. Random undersampling

**Correct answer — B. SMOTE**

##### Q236. When should SMOTE be applied?

A. Before splitting the dataset 
B. Only on testing data 
C. Only on training data 
D. On the entire dataset after evaluation

**Correct answer — C. Only on training data**

##### Q237. Which of the following is an example of data leakage?

A. Splitting the dataset before transformation 
B. Fitting StandardScaler using training data 
C. Fitting StandardScaler using the entire dataset before splitting 
D. Transforming testing data using the training scaler

**Correct answer — C.**

Test-set information influences the learned scaling statistics.

##### Q238. Which operation should be performed on testing data after fitting a scaler on training data?

A. `fit()` 
B. `fit_transform()` 
C. `transform()` 
D. `train()`

**Correct answer — C. `transform()`**

##### Q239. Which Scikit-learn class applies different preprocessing operations to different columns?

A. Pipeline 
B. ColumnTransformer 
C. LabelEncoder 
D. GridSearchCV

**Correct answer — B. ColumnTransformer**

##### Q240. A model achieves 99% training accuracy and 65% validation accuracy. What is the most likely problem?

A. Underfitting 
B. Overfitting 
C. Perfect generalization 
D. Successful normalization

**Correct answer — B. Overfitting**

The large training-validation performance gap indicates poor generalization, assuming comparable and representative datasets.

---

### 20. Scenario-Based Technical Interview Questions

##### Q241. You receive a new dataset containing 10,000 observations and 20 features. What will you do before training an ML model?

**Answer**

I would first understand the problem, identify the target variable and determine how predictions will be used.

Then I would:

1. Check dataset dimensions and column types.
2. Identify missing, duplicate and invalid records.
3. Select a suitable splitting strategy.
4. Reserve testing data.
5. Explore the training-data distributions.
6. Check outliers and class imbalance.
7. Identify numerical and categorical features.
8. Select suitable imputation, encoding and scaling techniques.
9. Build a preprocessing pipeline.
10. Train and validate candidate models.
11. Evaluate the selected model on the held-out testing set.

##### Q242. A dataset contains Age, Salary, City, Education Level and Purchased. How would you preprocess it?

| Feature | Data type | Suggested preprocessing |
|---|---|---|
| Age | Numerical | Median imputation and appropriate scaling |
| Salary | Numerical, potentially skewed | Median imputation and RobustScaler if appropriate |
| City | Nominal | One-hot encoding |
| Education Level | Ordinal | Meaningful ordinal encoding |
| Purchased | Binary target | Binary mapping if required |

The preprocessing should be fitted using training data only.

##### Q243. A KNN model performs poorly when trained using age and salary. What would you investigate?

I would check whether salary dominates the distance calculation because it has a much larger numerical range.

I would then:

- Apply StandardScaler or another suitable scaler.
- Check missing values and outliers.
- Evaluate different K values using validation.
- Compare suitable distance metrics.
- Check whether irrelevant features are affecting neighbour selection.

##### Q244. A dataset contains 500 features but only 200 observations. What problems may occur?

Possible problems include:

- Overfitting.
- High computational requirements.
- Sparse high-dimensional data.
- Unreliable estimates.
- Reduced effectiveness of distance measurements.

Possible solutions include:

- Feature selection.
- PCA.
- Regularization.
- Simpler models.
- Collecting more training observations.
- Cross-validation with preprocessing performed inside each fold.

##### Q245. You are developing an intrusion detection system where only 1% of observations contain intrusions. How would you handle the dataset?

I would:

- Preserve an independent test set with realistic class proportions.
- Use stratification where compatible with the data collection structure.
- Prevent overlapping video sequences from appearing across splits.
- Consider class weights or training-only resampling.
- Evaluate precision, recall, F1-score and false-positive rates.
- Tune the detection threshold using validation data.
- Examine missed intrusions and false alerts separately.

The system should detect genuine intrusions while keeping unnecessary alerts manageable.

##### Q246. An ML model gives 98% accuracy during development but performs poorly after deployment. What could be the reasons?

Possible reasons:

- Overfitting.
- Data leakage.
- Incorrect train-test splitting.
- Different preprocessing during deployment.
- Changes in real-world data distribution.
- Poor-quality production inputs.
- Unrepresentative training data.
- Incorrect feature ordering.
- Previously unseen categories.

For a computer vision system, changes in lighting, camera position, resolution and face orientation can also reduce performance.

##### Q247. How would you preprocess images before training a face recognition model?

A typical preprocessing workflow would include:

1. Read the image.
2. Detect the face.
3. Crop the face region.
4. Align the face when required.
5. Resize the face to a consistent size.
6. Convert to the required color format.
7. Apply appropriate illumination correction or pixel normalization.
8. Associate the image with its correct identity label.
9. Separate enrollment and evaluation observations appropriately.

The preprocessing depends on the recognition algorithm.

For your Haar Cascade and LBPH project, grayscale conversion, cropping, resizing and histogram equalization are especially relevant.

For a pretrained deep face recognition model, the input preprocessing should match the model's expected training format.

##### Q248. Why is preprocessing consistency important between training and prediction?

The model learns patterns from data represented in a particular format.

If training and prediction use different preprocessing procedures, the same type of observation can produce significantly different feature values.

For example:

- Training images are grayscale, but prediction images are color.
- Training pixels are normalized to 0–1, but prediction pixels remain 0–255.
- Training features are standardized, but prediction features are raw.
- Training categories and prediction categories have different column orders.

These inconsistencies can reduce prediction reliability.

The solution is to reuse the fitted preprocessing pipeline and maintain the same required input representation.

##### Q249. How would you explain data leakage using your academic ML practicals?

**Interview-ready answer**

During my ML practicals, I worked on preprocessing, classification and clustering using datasets such as Titanic, Iris, Wine and Digits.

One important improvement I identified is that preprocessing operations such as scaling and imputation should learn their statistics from training data only.

For example, in a classification problem, I should split the dataset first, fit the scaler on the training set and use that same scaler to transform the test set.

Similarly, while selecting the best K for KNN, I should use validation data or cross-validation and reserve the test set for final evaluation. This gives a more reliable estimate of how the model will perform on unseen data.

##### Q250. Explain a complete, technically correct data preprocessing workflow in an AI/ML interview.

**Answer**

I would begin by understanding the problem, target variable, available features and expected prediction environment.

I would inspect the dataset for missing values, incorrect data types, duplicate records and inconsistent categories. I would then create an appropriate training and testing split, considering class distribution and whether observations are related.

Using the training data, I would examine distributions, correlations and outliers. I would handle missing numerical values using suitable imputation techniques and encode categorical features according to whether they are nominal or ordinal.

I would apply feature scaling when required by the selected algorithm and consider feature selection or PCA if the dataset contains many redundant dimensions.

I would combine these operations using Scikit-learn's `Pipeline` and `ColumnTransformer`, ensuring that every learned preprocessing operation is fitted only on training data.

Finally, I would use validation or cross-validation to select the model and hyperparameters, evaluate the finalized model on the independent test set and reuse the same preprocessing pipeline during deployment.

---

## #7 · User · 12/21/2026, 5:13:30 PM

Start Next Phase

---

## #8 · ChatGPT · 12/21/2026, 5:15:15 PM · gpt-6.3-astra-wm

### Phase 4 — Machine Learning Algorithms

#### 1. Introduction to Machine Learning Algorithms

##### Q1. What is a Machine Learning algorithm?

A Machine Learning algorithm is a mathematical or computational procedure that learns patterns from data to make predictions, discover relationships or support decisions.

Different algorithms are suitable for different types of problems.

| Algorithm | Learning type | Primary application | Priority |
|---|---|---|---|
| Linear Regression | Supervised | Numerical prediction | Very high |
| Logistic Regression | Supervised | Classification | Very high |
| Decision Tree | Supervised | Classification and regression | Very high |
| KNN | Supervised | Classification and regression | Very high |
| Naive Bayes | Supervised | Classification | High |
| SVM | Supervised | Classification and regression | High |
| Random Forest | Supervised | Classification and regression | High |
| K-Means | Unsupervised | Clustering | Very high |
| Hierarchical Clustering | Unsupervised | Clustering | High |
| DBSCAN | Unsupervised | Density-based clustering | High |
| PCA | Unsupervised | Dimensionality reduction | High |
| Apriori | Unsupervised | Association rule mining | High |
| Isolation Forest | Usually unsupervised | Anomaly detection | Medium |
| Q-Learning | Reinforcement | Sequential decision-making | Medium |

##### Q2. How do you decide which Machine Learning algorithm to use?

```mermaid
flowchart TD
    A["Machine learning problem"] --> B{"Target labels available?"}
    B -->|Yes| C{"Required prediction?"}
    C -->|Numerical value| D["Regression"]
    C -->|Category| E["Classification"]
    D --> F["Linear Regression or Regression Tree"]
    E --> G["Logistic Regression, KNN, SVM or Decision Tree"]
    B -->|No| H{"Required objective?"}
    H -->|Discover groups| I["K-Means or DBSCAN"]
    H -->|Reduce dimensions| J["PCA"]
    H -->|Discover associations| K["Apriori"]
    H -->|Detect unusual observations| L["Isolation Forest"]
```

Other factors affecting algorithm selection include:

- Dataset size.
- Number of features.
- Linear or nonlinear relationships.
- Interpretability requirements.
- Available computational resources.
- Training and prediction time.
- Expected performance on unseen data.

---

### 2. Simple Linear Regression

##### Q3. What is Linear Regression?

Linear Regression is a supervised machine learning algorithm used to predict a continuous numerical value by learning a linear relationship between input features and the target variable.

Examples:

- House price prediction.
- Salary prediction.
- Sales forecasting.
- Electricity consumption prediction.
- Predicting examination marks.

##### Q4. What is the equation of Simple Linear Regression?

\[
\boxed{\hat y=mx+c}
\]

Where:

| Symbol | Meaning |
|---|---|
| \(x\) | Independent variable |
| \(y\) | Actual dependent variable |
| \(\hat y\) | Predicted value |
| \(m\) | Slope or weight |
| \(c\) | Intercept or bias |

It is also represented as:

\[
\hat y=w_0+w_1x
\]

##### Q5. What are slope and intercept?

**Slope**

The slope represents how much the predicted output changes when the input increases by one unit.

**Intercept**

The intercept represents the predicted output when the input is zero.

Example:

\[
Salary=5000\times Experience+20000
\]

- Slope = 5,000.
- Intercept = 20,000.

For three years of experience:

\[
Salary=5000(3)+20000
\]

\[
=\boxed{35000}
\]

##### Q6. How does Linear Regression work?

1. Collect numerical input features and corresponding target values.
2. Find a suitable relationship between input and output.
3. Calculate predicted values.
4. Calculate differences between actual and predicted values.
5. Choose coefficients that minimize the sum of squared errors.
6. Use the learned equation to predict new values.

The fitted line is commonly called the **best-fit line**.

##### Q7. What is a residual?

A residual is the difference between an actual value and its predicted value.

\[
\boxed{e_i=y_i-\hat y_i}
\]

Example:

Actual price = ₹50,000.

Predicted price = ₹45,000.

\[
Residual=50000-45000=5000
\]

| Residual | Interpretation |
|---|---|
| Positive | Model underpredicted |
| Negative | Model overpredicted |
| Zero | Correct prediction |

##### Q8. What is the least squares method?

The least squares method finds the regression coefficients that minimize the sum of squared residuals.

\[
\boxed{SSE=\sum_{i=1}^{n}(y_i-\hat y_i)^2}
\]

Where SSE means Sum of Squared Errors.

For a simple linear regression equation:

\[
SSE=\sum_{i=1}^{n}(y_i-(mx_i+c))^2
\]

The objective is to find values of \(m\) and \(c\) that produce the minimum SSE.

##### Q9. Why do we square errors in Linear Regression?

- Prevents positive and negative errors from cancelling each other.
- Gives a larger penalty to large prediction errors.
- Produces a smooth, differentiable objective.
- Provides a convenient mathematical solution for ordinary least squares.

A limitation is that extreme observations can strongly influence the fitted line.

##### Q10. What are the formulas for calculating slope and intercept?

**Slope**

\[
\boxed{
m=\frac{\sum(x_i-\bar x)(y_i-\bar y)}
{\sum(x_i-\bar x)^2}
}
\]

Alternative formula:

\[
m=\frac{n\sum xy-\sum x\sum y}
{n\sum x^2-(\sum x)^2}
\]

**Intercept**

\[
\boxed{c=\bar y-m\bar x}
\]

##### Q11. Calculate the Linear Regression equation for the following dataset.

| X | Y |
|---:|---:|
| 1 | 2 |
| 2 | 3 |
| 3 | 5 |

**Step 1 — Calculate required values**

| X | Y | XY | X² |
|---:|---:|---:|---:|
| 1 | 2 | 2 | 1 |
| 2 | 3 | 6 | 4 |
| 3 | 5 | 15 | 9 |
| **6** | **10** | **23** | **14** |

**Step 2 — Calculate slope**

\[
m=\frac{3(23)-(6)(10)}
{3(14)-(6)^2}
\]

\[
=\frac{69-60}{42-36}
\]

\[
=\frac96=\boxed{1.5}
\]

**Step 3 — Calculate intercept**

\[
\bar x=\frac63=2
\]

\[
\bar y=\frac{10}{3}=3.333
\]

\[
c=\bar y-m\bar x
\]

\[
=3.333-1.5(2)
\]

\[
=\boxed{0.333}
\]

**Step 4 — Final regression equation**

\[
\boxed{\hat y=1.5x+0.333}
\]

**Step 5 — Predict Y when X = 4**

\[
\hat y=1.5(4)+0.333
\]

\[
=\boxed{6.333}
\]

##### Q12. Calculate SSE and MSE using the previous regression equation.

Using the exact intercept \(1/3\):

| X | Actual Y | Predicted Y | Residual | Squared error |
|---:|---:|---:|---:|---:|
| 1 | 2 | 1.8333 | 0.1667 | 0.0278 |
| 2 | 3 | 3.3333 | −0.3333 | 0.1111 |
| 3 | 5 | 4.8333 | 0.1667 | 0.0278 |

**SSE**

\[
SSE=0.0278+0.1111+0.0278
\]

\[
\approx\boxed{0.1667}
\]

**MSE**

\[
MSE=\frac{SSE}{n}
\]

\[
=\frac{0.1667}{3}
\]

\[
\approx\boxed{0.0556}
\]

##### Q13. Write a Python program to implement Simple Linear Regression using Scikit-learn.

```python
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

X = [[1], [2], [3]]

y = [2, 3, 5]

model = LinearRegression()

model.fit(X, y)

predictions = model.predict(X)

new_prediction = model.predict([[4]])

print("Slope:", round(model.coef_[0], 3))

print("Intercept:", round(model.intercept_, 3))

print("Prediction:", round(new_prediction[0], 3))

print("MSE:", round(
    mean_squared_error(y, predictions), 4
))
```

**Verified output**

```text
Slope: 1.5
Intercept: 0.333
Prediction: 6.333
MSE: 0.0556
```

Important functions:

| Function or attribute | Purpose |
|---|---|
| `LinearRegression()` | Create regression model |
| `fit(X, y)` | Learn regression coefficients |
| `predict(X)` | Generate predictions |
| `coef_` | Learned weights |
| `intercept_` | Learned intercept |
| `mean_squared_error()` | Calculate average squared error |

This small program demonstrates the mathematical calculation. Its MSE is calculated on training observations.

##### Q14. Why is X written as `[[1],[2],[3]]` instead of `[1, 2, 3]`?

Scikit-learn expects the input feature matrix to have the shape:

\[
(Number\ of\ samples,Number\ of\ features)
\]

```python
import numpy as np

X = np.array([1, 2, 3])

print(X.shape)

X = X.reshape(-1, 1)

print(X.shape)
```

**Output**

```text
(3,)
(3, 1)
```

Here, there are three samples containing one feature each.

##### Q15. What are the assumptions of Linear Regression?

- The expected target has a linear relationship with the input features.
- Errors have zero conditional mean.
- Observations or errors are appropriately independent.
- Error variance is constant for standard ordinary least squares inference.
- Input features should avoid perfect multicollinearity.
- Normally distributed errors are commonly assumed for classical small-sample statistical inference.

**Important:** Input features themselves do not have to follow a normal distribution.

##### Q16. What are the advantages and disadvantages of Linear Regression?

| Advantages | Disadvantages |
|---|---|
| Simple to understand | Limited when relationships are strongly nonlinear |
| Easy to implement | Sensitive to outliers |
| Interpretable coefficients | Multicollinearity can destabilize coefficients |
| Fast prediction | Can underfit complex relationships |
| Useful baseline model | Requires appropriate feature representation |

##### Q17. Does Linear Regression always use gradient descent?

**No.**

Linear Regression can be solved using different methods:

- Direct least squares solutions.
- Matrix decomposition methods.
- Gradient descent.
- Stochastic gradient descent.

Scikit-learn's ordinary `LinearRegression` generally uses least squares solvers.

`SGDRegressor` can be used for gradient-based regression training.

##### Q18. What is the gradient descent update for Linear Regression?

For:

\[
\hat y=wx+b
\]

Cost function:

\[
J(w,b)=\frac1n\sum(\hat y_i-y_i)^2
\]

Gradients:

\[
\frac{\partial J}{\partial w}
=\frac2n\sum(\hat y_i-y_i)x_i
\]

\[
\frac{\partial J}{\partial b}
=\frac2n\sum(\hat y_i-y_i)
\]

Update:

\[
w_{new}=w-\alpha\frac{\partial J}{\partial w}
\]

\[
b_{new}=b-\alpha\frac{\partial J}{\partial b}
\]

Here, \(\alpha\) is the learning rate.

##### Q19. What is the computational complexity of Linear Regression?

For n observations and d features:

| Operation | Typical complexity |
|---|---|
| Simple Linear Regression fitting | O(n) |
| Dense least squares fitting when \(n\geq d\) | Approximately O(nd²) |
| Gradient descent per full iteration | O(nd) |
| Prediction for one observation | O(d) |

Actual training complexity depends on the solver and data representation.

---

### 3. Multiple Linear Regression

##### Q20. What is Multiple Linear Regression?

Multiple Linear Regression predicts a continuous target using two or more independent variables.

\[
\boxed{\hat y=b_0+b_1x_1+b_2x_2+\cdots+b_nx_n}
\]

Example:

\[
Price=b_0+b_1(Area)+b_2(Bedrooms)+b_3(Age)
\]

Each coefficient represents the expected change in the prediction for a one-unit change in that feature while keeping other features constant.

##### Q21. What is the difference between Simple and Multiple Linear Regression?

| Simple Linear Regression | Multiple Linear Regression |
|---|---|
| One independent variable | Multiple independent variables |
| \(y=mx+c\) | \(y=b_0+b_1x_1+\cdots\) |
| Straight line for one feature | Plane or higher-dimensional hyperplane |
| Easier visualization | More difficult visualization |
| Example salary using experience | Salary using experience, education and skills |

##### Q22. Calculate a prediction using Multiple Linear Regression.

Given:

\[
\hat y=10+2x_1+3x_2
\]

Where:

\[
x_1=3,\quad x_2=2
\]

\[
\hat y=10+2(3)+3(2)
\]

\[
=10+6+6=\boxed{22}
\]

##### Q23. Write a Python program to implement Multiple Linear Regression.

```python
from sklearn.linear_model import LinearRegression

X = [
    [1, 1],
    [1, 2],
    [2, 1],
    [2, 2]
]

y = [15, 18, 17, 20]

model = LinearRegression()

model.fit(X, y)

print(model.coef_.round(2))

print(round(model.intercept_, 2))

print(model.predict([[3, 2]]).round(2))
```

**Verified output**

```text
[2. 3.]
10.0
[22.]
```

The learned equation is:

\[
\hat y=10+2x_1+3x_2
\]

##### Q24. What is multicollinearity?

Multicollinearity occurs when two or more input features are strongly related to each other.

Example:

- Height in centimeters.
- Height in meters.

These features contain the same information.

Problems:

- Unstable regression coefficients.
- Difficulty interpreting individual feature contributions.
- High sensitivity to training-data changes.

Possible solutions:

- Remove redundant features.
- Apply Ridge Regression.
- Apply PCA.
- Use suitable feature selection.

##### Q25. What is Polynomial Regression?

Polynomial Regression captures nonlinear relationships by including powers of input features.

Example:

\[
y=b_0+b_1x+b_2x^2
\]

It can represent a curved relationship.

It is still linear in its learned coefficients.

Increasing the polynomial degree excessively can cause overfitting.

---

### 4. Logistic Regression

##### Q26. What is Logistic Regression?

Logistic Regression is a supervised learning algorithm primarily used for classification.

It estimates class probabilities using a linear combination of features and a suitable probability transformation.

Applications:

- Spam detection.
- Fraud detection.
- Employee attrition prediction.
- Pass or fail prediction.
- Binary image classification using extracted features.

##### Q27. Why is Logistic Regression used for classification?

Ordinary Linear Regression can produce outputs outside the range 0 to 1.

Binary Logistic Regression applies the sigmoid function to produce a value between 0 and 1.

This value is interpreted as an estimated probability of belonging to the positive class.

##### Q28. What is the sigmoid function?

The sigmoid function converts a real-valued input into a value between 0 and 1.

\[
\boxed{\sigma(z)=\frac{1}{1+e^{-z}}}
\]

Where:

\[
z=w_1x_1+w_2x_2+\cdots+b
\]

Important values:

| Input \(z\) | Sigmoid output |
|---:|---:|
| −5 | 0.0067 |
| −2 | 0.1192 |
| −1 | 0.2689 |
| 0 | 0.5000 |
| 1 | 0.7311 |
| 2 | 0.8808 |
| 5 | 0.9933 |

The sigmoid curve is S-shaped.

**Important property**

\[
\sigma(0)=0.5
\]

##### Q29. How does Logistic Regression work?

1. Receive input features.
2. Calculate the weighted sum of input values.
3. Add bias.
4. Apply the sigmoid function for binary classification.
5. Calculate the predicted probability.
6. Calculate classification loss.
7. Optimize weights and bias during training.
8. Apply a decision threshold during classification.

```mermaid
flowchart TD
    A["Input features"] --> B["Weighted sum plus bias"]
    B --> C["Sigmoid function"]
    C --> D["Probability"]
    D --> E{"Probability at least 0.5?"}
    E -->|Yes| F["Class 1"]
    E -->|No| G["Class 0"]
```

##### Q30. Solve a Logistic Regression prediction problem.

Given:

\[
w_1=0.5,\quad w_2=1
\]

\[
x_1=2,\quad x_2=3
\]

\[
b=-2
\]

**Step 1 — Calculate weighted sum**

\[
z=w_1x_1+w_2x_2+b
\]

\[
=0.5(2)+1(3)-2
\]

\[
=1+3-2=2
\]

**Step 2 — Apply sigmoid**

\[
P=\frac1{1+e^{-2}}
\]

Given:

\[
e^{-2}\approx0.1353
\]

\[
P=\frac1{1.1353}
\]

\[
=\boxed{0.8808}
\]

**Step 3 — Apply threshold**

Threshold = 0.5.

\[
0.8808>0.5
\]

**Predicted class = 1.**

##### Q31. What is a decision threshold?

A decision threshold converts a predicted probability into a class label.

For a threshold of 0.5, using the convention that equality belongs to class 1:

\[
\hat y=
\begin{cases}
1 & p\geq0.5\\
0 & p<0.5
\end{cases}
\]

| Probability | Threshold | Predicted class |
|---:|---:|---:|
| 0.85 | 0.5 | 1 |
| 0.40 | 0.5 | 0 |
| 0.65 | 0.7 | 0 |
| 0.65 | 0.3 | 1 |

Tie handling at the threshold can depend on the implementation.

##### Q32. What happens if we increase or decrease the classification threshold?

| Increase threshold | Decrease threshold |
|---|---|
| Fewer positive predictions | More positive predictions |
| False positives generally decrease | False positives can increase |
| False negatives can increase | False negatives generally decrease |
| Recall can decrease | Recall can increase |

Example:

A surveillance system predicts an intrusion probability of 0.65.

- Threshold 0.5 → Intrusion alert.
- Threshold 0.8 → No intrusion alert.

The threshold should be selected using validation data according to the cost of missed intrusions and unnecessary alerts.

##### Q33. What is the decision boundary in Logistic Regression?

A decision boundary separates different predicted classes in the feature space.

For binary Logistic Regression with threshold 0.5:

\[
\sigma(z)=0.5
\]

Therefore:

\[
z=0
\]

For two input features:

\[
w_1x_1+w_2x_2+b=0
\]

This represents a straight-line decision boundary in the original two-dimensional feature space.

##### Q34. What loss function is used in Logistic Regression?

Binary Logistic Regression commonly uses **Binary Cross-Entropy**, also called log loss.

\[
\boxed{
L=-[y\ln(p)+(1-y)\ln(1-p)]
}
\]

Where:

- \(y\) is the actual class.
- \(p\) is the predicted probability of class 1.

For \(y=1\):

\[
L=-\ln(p)
\]

For \(y=0\):

\[
L=-\ln(1-p)
\]

##### Q35. Calculate binary cross-entropy for correct and incorrect predictions.

Suppose the actual class is 1.

**Case 1 — Predicted probability = 0.9**

\[
L=-\ln(0.9)=0.1054
\]

**Case 2 — Predicted probability = 0.1**

\[
L=-\ln(0.1)=2.3026
\]

| Actual class | Predicted probability | Loss |
|---:|---:|---:|
| 1 | 0.9 | 0.1054 |
| 1 | 0.1 | 2.3026 |

A confidently incorrect prediction receives a much larger penalty.

##### Q36. Why is binary cross-entropy preferred over MSE in Logistic Regression?

- Directly measures the quality of predicted class probabilities through log loss.
- Strongly penalizes confident incorrect predictions.
- Corresponds to the negative log-likelihood of a Bernoulli model.
- Produces a convex objective for standard binary Logistic Regression.
- Provides convenient gradients during optimization.

Using MSE with sigmoid outputs can create a more difficult optimization problem.

##### Q37. What are odds and log-odds?

Odds represent the ratio of the probability of an event occurring to the probability of it not occurring.

\[
Odds=\frac{p}{1-p}
\]

For:

\[
p=0.8
\]

\[
Odds=\frac{0.8}{0.2}=4
\]

Log-odds:

\[
\log\left(\frac{p}{1-p}\right)=w^Tx+b
\]

Logistic Regression models the log-odds as a linear function of input features.

##### Q38. Can Logistic Regression perform multiclass classification?

Yes.

Two common approaches are:

**One-vs-Rest**

- Train separate binary classifiers.
- Each classifier distinguishes one class from all remaining classes.

**Multinomial Logistic Regression**

- Learns scores for multiple classes jointly.
- Uses the softmax function to calculate class probabilities.

\[
P(y=i)=\frac{e^{z_i}}{\sum_j e^{z_j}}
\]

The softmax probabilities sum to 1.

##### Q39. Write a Python program to implement Logistic Regression.

```python
from sklearn.linear_model import LogisticRegression

X = [[-2], [-1], [1], [2]]

y = [0, 0, 1, 1]

model = LogisticRegression()

model.fit(X, y)

print(model.predict([[-1], [1]]))

print(model.predict_proba([[-1], [1]]).round(3))
```

**Verified output**

```text
[0 1]

[[0.732 0.268]
 [0.268 0.732]]
```

`predict_proba()` returns an estimated probability for each class.

For the first observation:

- Probability of class 0 = 0.732.
- Probability of class 1 = 0.268.

Therefore, class 0 is predicted.

##### Q40. What are the important Logistic Regression hyperparameters?

| Hyperparameter | Purpose |
|---|---|
| `C` | Inverse regularization strength |
| `solver` | Optimization method |
| `max_iter` | Maximum optimization iterations |
| `class_weight` | Importance assigned to classes |
| `tol` | Convergence tolerance |
| `fit_intercept` | Whether an intercept is learned |

**Important MCQ**

- Smaller C → Stronger regularization.
- Larger C → Weaker regularization.

##### Q41. What are the advantages and disadvantages of Logistic Regression?

| Advantages | Disadvantages |
|---|---|
| Simple and interpretable | Limited by a linear decision boundary with ordinary features |
| Provides estimated probabilities | May require feature engineering for complex relationships |
| Efficient baseline classifier | Can be affected by extreme feature values |
| Supports regularization | Multicollinearity can complicate interpretation |

Feature scaling is generally useful, particularly for numerical optimization and regularization.

##### Q42. What is the difference between Linear Regression and Logistic Regression?

**Very important assessment question.**

| Feature | Linear Regression | Logistic Regression |
|---|---|---|
| Learning type | Supervised | Supervised |
| Problem | Regression | Classification |
| Output | Continuous value | Class probability and predicted class |
| Output range | Unbounded in ordinary regression | Binary probability between 0 and 1 |
| Equation | \(w^Tx+b\) | \(\sigma(w^Tx+b)\) |
| Function | Linear | Sigmoid for binary classification |
| Typical loss | MSE | Cross-entropy |
| Evaluation | MAE, MSE, RMSE, R² | Accuracy, Precision, Recall, F1 |
| Example | House price | Spam detection |

---

### 5. Decision Tree

##### Q43. What is a Decision Tree?

A Decision Tree is a supervised learning algorithm that makes predictions by repeatedly dividing data according to feature-based conditions.

It supports:

- Classification.
- Regression.

The structure resembles a flowchart.

##### Q44. Explain the structure of a Decision Tree.

```mermaid
flowchart TD
    A{"Attendance at least 75%?"}
    A -->|Yes| B{"Study hours at least 3?"}
    A -->|No| C["Fail"]
    B -->|Yes| D["Pass"]
    B -->|No| E["Fail"]
```

| Component | Meaning |
|---|---|
| Root node | First decision node |
| Internal node | Intermediate decision |
| Branch | Outcome of a condition |
| Leaf node | Final prediction |
| Parent node | Node that is split |
| Child node | Node created after splitting |
| Depth | Number of edges from the root |

##### Q45. How does a Decision Tree work?

1. Start with all training observations at the root.
2. Evaluate possible feature splits.
3. Calculate the quality of each split.
4. Select a split that provides the greatest impurity reduction.
5. Divide observations into child nodes.
6. Repeat recursively.
7. Stop when a stopping condition is satisfied.
8. Assign a prediction to each leaf.

For classification, the leaf usually predicts a majority class.

For regression using squared error, the leaf predicts the average target value.

##### Q46. What is node purity and impurity?

A node is pure when all its observations belong to the same class.

Example:

| Node | Pass | Fail | Interpretation |
|---|---:|---:|---|
| A | 10 | 0 | Pure |
| B | 8 | 2 | Partially impure |
| C | 5 | 5 | Maximum binary impurity |

A Decision Tree attempts to create child nodes having lower impurity.

##### Q47. What is entropy?

Entropy measures uncertainty or impurity in a dataset.

\[
\boxed{
H(S)=-\sum_{i=1}^{k}p_i\log_2p_i
}
\]

For binary classification:

\[
H(S)=-p\log_2p-q\log_2q
\]

Where \(p\) and \(q\) represent class proportions.

| Distribution | Entropy |
|---|---:|
| 100% positive, 0% negative | 0 |
| 90% positive, 10% negative | 0.469 |
| 75% positive, 25% negative | 0.811 |
| 50% positive, 50% negative | 1 |

For binary classification:

- Minimum entropy = 0.
- Maximum entropy = 1.

For k equally probable classes, maximum entropy is \(\log_2 k\).

##### Q48. Calculate entropy for a dataset containing four positive and four negative observations.

Total observations:

\[
4+4=8
\]

\[
P(+)=\frac48=0.5
\]

\[
P(-)=\frac48=0.5
\]

Apply entropy formula:

\[
H(S)=-0.5\log_2(0.5)-0.5\log_2(0.5)
\]

Since:

\[
\log_2(0.5)=-1
\]

\[
H(S)=-0.5(-1)-0.5(-1)
\]

\[
=\boxed{1}
\]

The node has maximum binary uncertainty.

##### Q49. Calculate entropy for a dataset containing three positive and one negative observation.

\[
P(+)=\frac34=0.75
\]

\[
P(-)=\frac14=0.25
\]

\[
H(S)=-0.75\log_2(0.75)-0.25\log_2(0.25)
\]

Using:

\[
\log_2(0.75)\approx-0.415
\]

\[
\log_2(0.25)=-2
\]

\[
H(S)=0.3113+0.5
\]

\[
=\boxed{0.8113}
\]

##### Q50. What is Information Gain?

Information Gain measures how much entropy decreases after splitting a dataset.

\[
\boxed{
IG=Entropy(Parent)-Weighted\ Entropy(Children)
}
\]

For two child nodes:

\[
IG=H(S)-\left[
\frac{|S_L|}{|S|}H(S_L)+
\frac{|S_R|}{|S|}H(S_R)
\right]
\]

A larger Information Gain represents a better entropy-based split.

##### Q51. Calculate Information Gain for the following Decision Tree split.

| Node | Positive | Negative | Total |
|---|---:|---:|---:|
| Parent | 3 | 3 | 6 |
| Left child | 0 | 2 | 2 |
| Right child | 3 | 1 | 4 |

**Step 1 — Parent entropy**

\[
H(Parent)=1
\]

The parent has equal class proportions.

**Step 2 — Left child entropy**

All observations belong to a single class.

\[
H(Left)=0
\]

**Step 3 — Right child entropy**

\[
H(Right)=0.8113
\]

**Step 4 — Weighted entropy**

\[
Weighted\ Entropy=
\frac26(0)+\frac46(0.8113)
\]

\[
=0.5409
\]

**Step 5 — Information Gain**

\[
IG=1-0.5409
\]

\[
=\boxed{0.4591}
\]

##### Q52. What is the Gini Index?

Gini impurity measures how mixed the class labels are within a node.

\[
\boxed{Gini=1-\sum_{i=1}^{k}p_i^2}
\]

For binary classification:

\[
Gini=1-(p^2+q^2)
\]

| Distribution | Gini impurity |
|---|---:|
| 100% and 0% | 0 |
| 90% and 10% | 0.18 |
| 75% and 25% | 0.375 |
| 50% and 50% | 0.5 |

For binary classification, maximum Gini impurity is 0.5.

##### Q53. Calculate Gini impurity for a node containing six positive and four negative samples.

\[
P(+)=\frac6{10}=0.6
\]

\[
P(-)=\frac4{10}=0.4
\]

\[
Gini=1-(0.6^2+0.4^2)
\]

\[
=1-(0.36+0.16)
\]

\[
=\boxed{0.48}
\]

##### Q54. Calculate Gini reduction for the split used in Q51.

**Parent**

\[
Gini(Parent)=1-(0.5^2+0.5^2)
\]

\[
=0.5
\]

**Left child**

\[
Gini(Left)=0
\]

**Right child**

\[
Gini(Right)=1-(0.75^2+0.25^2)
\]

\[
=1-(0.5625+0.0625)=0.375
\]

**Weighted Gini**

\[
=\frac26(0)+\frac46(0.375)
\]

\[
=0.25
\]

**Gini reduction**

\[
=0.5-0.25=\boxed{0.25}
\]

##### Q55. What is the difference between entropy and Gini impurity?

| Entropy | Gini impurity |
|---|---|
| Measures uncertainty | Measures class impurity |
| Uses logarithms | Uses squared probabilities |
| Binary range 0 to 1 | Binary range 0 to 0.5 |
| Pure node value is 0 | Pure node value is 0 |
| Used with Information Gain | Used with Gini reduction |
| Slightly more mathematical computation | Simpler calculation |

Both criteria often produce similar decision trees.

##### Q56. How does a Decision Tree select the best feature?

Suppose three candidate splits produce:

| Feature | Information Gain |
|---|---:|
| Age | 0.20 |
| Attendance | 0.45 |
| Study Hours | 0.30 |

The tree selects **Attendance** because it provides the highest Information Gain.

For a Gini-based tree, the best candidate has the largest Gini reduction or lowest weighted child Gini at the current node.

##### Q57. How does a Decision Tree handle continuous numerical features?

It evaluates candidate threshold values.

Example:

| Age | Class |
|---:|---|
| 20 | A |
| 22 | A |
| 30 | B |
| 32 | B |

A suitable threshold is:

\[
\frac{22+30}{2}=26
\]

Decision:

```text
Age ≤ 26 → Class A
Age > 26 → Class B
```

This split creates two pure child nodes.

##### Q58. What are ID3, C4.5 and CART?

| Algorithm | Common splitting criterion | Important property |
|---|---|---|
| ID3 | Information Gain | Originally designed for categorical classification |
| C4.5 | Gain Ratio | Supports continuous features and pruning |
| CART | Gini or regression error criteria | Binary splits, classification and regression |

Scikit-learn Decision Trees use a CART-style binary tree implementation.

##### Q59. Why do Decision Trees overfit?

An unrestricted tree can repeatedly split training observations until many leaves contain very few samples.

It may learn:

- Noise.
- Exceptional observations.
- Accidental relationships.
- Training-specific patterns.

This generally increases variance and can reduce performance on unseen data.

##### Q60. What is pruning?

Pruning reduces unnecessary tree complexity to improve generalization.

Two main types:

**Pre-pruning**

Stops the tree from growing excessively during training.

Important parameters:

- `max_depth`
- `min_samples_split`
- `min_samples_leaf`
- `max_leaf_nodes`

**Post-pruning**

Builds a tree and subsequently removes branches whose predictive benefit does not justify their complexity.

Scikit-learn supports cost-complexity pruning using `ccp_alpha`.

##### Q61. What is the difference between pre-pruning and post-pruning?

| Pre-pruning | Post-pruning |
|---|---|
| Applied while growing the tree | Applied after initial growth |
| Prevents unnecessary splits | Removes unnecessary branches |
| Can reduce training computation | Requires initial tree construction |
| Example `max_depth` | Example `ccp_alpha` |

##### Q62. What are the important Decision Tree hyperparameters?

| Hyperparameter | Meaning |
|---|---|
| `criterion` | Split-quality measurement |
| `max_depth` | Maximum tree depth |
| `min_samples_split` | Minimum observations required to split a node |
| `min_samples_leaf` | Minimum observations required in a leaf |
| `max_features` | Features considered during split selection |
| `max_leaf_nodes` | Maximum number of leaf nodes |
| `class_weight` | Relative importance of classes |
| `ccp_alpha` | Cost-complexity pruning strength |
| `random_state` | Reproducibility |

Increasing `min_samples_leaf` or decreasing `max_depth` generally reduces tree complexity.

##### Q63. Write a program to implement Decision Tree classification.

```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.tree import export_text

X = [[1], [2], [3], [4], [5], [6]]

y = [0, 0, 1, 0, 1, 1]

model = DecisionTreeClassifier(
    criterion="entropy",
    max_depth=1,
    random_state=42
)

model.fit(X, y)

print(export_text(model))

print(model.predict([[1.5], [5]]))
```

**Verified output**

```text
|--- feature_0 <= 2.50
|   |--- class: 0
|--- feature_0 >  2.50
|   |--- class: 1

[0 1]
```

The selected threshold is 2.5.

The split produces the same class distribution used in the Information Gain numerical example.

##### Q64. How does a Decision Tree Regressor work?

A Decision Tree Regressor predicts continuous values.

It selects splits that reduce numerical prediction error, commonly squared error.

Consider:

| X | Y |
|---:|---:|
| 1 | 2 |
| 2 | 4 |
| 3 | 10 |
| 4 | 12 |

A threshold of 2.5 produces two groups.

Left group:

\[
[2,4]
\]

\[
Prediction=\frac{2+4}{2}=3
\]

Right group:

\[
[10,12]
\]

\[
Prediction=\frac{10+12}{2}=11
\]

##### Q65. Write a program to implement Decision Tree Regression.

```python
from sklearn.tree import DecisionTreeRegressor

X = [[1], [2], [3], [4]]

y = [2, 4, 10, 12]

model = DecisionTreeRegressor(
    max_depth=1,
    random_state=42
)

model.fit(X, y)

print(model.predict([[1.5], [3.5]]))
```

**Verified output**

```text
[ 3. 11.]
```

##### Q66. What is the difference between Decision Tree Classifier and Decision Tree Regressor?

| Classifier | Regressor |
|---|---|
| Predicts class labels | Predicts numerical values |
| Gini, entropy or log loss | Squared error or other regression criteria |
| Usually majority-class prediction | Usually mean target prediction |
| Accuracy and F1-score | MAE and MSE |

##### Q67. What are the advantages and disadvantages of Decision Trees?

| Advantages | Disadvantages |
|---|---|
| Easy to interpret | Can overfit |
| Supports nonlinear patterns | Sensitive to small data changes |
| Usually does not require scaling | Greedy splitting may miss globally better trees |
| Captures feature interactions | Deep trees become difficult to understand |
| Supports classification and regression | Can favor certain high-cardinality features |

**Complexity**

For a balanced tree with n samples and d features, training is often approximately O(dn log n). Prediction requires O(tree depth) comparisons.

---

### 6. K-Nearest Neighbours (KNN)

##### Q68. What is KNN?

K-Nearest Neighbours is a supervised, non-parametric, instance-based machine learning algorithm.

It predicts the output of a new observation using the K nearest training observations.

It supports:

- Classification using majority voting.
- Regression using neighbour target averages.

##### Q69. Why is KNN called a lazy learning algorithm?

KNN mainly stores training examples during fitting.

Most of the computation is performed when a new observation needs to be classified.

Therefore:

- Training can be inexpensive.
- Prediction can be expensive.
- Memory requirements can be high for large datasets.

##### Q70. How does KNN classification work?

1. Select the number of neighbours K.
2. Receive a new observation.
3. Calculate its distance from training observations.
4. Find the K nearest observations.
5. Obtain their class labels.
6. Count class votes.
7. Predict the majority class.

##### Q71. Solve a KNN classification problem using Euclidean distance.

Given:

| Point | X | Y | Class |
|---|---:|---:|---|
| A | 1 | 1 | Red |
| B | 2 | 2 | Red |
| C | 3 | 3 | Blue |
| D | 6 | 6 | Blue |
| E | 7 | 7 | Blue |

Classify:

\[
Q=(2,1)
\]

Using:

\[
K=3
\]

**Step 1 — Calculate distances**

\[
d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}
\]

| Point | Calculation | Distance |
|---|---|---:|
| A | \(\sqrt{(2-1)^2+(1-1)^2}\) | 1 |
| B | \(\sqrt{(2-2)^2+(1-2)^2}\) | 1 |
| C | \(\sqrt{(2-3)^2+(1-3)^2}\) | 2.236 |
| D | \(\sqrt{(2-6)^2+(1-6)^2}\) | 6.403 |
| E | \(\sqrt{(2-7)^2+(1-7)^2}\) | 7.810 |

**Step 2 — Select three nearest neighbours**

| Point | Class |
|---|---|
| A | Red |
| B | Red |
| C | Blue |

**Step 3 — Majority voting**

- Red = 2 votes.
- Blue = 1 vote.

**Predicted class = Red.**

##### Q72. How does KNN regression work?

KNN regression calculates the average target value of the K nearest neighbours when uniform weighting is used.

Suppose the three nearest houses have prices:

\[
[20,25,30]\text{ lakh}
\]

\[
Predicted\ Price=\frac{20+25+30}{3}
\]

\[
=\boxed{25\text{ lakh}}
\]

##### Q73. What is the role of K in KNN?

K determines how many neighbouring observations influence a prediction.

| Small K | Large K |
|---|---|
| More sensitive to nearby observations | Considers a broader neighbourhood |
| More complex decision boundary | Smoother decision boundary |
| Lower bias in many cases | Higher bias in many cases |
| Higher variance | Lower variance |
| Greater overfitting risk | Greater underfitting risk |

##### Q74. What happens when K = 1?

The new observation receives the class of its closest training example.

Advantages:

- Simple.
- Captures highly local patterns.

Disadvantages:

- Sensitive to noise.
- Sensitive to incorrectly labeled examples.
- Can overfit.
- One unusual observation can change the prediction.

##### Q75. What happens when K equals the number of training observations?

Every training observation participates in prediction.

With uniform weighting in classification, every query receives the global majority class, subject to tie handling.

This typically causes severe underfitting.

##### Q76. Why is an odd value of K often preferred?

For binary classification, an odd K prevents equal vote counts when exactly K neighbours participate in ordinary uniform voting.

Example:

- K = 4 → Two votes for each class are possible.
- K = 5 → A majority exists.

Odd K does not guarantee the absence of ties in multiclass classification.

##### Q77. How do you select the best value of K?

1. Split data into training and testing sets.
2. Select candidate values of K.
3. Use cross-validation on training data.
4. Compare validation performance.
5. Select the best suitable K.
6. Refit the model on the complete training data.
7. Evaluate once using testing data.

A common starting heuristic is:

\[
K\approx\sqrt n
\]

This is only a starting point. Cross-validation is a stronger selection method.

##### Q78. What are the distance metrics used in KNN?

| Distance | Formula |
|---|---|
| Euclidean | \(\sqrt{\sum(x_i-y_i)^2}\) |
| Manhattan | \(\sum|x_i-y_i|\) |
| Minkowski | \((\sum|x_i-y_i|^p)^{1/p}\) |
| Chebyshev | \(\max|x_i-y_i|\) |
| Hamming | Proportion or count of differing positions |

For Minkowski distance:

- \(p=1\) gives Manhattan distance.
- \(p=2\) gives Euclidean distance.

##### Q79. What is weighted KNN?

Weighted KNN gives greater importance to closer neighbours.

A common weighting formula is:

\[
Weight=\frac1{Distance}
\]

Suppose:

| Neighbour | Class | Distance | Weight |
|---|---|---:|---:|
| A | Red | 1 | 1 |
| B | Blue | 3 | 0.333 |
| C | Blue | 4 | 0.25 |

Uniform voting:

- Red = 1.
- Blue = 2.
- Prediction = Blue.

Weighted voting:

- Red = 1.
- Blue = 0.583.
- Prediction = Red.

Exact zero-distance observations require special handling.

##### Q80. Why is feature scaling important in KNN?

KNN calculates distances between observations.

A feature with a large numerical range can dominate the distance.

Example:

- Age ranges from 18 to 60.
- Salary ranges from 20,000 to 2,00,000.

Without scaling, salary may dominate the distance calculation simply because of its numerical units.

Common solutions:

- `StandardScaler`
- `MinMaxScaler`
- `RobustScaler`

##### Q81. Write a Python program to implement KNN classification.

```python
from sklearn.neighbors import KNeighborsClassifier

X = [[1], [4], [6], [9], [12]]

y = ["A", "A", "B", "B", "B"]

model = KNeighborsClassifier(n_neighbors=3)

model.fit(X, y)

query = [[4.5]]

distances, indices = model.kneighbors(query)

print(distances)
print(indices)

print(model.predict(query))

print(model.predict_proba(query).round(3))
```

**Verified output**

```text
[[0.5 1.5 3.5]]

[[1 2 0]]

['A']

[[0.667 0.333]]
```

Three nearest points:

| Value | Distance | Class |
|---:|---:|---|
| 4 | 0.5 | A |
| 6 | 1.5 | B |
| 1 | 3.5 | A |

Class A receives two of the three votes.

##### Q82. What are the important hyperparameters of KNN?

| Hyperparameter | Purpose |
|---|---|
| `n_neighbors` | Number of nearest neighbours |
| `weights` | Uniform or distance-based voting |
| `metric` | Distance measurement |
| `p` | Minkowski distance parameter |
| `algorithm` | Neighbour search implementation |
| `leaf_size` | Tree-based search configuration |

Neighbour search methods include:

- Brute force.
- KD Tree.
- Ball Tree.

##### Q83. What are the advantages and disadvantages of KNN?

| Advantages | Disadvantages |
|---|---|
| Simple to understand | Slow prediction for large datasets |
| Minimal explicit training | Stores training observations |
| Supports nonlinear boundaries | Sensitive to feature scaling |
| Supports classification and regression | Sensitive to irrelevant features |
| Few main hyperparameters | Performance may degrade in high dimensions |

##### Q84. What is the time and space complexity of KNN?

For brute-force KNN with n observations and d features:

| Operation | Complexity |
|---|---|
| Store training data | O(nd) space |
| Distance calculations for one query | O(nd) time |
| Full sorting of distances | O(n log n) |
| Selecting K neighbours with a heap | O(n log K) |

Alternative search methods can improve performance for suitable datasets.

##### Q85. Why is KNN suitable for handwritten digit classification?

An 8 × 8 digit image contains 64 pixel features.

A digit classifier can:

1. Flatten each image into a 64-element vector.
2. Store labeled training images.
3. Calculate distances between a new image and training images.
4. Find the K nearest images.
5. Predict the digit using majority voting.

This connects directly with your Digits classification practical.

KNN works as a useful baseline, although it may become computationally expensive for large, high-resolution image datasets.

---

### 7. Naive Bayes

##### Q86. What is Naive Bayes?

Naive Bayes is a supervised probabilistic classification algorithm based on Bayes' theorem.

It assumes that features are conditionally independent given the class.

Applications:

- Spam detection.
- Sentiment analysis.
- Document classification.
- Text categorization.
- Basic pattern recognition.

##### Q87. Why is it called Naive Bayes?

- **Bayes** because it uses Bayes' theorem.
- **Naive** because it makes the simplifying assumption that input features are conditionally independent given the class.

For example, in spam detection, the words “Free” and “Offer” are treated as conditionally independent after specifying whether an email is spam.

This assumption may be imperfect, but the classifier can still perform well.

##### Q88. What is the mathematical formula of Naive Bayes?

Bayes' theorem:

\[
P(C|X)=\frac{P(X|C)P(C)}{P(X)}
\]

Using conditional independence:

\[
P(C|X)\propto P(C)\prod_{i=1}^{n}P(x_i|C)
\]

The predicted class is:

\[
\boxed{
\hat C=\arg\max_C P(C)\prod_iP(x_i|C)
}
\]

The denominator is common to all candidate classes for a given observation.

##### Q89. How does Naive Bayes work?

1. Calculate the prior probability of each class.
2. Estimate feature likelihoods for each class.
3. Receive a new observation.
4. Calculate a score for every candidate class.
5. Select the class with the highest posterior probability.

##### Q90. Solve a Naive Bayes classification numerical problem.

An email contains the words Free and Offer.

Given:

| Probability | Value |
|---|---:|
| P(Spam) | 0.4 |
| P(Normal) | 0.6 |
| P(Free given Spam) | 0.8 |
| P(Offer given Spam) | 0.7 |
| P(Free given Normal) | 0.2 |
| P(Offer given Normal) | 0.1 |

Assume conditional independence.

**Step 1 — Spam score**

\[
Score(S)=0.4\times0.8\times0.7
\]

\[
=0.224
\]

**Step 2 — Normal score**

\[
Score(N)=0.6\times0.2\times0.1
\]

\[
=0.012
\]

**Step 3 — Normalize probabilities**

\[
P(Spam|Free,Offer)=
\frac{0.224}{0.224+0.012}
\]

\[
=\frac{0.224}{0.236}=0.9492
\]

**Answer**

- Spam probability ≈ 94.92%.
- Normal probability ≈ 5.08%.
- Predicted class = Spam.

##### Q91. What are the different types of Naive Bayes?

| Algorithm | Suitable data | Example |
|---|---|---|
| GaussianNB | Continuous numerical features | Height and weight |
| MultinomialNB | Nonnegative count-based features | Word frequencies |
| BernoulliNB | Binary features | Word present or absent |
| CategoricalNB | Encoded categorical features | Product categories |

##### Q92. How does Gaussian Naive Bayes work?

Gaussian Naive Bayes assumes that each numerical feature follows a Gaussian distribution within each class.

It estimates:

- Mean of each feature for each class.
- Variance of each feature for each class.
- Prior probability of each class.

Gaussian probability density:

\[
P(x|C)=
\frac{1}{\sqrt{2\pi\sigma_C^2}}
e^{-\frac{(x-\mu_C)^2}{2\sigma_C^2}}
\]

It is suitable for continuous-feature classification when the assumptions are reasonably useful.

##### Q93. What is the zero-frequency problem in Naive Bayes?

Suppose a word never appears in spam training emails.

The estimated probability may become:

\[
P(Word|Spam)=0
\]

Since Naive Bayes multiplies probabilities:

\[
0.6\times0.5\times0=0
\]

The complete class score becomes zero regardless of other evidence.

A common solution for discrete Naive Bayes models is smoothing.

##### Q94. What is Laplace smoothing?

Laplace smoothing adds 1 to each possible outcome count to avoid zero probabilities.

For multinomial word counts:

\[
P(Word|Class)=
\frac{Count(Word,Class)+1}
{Total\ words\ in\ class+Vocabulary\ size}
\]

Suppose:

- Word count = 0.
- Total words = 100.
- Vocabulary size = 20.

\[
P=\frac{0+1}{100+20}
\]

\[
=\frac1{120}=0.00833
\]

The probability is now nonzero.

In `MultinomialNB`, `alpha=1` represents Laplace smoothing.

##### Q95. Why does Naive Bayes commonly use logarithms?

Multiplying many small probabilities can produce extremely small numbers, causing numerical underflow.

Using logarithms converts multiplication into addition:

\[
\log P(C|X)\propto
\log P(C)+\sum_i\log P(x_i|C)
\]

This improves numerical stability.

##### Q96. Write a Python program to implement Naive Bayes.

```python
from sklearn.naive_bayes import BernoulliNB

X = [
    [1], [1], [1], [0],
    [1], [0], [0], [0], [0], [0]
]

y = [1] * 4 + [0] * 6

model = BernoulliNB(alpha=1)

model.fit(X, y)

print(model.predict([[1]]))

print(model.predict_proba([[1]]))
```

**Verified output**

```text
[1]

[[0.36 0.64]]
```

Class 1 receives the higher estimated probability.

For continuous datasets such as Iris and Wine, `GaussianNB()` is a suitable model to evaluate.

##### Q97. What are the advantages and disadvantages of Naive Bayes?

| Advantages | Disadvantages |
|---|---|
| Fast training and prediction | Conditional independence assumption may be unrealistic |
| Works well with high-dimensional text | Correlated features can distort probability estimates |
| Requires relatively few learned statistics | Probability estimates may be poorly calibrated |
| Useful with limited training data | Requires suitable feature distribution assumptions |

**Important parameters**

- `alpha` for discrete Naive Bayes smoothing.
- `var_smoothing` for GaussianNB numerical stability.
- `priors` or `class_prior` for class probabilities, depending on the estimator.

Training is typically O(nd) for standard implementations.

---

### 8. Support Vector Machine (SVM)

##### Q98. What is SVM?

Support Vector Machine is a supervised machine learning algorithm that finds a decision boundary separating classes while maximizing the margin between them.

It supports:

- Classification using SVC.
- Regression using SVR.
- Nonlinear decision boundaries through kernels.

##### Q99. What is a hyperplane?

A hyperplane is a decision boundary that separates observations in a feature space.

| Feature dimensions | Decision boundary |
|---|---|
| 1D | Point |
| 2D | Line |
| 3D | Plane |
| Higher dimensions | Hyperplane |

Mathematical equation:

\[
\boxed{w^Tx+b=0}
\]

##### Q100. What are support vectors?

Support vectors are training observations that influence the position of the SVM decision boundary.

They commonly lie on or within the margin boundaries.

In a soft-margin SVM, misclassified observations can also be support vectors.

##### Q101. What is the margin in SVM?

The margin describes the separation between the decision boundary and the closest supporting observations.

Under the standard SVM scaling convention:

\[
w^Tx+b=1
\]

\[
w^Tx+b=-1
\]

The full margin width is:

\[
\boxed{Margin=\frac2{\|w\|}}
\]

SVM attempts to maximize this margin while controlling classification errors.

##### Q102. Explain SVM using a simple numerical example.

Consider one-dimensional training observations.

| Point | Class |
|---:|---|
| 1 | A |
| 2 | A |
| 4 | B |
| 5 | B |

The nearest opposing observations are 2 and 4.

The maximum-margin boundary lies halfway between them.

\[
Boundary=\frac{2+4}{2}=3
\]

Support vectors:

\[
2,\quad4
\]

Full margin width:

\[
4-2=2
\]

Predictions:

- Input 2.5 → Class A.
- Input 3.5 → Class B.

##### Q103. What is the difference between hard-margin and soft-margin SVM?

| Hard-margin SVM | Soft-margin SVM |
|---|---|
| Requires separable training data | Allows margin violations |
| Enforces correct separation | Balances margin and classification errors |
| Sensitive to outliers | Generally more practical for noisy data |
| No permitted violations | Uses a penalty controlled by C |

##### Q104. What is the role of C in SVM?

C controls the penalty assigned to training margin violations.

| Small C | Large C |
|---|---|
| Stronger regularization | Weaker regularization |
| More tolerance for violations | Greater penalty for violations |
| Often wider margin | May produce a narrower margin |
| Possible underfitting | Possible overfitting |

##### Q105. What is the kernel trick?

The kernel trick enables SVM to learn nonlinear decision boundaries by computing similarities corresponding to a transformed feature space without explicitly constructing all transformed coordinates.

Example:

Suppose one class forms a circle surrounded by another class.

A straight line cannot separate them correctly.

An appropriate nonlinear kernel may create a boundary that separates the two groups.

##### Q106. What are the different types of SVM kernels?

| Kernel | Formula or property | Application |
|---|---|---|
| Linear | \(x^Tz\) | Approximately linear relationships |
| Polynomial | \((\gamma x^Tz+r)^d\) | Polynomial relationships |
| RBF | \(e^{-\gamma\|x-z\|^2}\) | Flexible nonlinear boundaries |
| Sigmoid | \(\tanh(\gamma x^Tz+r)\) | Certain specialized nonlinear problems |

RBF stands for Radial Basis Function.

##### Q107. What is gamma in SVM?

Gamma controls the influence of individual training observations in kernels such as RBF.

\[
K(x,z)=e^{-\gamma\|x-z\|^2}
\]

| Small gamma | Large gamma |
|---|---|
| Wider influence of observations | More localized influence |
| Smoother decision boundary | More complex decision boundary |
| Possible underfitting | Possible overfitting |

##### Q108. What is the difference between C and gamma?

| C | Gamma |
|---|---|
| Controls penalty for margin violations | Controls kernel influence |
| Controls regularization strength | Controls locality of the boundary |
| Relevant to linear and nonlinear SVC | Relevant to kernels such as RBF |
| High C can increase overfitting | High gamma can increase overfitting |

##### Q109. What is hinge loss?

Hinge loss is commonly associated with SVM classification.

For labels \(y\in\{-1,+1\}\):

\[
\boxed{L=\max(0,1-yf(x))}
\]

Example:

If:

\[
y=1,\quad f(x)=0.6
\]

Then:

\[
L=\max(0,1-0.6)=0.4
\]

If:

\[
y=1,\quad f(x)=1.5
\]

Then:

\[
L=\max(0,1-1.5)=0
\]

A correctly classified observation can still have positive hinge loss if it lies inside the margin.

##### Q110. Write a Python program to implement linear SVM.

```python
from sklearn.svm import SVC

X = [[1], [2], [4], [5]]

y = [0, 0, 1, 1]

model = SVC(
    kernel="linear",
    C=10
)

model.fit(X, y)

print(model.support_vectors_)

print(model.coef_)

print(model.intercept_)

print(model.predict([[2.5], [3.5]]))
```

**Verified output**

```text
[[2.]
 [4.]]

[[1.]]

[-3.]

[0 1]
```

The learned decision boundary is:

\[
1(x)-3=0
\]

\[
x=3
\]

##### Q111. Why is feature scaling important in SVM?

SVM uses distances, dot products and kernel calculations.

Features with larger numerical scales can dominate these operations and affect the decision boundary.

`StandardScaler` is commonly used before SVM training.

##### Q112. What are the advantages and disadvantages of SVM?

| Advantages | Disadvantages |
|---|---|
| Effective in high-dimensional spaces | Kernel-based training can be slow for large datasets |
| Supports nonlinear relationships | Sensitive to C and gamma |
| Maximum-margin principle | Requires suitable scaling |
| Useful for small and medium datasets | Nonlinear models are harder to interpret |

Kernel SVM training can scale approximately quadratically to cubically with the sample count, depending on the data and optimization procedure.

##### Q113. What is Support Vector Regression (SVR)?

SVR is the regression version of SVM.

It attempts to find a function whose predictions remain within an acceptable error margin called epsilon.

Observations having prediction errors within this tolerance receive no epsilon-insensitive loss.

Important hyperparameters:

- `C`
- `epsilon`
- `kernel`
- `gamma`

---

### 9. Random Forest and Ensemble Learning

##### Q114. What is ensemble learning?

Ensemble learning combines predictions from multiple models to improve predictive performance or stability.

Important ensemble techniques:

- Bagging.
- Boosting.
- Voting.
- Stacking.

##### Q115. What is Random Forest?

Random Forest is a supervised ensemble learning algorithm that combines multiple Decision Trees.

It supports:

- Classification.
- Regression.

Random Forest introduces randomness through:

- Bootstrap sampling of training observations.
- Random subsets of candidate features during splitting.

##### Q116. How does Random Forest work?

```mermaid
flowchart TD
    A["Training dataset"] --> B["Bootstrap sample 1"]
    A --> C["Bootstrap sample 2"]
    A --> D["Bootstrap sample 3"]
    B --> E["Decision Tree 1"]
    C --> F["Decision Tree 2"]
    D --> G["Decision Tree 3"]
    E --> H["Combine predictions"]
    F --> H
    G --> H
    H --> I["Final prediction"]
```

1. Create multiple bootstrap samples.
2. Train one Decision Tree on each sample.
3. Consider a random subset of features at each split.
4. Obtain predictions from all trees.
5. Combine their predictions.

Classification commonly uses voting or averaged class probabilities.

Regression commonly uses the average of numerical predictions.

##### Q117. What is bootstrap sampling?

Bootstrap sampling selects observations randomly **with replacement**.

Original dataset:

```text
[A, B, C, D, E]
```

Possible bootstrap samples:

```text
Sample 1 = [A, B, B, D, E]

Sample 2 = [C, C, A, E, E]

Sample 3 = [D, A, A, C, B]
```

Some observations appear multiple times, and some may be absent.

These differences help create diverse trees.

##### Q118. Approximately how many unique observations appear in a standard bootstrap sample?

Suppose n observations are sampled n times with replacement.

Probability that a particular observation is never selected:

\[
\left(1-\frac1n\right)^n
\]

For large n:

\[
\approx e^{-1}=0.368
\]

Therefore:

- Approximately 36.8% are omitted.
- Approximately 63.2% appear at least once.

##### Q119. What is an Out-of-Bag (OOB) sample?

An Out-of-Bag sample is an original training observation that was not selected in a particular tree's bootstrap sample.

It can be evaluated using trees that did not train on it.

This provides an internal estimate of model performance.

Scikit-learn configuration:

```python
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(
    n_estimators=100,
    bootstrap=True,
    oob_score=True,
    random_state=42
)
```

After fitting, the OOB score is available through `model.oob_score_`.

OOB evaluation does not eliminate the value of an independent final test set.

##### Q120. Calculate a Random Forest classification prediction using majority voting.

Suppose five trees predict:

```text
Tree 1 → Pass
Tree 2 → Fail
Tree 3 → Pass
Tree 4 → Pass
Tree 5 → Fail
```

Votes:

- Pass = 3.
- Fail = 2.

**Final majority-vote prediction = Pass.**

Scikit-learn's `RandomForestClassifier` combines the class probabilities produced by its trees and selects the class with the highest average probability.

##### Q121. Calculate a Random Forest regression prediction.

Suppose four trees predict:

\[
[100,120,110,130]
\]

\[
Prediction=\frac{100+120+110+130}{4}
\]

\[
=\boxed{115}
\]

##### Q122. Why does Random Forest generally reduce overfitting compared with a single Decision Tree?

Individual deep Decision Trees can have high variance.

Random Forest creates diverse trees using different samples and candidate features.

Averaging their predictions can reduce the effect of individual tree errors.

The reduction is strongest when the trees make less-correlated errors.

Random Forest can still overfit noisy or limited datasets.

##### Q123. What are the important Random Forest hyperparameters?

| Hyperparameter | Meaning |
|---|---|
| `n_estimators` | Number of trees |
| `max_depth` | Maximum depth of each tree |
| `max_features` | Features considered per split |
| `min_samples_split` | Minimum samples for splitting |
| `min_samples_leaf` | Minimum observations per leaf |
| `bootstrap` | Whether bootstrap sampling is used |
| `oob_score` | Whether to estimate OOB performance |
| `class_weight` | Relative class importance |
| `n_jobs` | Parallel execution configuration |
| `random_state` | Reproducibility |

##### Q124. Write a program to implement Random Forest classification on the Iris dataset.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

X, y = load_iris(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print(accuracy * 100)
```

**Verified output**

```text
90.0
```

The model correctly classified 27 of 30 testing observations in this execution.

##### Q125. What is the difference between Decision Tree and Random Forest?

| Decision Tree | Random Forest |
|---|---|
| Single tree | Multiple trees |
| More interpretable | Less interpretable |
| Usually faster training | Requires more computation |
| Higher overfitting risk | Usually lower variance |
| Sensitive to small data changes | Generally more stable |
| Lower memory requirement | Higher memory requirement |
| Usually no scaling required | Usually no scaling required |

##### Q126. What is bagging?

Bagging stands for **Bootstrap Aggregating**.

It trains multiple models independently using bootstrap samples and combines their predictions.

Main objective:

- Reduce variance.
- Improve stability.
- Reduce sensitivity to individual training observations.

Random Forest is an important bagging-based ensemble technique that also introduces feature randomness.

##### Q127. What is boosting?

Boosting combines multiple learners sequentially.

Each new learner attempts to improve the existing ensemble.

Common boosting algorithms:

- AdaBoost.
- Gradient Boosting.
- XGBoost.
- LightGBM.
- CatBoost.

Boosting can reduce bias and improve predictive accuracy, but excessive model complexity can cause overfitting.

##### Q128. How does AdaBoost work?

AdaBoost stands for Adaptive Boosting.

1. Assign initial weights to training observations.
2. Train a weak learner.
3. Identify incorrectly classified observations.
4. Increase their relative importance.
5. Train the next weak learner.
6. Combine learners using weighted predictions.

Common weak learners are shallow Decision Trees called decision stumps.

##### Q129. How does Gradient Boosting work?

Gradient Boosting repeatedly adds models to reduce the current ensemble's loss.

For squared-error regression:

1. Start with a basic prediction, commonly the target mean.
2. Calculate residuals.
3. Train a new tree to predict residuals.
4. Add a scaled version of the new tree's predictions.
5. Repeat.

General update:

\[
F_m(x)=F_{m-1}(x)+\eta h_m(x)
\]

Where:

- \(F_{m-1}\) is the current ensemble.
- \(h_m\) is the new learner.
- \(\eta\) is the learning rate.

More generally, new learners approximate negative loss gradients.

##### Q130. Solve one simple Gradient Boosting update.

Actual value:

\[
y=100
\]

Current prediction:

\[
F_0=70
\]

Residual:

\[
100-70=30
\]

Suppose the next tree predicts a correction of 30 and learning rate is 0.1.

\[
F_1=70+0.1(30)
\]

\[
=\boxed{73}
\]

The prediction moves from 70 toward the actual value of 100.

##### Q131. What is the difference between bagging and boosting?

| Bagging | Boosting |
|---|---|
| Models trained independently | Models trained sequentially |
| Often uses bootstrap samples | Focuses on correcting previous ensemble weaknesses |
| Primarily reduces variance | Often reduces bias |
| Easily parallelized across learners | Sequential dependencies between learners |
| Example Random Forest | Example AdaBoost and Gradient Boosting |
| Usually less sensitive to individual noisy observations | Some variants are sensitive to noisy labels |

##### Q132. What is the difference between voting and stacking?

**Voting**

Combines predictions using majority votes or averaged probabilities.

Example:

- KNN predicts A.
- SVM predicts A.
- Logistic Regression predicts B.

Majority voting predicts A.

**Stacking**

Trains an additional model called a meta-learner to combine the predictions of base models.

The meta-learner should be trained using suitable out-of-fold predictions to prevent leakage.

---

### 10. Ridge and Lasso Regression

##### Q133. What is regularization?

Regularization adds a penalty to a model's objective function to discourage excessive complexity.

\[
Regularized\ Loss=Original\ Loss+Penalty
\]

Objectives:

- Reduce overfitting.
- Control large coefficients.
- Improve generalization.
- Improve stability when features are correlated.

##### Q134. What is Ridge Regression?

Ridge Regression is Linear Regression with an L2 penalty.

A common objective is:

\[
\boxed{
J=\sum(y_i-\hat y_i)^2+
\lambda\sum_{j=1}^{d}w_j^2
}
\]

The intercept is generally excluded from the penalty.

Properties:

- Penalizes squared coefficient values.
- Shrinks coefficients toward zero.
- Usually retains all features.
- Useful when input features are correlated.

##### Q135. What is Lasso Regression?

Lasso stands for **Least Absolute Shrinkage and Selection Operator**.

It uses an L1 penalty.

A common objective is:

\[
\boxed{
J=\frac1{2n}\sum(y_i-\hat y_i)^2+
\lambda\sum_{j=1}^{d}|w_j|
}
\]

Properties:

- Penalizes absolute coefficient values.
- Can make some coefficients exactly zero.
- Performs embedded feature selection.
- Useful when many features are irrelevant.

Exact objective scaling conventions can differ across implementations.

##### Q136. Calculate L1 and L2 penalties for given weights.

Given:

\[
W=[3,-4,2]
\]

**L1 penalty**

\[
|3|+|-4|+|2|
\]

\[
=3+4+2=\boxed9
\]

**L2 squared penalty**

\[
3^2+(-4)^2+2^2
\]

\[
=9+16+4=\boxed{29}
\]

If the regularization coefficient is 0.1:

\[
L1=0.1(9)=0.9
\]

\[
L2=0.1(29)=2.9
\]

##### Q137. What is the difference between Ridge and Lasso Regression?

| Ridge Regression | Lasso Regression |
|---|---|
| L2 regularization | L1 regularization |
| Sum of squared coefficients | Sum of absolute coefficients |
| Usually shrinks coefficients without eliminating them | Can eliminate features |
| Useful for correlated predictors | Useful for sparse models |
| Usually retains all features | Performs feature selection |
| `Ridge()` | `Lasso()` |

Both generally benefit from feature scaling so the penalty treats feature units appropriately.

##### Q138. What happens when regularization strength increases?

- Model coefficients generally shrink.
- Model complexity decreases.
- Overfitting risk can decrease.
- Bias can increase.
- Excessive regularization can cause underfitting.

**Important parameter distinction**

| Model | Stronger regularization |
|---|---|
| Ridge | Increase `alpha` |
| Lasso | Increase `alpha` |
| Logistic Regression | Decrease `C` |
| SVM | Decrease `C` |

##### Q139. Write a program to compare Linear Regression, Ridge and Lasso coefficients.

```python
from sklearn.linear_model import (
    LinearRegression,
    Ridge,
    Lasso
)

X = [[-2], [-1], [0], [1], [2]]

y = [-4, -2, 0, 2, 4]

models = [
    LinearRegression(),
    Ridge(alpha=1),
    Lasso(alpha=1),
    Lasso(alpha=4)
]

for model in models:

    model.fit(X, y)

    print(
        type(model).__name__,
        round(float(model.coef_[0]), 3)
    )
```

**Verified output**

```text
LinearRegression 2.0
Ridge 1.818
Lasso 1.5
Lasso 0.0
```

The example demonstrates coefficient shrinkage and Lasso's ability to produce an exactly zero coefficient.

The same numerical alpha across different estimators does not necessarily represent an equivalent penalty strength.

##### Q140. What is Elastic Net Regression?

Elastic Net combines L1 and L2 regularization.

It provides:

- Coefficient shrinkage.
- Feature selection.
- Improved handling of some correlated feature groups.

Scikit-learn implementation:

```python
from sklearn.linear_model import ElasticNet

model = ElasticNet(
    alpha=1.0,
    l1_ratio=0.5
)
```

`l1_ratio` controls the relative contribution of L1 and L2 penalties.

---

### 11. Supervised Learning Algorithm Comparison and Implementation

##### Q141. Compare the important supervised learning algorithms.

| Algorithm | Main principle | Scaling | Overfitting control |
|---|---|---|---|
| Linear Regression | Best-fit linear relationship | Useful | Regularization |
| Logistic Regression | Class probability estimation | Useful | Regularization |
| Decision Tree | Feature-based splitting | Usually unnecessary | Pruning |
| KNN | Nearest neighbours | Important | Appropriate K |
| Naive Bayes | Conditional probability | Usually unnecessary | Suitable distribution and smoothing |
| SVM | Maximum-margin boundary | Important | C and gamma |
| Random Forest | Combine randomized trees | Usually unnecessary | Tree constraints and diversity |
| Gradient Boosting | Sequential error correction | Usually unnecessary for tree-based models | Learning rate, depth and estimators |

##### Q142. Write a complete program to compare classification algorithms on the same dataset.

The following program compares eight classifiers using the same stratified Iris train-test split.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC

from sklearn.ensemble import (
    RandomForestClassifier,
    AdaBoostClassifier,
    GradientBoostingClassifier
)

X, y = load_iris(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

models = {
    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000)
    ),

    "Decision Tree": DecisionTreeClassifier(
        max_depth=3,
        random_state=42
    ),

    "KNN": make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=5)
    ),

    "Naive Bayes": GaussianNB(),

    "SVM": make_pipeline(
        StandardScaler(),
        SVC(kernel="rbf", C=1)
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ),

    "AdaBoost": AdaBoostClassifier(
        n_estimators=50,
        random_state=42
    ),

    "Gradient Boosting": GradientBoostingClassifier(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=2,
        random_state=42
    )
}

for name, model in models.items():

    model.fit(X_train, y_train)

    accuracy = model.score(X_test, y_test)

    print(name, round(accuracy * 100, 2))
```

**Verified results using Scikit-learn 1.8.0**

| Algorithm | Correct predictions | Accuracy |
|---|---:|---:|
| Logistic Regression | 28/30 | 93.33% |
| Decision Tree | 29/30 | 96.67% |
| KNN | 28/30 | 93.33% |
| Gaussian Naive Bayes | 29/30 | 96.67% |
| SVM | 29/30 | 96.67% |
| Random Forest | 27/30 | 90.00% |
| AdaBoost | 28/30 | 93.33% |
| Gradient Boosting | 28/30 | 93.33% |

These are freshly executed illustrative results, separate from your recorded ML laboratory results.

##### Q143. Can we conclude that Decision Tree is generally better than Random Forest from these results?

**No.**

This example uses:

- One small dataset.
- One train-test split.
- Only 30 testing observations.
- Particular hyperparameter configurations.

One additional correct prediction changes accuracy by approximately:

\[
\frac1{30}\times100=3.33\%
\]

A more reliable comparison would use cross-validation on the training data, appropriate hyperparameter tuning and a final independent evaluation.

---

### 12. K-Means Clustering

##### Q144. What is K-Means clustering?

K-Means is an unsupervised, centroid-based clustering algorithm that divides observations into K groups.

It attempts to minimize the sum of squared distances between observations and their assigned cluster centroids.

Applications:

- Customer segmentation.
- Image color compression.
- Document grouping.
- Product segmentation.
- Grouping similar flowers.
- Exploratory pattern discovery.

##### Q145. What is a centroid?

A centroid is the arithmetic mean of all observations assigned to a cluster.

Given three points:

\[
A=(2,4)
\]

\[
B=(4,6)
\]

\[
C=(6,8)
\]

Centroid:

\[
C_x=\frac{2+4+6}{3}=4
\]

\[
C_y=\frac{4+6+8}{3}=6
\]

\[
\boxed{Centroid=(4,6)}
\]

A centroid does not need to be an actual observation.

##### Q146. Explain the working of K-Means step by step.

```mermaid
flowchart TD
    A["Choose K"] --> B["Initialize K centroids"]
    B --> C["Calculate distances"]
    C --> D["Assign each point to nearest centroid"]
    D --> E["Recalculate cluster means"]
    E --> F{"Converged?"}
    F -->|No| C
    F -->|Yes| G["Final clusters"]
```

1. Select the required number of clusters K.
2. Initialize K centroids.
3. Calculate the distance between every observation and the centroids.
4. Assign each observation to its nearest centroid.
5. Calculate the new mean of every cluster.
6. Update the centroid positions.
7. Repeat assignment and update steps until convergence or another stopping condition.

##### Q147. What is the objective function of K-Means?

\[
\boxed{
J=\sum_{j=1}^{K}\sum_{x_i\in C_j}
\|x_i-\mu_j\|^2
}
\]

Where:

- K is the number of clusters.
- \(C_j\) is cluster j.
- \(x_i\) is an observation.
- \(\mu_j\) is the centroid of cluster j.

The objective is also known as:

- WCSS — Within-Cluster Sum of Squares.
- SSE — Sum of Squared Errors.
- Inertia in Scikit-learn's KMeans implementation.

##### Q148. Solve K-Means clustering for the following one-dimensional dataset.

Given:

\[
X=[1,2,3,8,9,10]
\]

\[
K=2
\]

Initial centroids:

\[
C_1=1,\quad C_2=2
\]

**Iteration 1 — Assignment**

| Point | Distance from 1 | Distance from 2 | Cluster |
|---:|---:|---:|---|
| 1 | 0 | 1 | C1 |
| 2 | 1 | 0 | C2 |
| 3 | 2 | 1 | C2 |
| 8 | 7 | 6 | C2 |
| 9 | 8 | 7 | C2 |
| 10 | 9 | 8 | C2 |

Clusters:

\[
C_1=\{1\}
\]

\[
C_2=\{2,3,8,9,10\}
\]

**Update centroids**

\[
\mu_1=1
\]

\[
\mu_2=\frac{2+3+8+9+10}{5}
\]

\[
=\frac{32}{5}=6.4
\]

**Iteration 2 — Assignment**

| Point | Distance from 1 | Distance from 6.4 | Cluster |
|---:|---:|---:|---|
| 1 | 0 | 5.4 | C1 |
| 2 | 1 | 4.4 | C1 |
| 3 | 2 | 3.4 | C1 |
| 8 | 7 | 1.6 | C2 |
| 9 | 8 | 2.6 | C2 |
| 10 | 9 | 3.6 | C2 |

**Update centroids**

\[
\mu_1=\frac{1+2+3}{3}=2
\]

\[
\mu_2=\frac{8+9+10}{3}=9
\]

**Iteration 3**

Using centroids 2 and 9 produces the same cluster assignments.

The algorithm has converged.

**Final answer**

| Cluster | Observations | Centroid |
|---|---|---:|
| C1 | 1, 2, 3 | 2 |
| C2 | 8, 9, 10 | 9 |

##### Q149. Calculate WCSS for the previous K-Means result.

Cluster 1:

\[
C_1=[1,2,3],\quad\mu_1=2
\]

\[
WCSS_1=(1-2)^2+(2-2)^2+(3-2)^2
\]

\[
=1+0+1=2
\]

Cluster 2:

\[
C_2=[8,9,10],\quad\mu_2=9
\]

\[
WCSS_2=(8-9)^2+(9-9)^2+(10-9)^2
\]

\[
=1+0+1=2
\]

Total:

\[
WCSS=2+2=\boxed4
\]

##### Q150. Write a Python program to implement the previous K-Means example.

```python
import numpy as np
from sklearn.cluster import KMeans

X = np.array([
    [1.0], [2.0], [3.0],
    [8.0], [9.0], [10.0]
])

initial = np.array([[1.0], [2.0]])

model = KMeans(
    n_clusters=2,
    init=initial,
    n_init=1,
    random_state=42
)

labels = model.fit_predict(X)

print(labels)

print(model.cluster_centers_)

print(model.inertia_)

print(model.predict([[4], [9]]))
```

**Verified output**

```text
[0 0 0 1 1 1]

[[2.]
 [9.]]

4.0

[0 1]
```

Important attributes:

| Attribute | Meaning |
|---|---|
| `labels_` | Cluster assigned to each training observation |
| `cluster_centers_` | Final centroid coordinates |
| `inertia_` | Final WCSS |
| `n_iter_` | Number of iterations performed |
| `fit_predict()` | Fit and return training cluster labels |
| `predict()` | Assign new observations to nearest learned centroids |

##### Q151. What is the difference between K-Means and K-Means++?

| Standard random initialization | K-Means++ initialization |
|---|---|
| Selects random initial centers | Selects centers using distance-aware probabilities |
| Centers may start too close together | Encourages separated initial centers |
| Greater initialization sensitivity | Often produces better starting positions |
| May require more restarts | Often improves solution quality |

K-Means++ is an initialization technique for K-Means.

##### Q152. How does K-Means++ work?

1. Select the first centroid randomly.
2. Calculate each observation's distance to the nearest selected centroid.
3. Square these distances.
4. Select the next centroid with probability proportional to its squared distance.
5. Repeat until K centers have been selected.
6. Continue with ordinary K-Means assignment and update operations.

This reduces the chance of selecting several initial centroids from the same small region.

##### Q153. What is the purpose of `n_init` in K-Means?

`n_init` controls how many independent initializations are attempted.

Example:

```python
KMeans(n_clusters=3, n_init=10)
```

The algorithm performs ten initialization runs and retains the solution having the lowest inertia among those runs.

It helps reduce sensitivity to poor starting positions.

##### Q154. What are the important K-Means hyperparameters?

| Hyperparameter | Meaning |
|---|---|
| `n_clusters` | Required number of clusters |
| `init` | Centroid initialization method |
| `n_init` | Number of initialization runs |
| `max_iter` | Maximum iterations per run |
| `tol` | Convergence tolerance |
| `random_state` | Reproducibility |
| `algorithm` | K-Means optimization implementation |

##### Q155. What is convergence in K-Means?

K-Means converges when further assignment and update steps no longer produce meaningful centroid changes.

Possible stopping conditions:

- Cluster assignments remain unchanged.
- Centroid movement falls below a tolerance.
- Maximum number of iterations is reached.

Convergence does not guarantee the global minimum WCSS.

##### Q156. Why is K-Means sensitive to outliers?

K-Means calculates centroids using arithmetic means.

Suppose a cluster contains:

\[
[1,2,3]
\]

Centroid:

\[
\frac{1+2+3}{3}=2
\]

Add an extreme value of 100.

\[
New\ centroid=\frac{1+2+3+100}{4}
\]

\[
=26.5
\]

A single outlier moves the centroid far from the main group.

##### Q157. Why is feature scaling important in K-Means?

K-Means typically minimizes squared Euclidean distances.

Features with larger numerical ranges can dominate these distances.

Scaling helps prevent measurement units from determining the clustering.

This was an important concept in your Iris petal-length and petal-width clustering practical.

##### Q158. What are the advantages and disadvantages of K-Means?

| Advantages | Disadvantages |
|---|---|
| Simple implementation | K must be selected |
| Efficient on many numerical datasets | Sensitive to initialization |
| Scalable to relatively large datasets | Sensitive to outliers |
| Easy centroid interpretation | Performs poorly on many irregular cluster shapes |
| Can assign new observations | Can struggle with different cluster densities and sizes |

##### Q159. What is the time complexity of K-Means?

\[
\boxed{O(nKdt)}
\]

Where:

- n = Number of observations.
- K = Number of clusters.
- d = Number of features.
- t = Number of iterations.

This is a common complexity estimate for the standard assignment-update procedure for one initialization.

Multiple initialization runs increase the total cost.

---

### 13. Choosing K — Elbow Method and Silhouette Score

##### Q160. What is the Elbow Method?

The Elbow Method is a technique used to estimate a suitable number of clusters in K-Means.

It examines how WCSS changes as K increases.

Steps:

1. Run K-Means for different K values.
2. Calculate WCSS for each value.
3. Plot K against WCSS.
4. Identify the point where further WCSS improvements become relatively small.
5. Consider that point as a candidate K.

##### Q161. Determine K using the following Elbow Method results.

For the dataset `[1, 2, 3, 8, 9, 10]`, the following WCSS values were obtained in the checked implementation.

| K | WCSS | Reduction from previous K |
|---:|---:|---:|
| 1 | 77.5 | — |
| 2 | 4.0 | 73.5 |
| 3 | 2.5 | 1.5 |
| 4 | 1.0 | 1.5 |
| 5 | 0.5 | 0.5 |

The largest improvement occurs when moving from K = 1 to K = 2.

Further improvements are relatively small.

**Recommended K for this example = 2.**

##### Q162. Why does WCSS decrease when K increases?

With additional centroids, observations can be represented by closer centers.

The optimal WCSS cannot increase when more clusters are permitted.

If every distinct observation receives its own cluster, WCSS can become zero.

However, this does not mean that assigning every observation to its own cluster produces useful clustering.

Individual optimization runs can occasionally produce irregular results because of poor initialization.

##### Q163. Write a program to implement the Elbow Method.

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

X = np.array([
    [1], [2], [3],
    [8], [9], [10]
])

wcss = []

for k in range(1, 6):

    model = KMeans(
        n_clusters=k,
        n_init=20,
        random_state=42
    )

    model.fit(X)

    wcss.append(model.inertia_)

print(wcss)

plt.plot(range(1, 6), wcss, marker="o")

plt.xlabel("Number of Clusters")

plt.ylabel("WCSS")

plt.title("Elbow Method")

plt.show()
```

**Expected numerical output**

```text
[77.5, 4.0, 2.5, 1.0, 0.5]
```

The graph displays a sharp reduction at K = 2.

##### Q164. What is the silhouette score?

Silhouette score measures how well an observation fits its assigned cluster compared with the nearest alternative cluster.

It considers:

- **Cohesion:** Similarity within the same cluster.
- **Separation:** Difference from other clusters.

Formula:

\[
\boxed{
s(i)=\frac{b(i)-a(i)}
{\max(a(i),b(i))}
}
\]

Where:

- \(a(i)\) is the average distance from the observation to other observations in its own cluster.
- \(b(i)\) is the smallest average distance from the observation to another cluster.

##### Q165. What is the range of the silhouette score?

\[
-1\leq s(i)\leq1
\]

| Score | Interpretation |
|---:|---|
| Close to 1 | Well-separated observation |
| Close to 0 | Near a cluster boundary |
| Negative | May fit another cluster better |
| Close to −1 | Likely poor assignment |

The overall silhouette score is the average of sample silhouette values.

##### Q166. Calculate the silhouette score when a = 2 and b = 8.

\[
s=\frac{b-a}{\max(a,b)}
\]

\[
=\frac{8-2}{8}
\]

\[
=\frac68=\boxed{0.75}
\]

The observation fits its assigned cluster reasonably well.

##### Q167. Calculate the silhouette score when a = 8 and b = 2.

\[
s=\frac{2-8}{8}
\]

\[
=\frac{-6}{8}=\boxed{-0.75}
\]

The observation is closer on average to another cluster.

##### Q168. Calculate the silhouette score of point 2 in the following clusters.

\[
C_1=[1,2,3]
\]

\[
C_2=[8,9,10]
\]

**Step 1 — Calculate within-cluster average distance**

\[
a=\frac{|2-1|+|2-3|}{2}
\]

\[
=\frac{1+1}{2}=1
\]

**Step 2 — Calculate average distance to the other cluster**

\[
b=\frac{|2-8|+|2-9|+|2-10|}{3}
\]

\[
=\frac{6+7+8}{3}=7
\]

**Step 3 — Calculate silhouette score**

\[
s=\frac{7-1}{7}
\]

\[
=\frac67=\boxed{0.8571}
\]

##### Q169. Write a program to select K using silhouette score.

```python
import numpy as np

from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

X = np.array([
    [1], [2], [3],
    [8], [9], [10]
])

for k in range(2, 6):

    model = KMeans(
        n_clusters=k,
        n_init=20,
        random_state=42
    )

    labels = model.fit_predict(X)

    score = silhouette_score(X, labels)

    print(k, round(score, 4))
```

**Verified output**

```text
2 0.8065
3 0.4789
4 0.1667
5 0.0833
```

The highest average silhouette score occurs at K = 2.

##### Q170. Why can silhouette score not be calculated for K = 1?

Silhouette requires comparison between an observation's assigned cluster and another cluster.

With only one cluster, there is no alternative cluster available for comparison.

The standard Scikit-learn calculation requires:

\[
2\leq Number\ of\ labels\leq n-1
\]

##### Q171. What is the difference between the Elbow Method and silhouette score?

| Elbow Method | Silhouette Score |
|---|---|
| Uses WCSS | Uses within-cluster and between-cluster distances |
| Identifies diminishing improvement | Measures cohesion and separation |
| Looks for a bend in the graph | Generally prefers a higher value |
| Can be subjective | Provides a numerical comparison |
| K can start from 1 | Requires at least two clusters |

Both methods should be combined with domain knowledge and interpretation of the clusters.

##### Q172. Implement K-Means clustering on the Iris dataset.

```python
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.decomposition import PCA

import matplotlib.pyplot as plt

X = load_iris().data

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

model = KMeans(
    n_clusters=3,
    n_init=20,
    random_state=42
)

labels = model.fit_predict(X_scaled)

score = silhouette_score(X_scaled, labels)

print("WCSS:", round(model.inertia_, 4))

print("Silhouette:", round(score, 4))

pca = PCA(n_components=2)

X_pca = pca.fit_transform(X_scaled)

centers = pca.transform(model.cluster_centers_)

plt.scatter(
    X_pca[:, 0],
    X_pca[:, 1],
    c=labels,
    cmap="viridis"
)

plt.scatter(
    centers[:, 0],
    centers[:, 1],
    color="red",
    marker="X",
    s=200
)

plt.xlabel("PC1")
plt.ylabel("PC2")
plt.title("Iris K-Means Clustering")

plt.show()
```

**Verified numerical output**

```text
WCSS: 139.8205
Silhouette: 0.4599
```

In this example:

- All four Iris features are standardized.
- K-Means is performed in four dimensions.
- PCA is used afterward for visualization.
- The silhouette score is evaluated using the standardized four-dimensional data.

Your earlier practical using only two petal features represents a different experiment, so its recorded silhouette score should be interpreted separately.

---

### 14. KNN versus K-Means

##### Q173. What is the difference between KNN and K-Means?

**Extremely important Matrix assessment question.**

| Feature | KNN | K-Means |
|---|---|---|
| Full name | K-Nearest Neighbours | K-Means Clustering |
| Learning type | Supervised | Unsupervised |
| Requires target labels | Yes | No |
| Main objective | Predict a label or value | Discover clusters |
| Meaning of K | Number of neighbours | Number of clusters |
| Working principle | Nearest training observations | Nearest centroid |
| Training | Mainly stores examples | Iteratively updates centroids |
| Classification output | Majority class | Cluster identifier |
| Scaling | Important | Important |
| Evaluation | Accuracy, F1, MAE | WCSS, silhouette |
| Example | Digit classification | Customer segmentation |

##### Q174. Both KNN and K-Means use distance. Why are they different?

KNN uses distances from a new observation to labeled training observations.

K-Means uses distances from observations to learned centroids and updates those centroids repeatedly.

KNN predicts known output categories or numerical values.

K-Means discovers groups without requiring predefined labels.

##### Q175. Can the cluster labels produced by K-Means be directly compared with actual class labels?

Generally, no.

Cluster identifiers are arbitrary.

Example:

| Observation | Actual class | Cluster |
|---|---:|---:|
| A | 0 | 1 |
| B | 0 | 1 |
| C | 1 | 0 |
| D | 1 | 0 |

The grouping is perfect, but direct accuracy becomes 0% because the cluster identifiers are reversed.

Suitable evaluation methods include:

- Adjusted Rand Index.
- Normalized Mutual Information.
- Silhouette score.
- Appropriate cluster-label alignment when classification-style interpretation is justified.

---

### 15. Hierarchical Clustering, AGNES and DIANA

##### Q176. What is hierarchical clustering?

Hierarchical clustering is an unsupervised learning technique that creates a hierarchy of nested clusters.

The hierarchy is often represented using a dendrogram.

Two main approaches:

- Agglomerative clustering.
- Divisive clustering.

##### Q177. What is agglomerative clustering?

Agglomerative clustering follows a bottom-up approach.

1. Start with each observation as an individual cluster.
2. Calculate distances between clusters.
3. Merge the closest clusters according to a linkage criterion.
4. Recalculate cluster distances.
5. Repeat until the required number of clusters remains or a complete hierarchy is formed.

##### Q178. What is AGNES?

AGNES stands for **Agglomerative Nesting**.

It is an agglomerative hierarchical clustering method that starts with singleton clusters and repeatedly merges suitable clusters.

Common linkage methods include:

- Single linkage.
- Complete linkage.
- Average linkage.
- Ward linkage.

##### Q179. What is divisive hierarchical clustering?

Divisive clustering follows a top-down approach.

1. Start with all observations in one cluster.
2. Select a cluster to divide.
3. Split it into smaller clusters.
4. Repeat until a stopping condition is satisfied.

##### Q180. What is DIANA?

DIANA stands for **Divisive Analysis**.

It is a top-down hierarchical clustering algorithm.

Its classical procedure:

1. Start with all observations in one cluster.
2. Select the cluster with the largest diameter.
3. Identify an observation having high average dissimilarity from the others.
4. Use it to initialize a separate splinter group.
5. Move suitable observations into the newly formed group.
6. Continue splitting to construct the hierarchy.[1]

##### Q181. What is the difference between AGNES and DIANA?

| AGNES | DIANA |
|---|---|
| Agglomerative Nesting | Divisive Analysis |
| Bottom-up approach | Top-down approach |
| Starts with n clusters | Starts with one cluster |
| Repeatedly merges clusters | Repeatedly splits clusters |
| Can end with one cluster | Can end with n singleton clusters |
| Unsupervised | Unsupervised |

**Important correction for practical interviews:** Both AGNES and DIANA are clustering algorithms. Evaluating their clusters against known labels does not make them supervised classification algorithms.

##### Q182. What is a dendrogram?

A dendrogram is a tree diagram representing the sequence of cluster merges or splits.

It displays:

- Individual observations.
- Relationships among clusters.
- Merge or split heights.
- Different possible cluster groupings.

A horizontal cut through an ordinary agglomerative dendrogram determines a grouping at the chosen height.

##### Q183. What are the different linkage methods?

| Linkage | Distance between clusters |
|---|---|
| Single linkage | Minimum pairwise distance |
| Complete linkage | Maximum pairwise distance |
| Average linkage | Average pairwise distance |
| Ward linkage | Increase in within-cluster squared-error objective caused by merging |

**Single linkage**

\[
D(A,B)=\min_{a\in A,b\in B}d(a,b)
\]

**Complete linkage**

\[
D(A,B)=\max_{a\in A,b\in B}d(a,b)
\]

**Average linkage**

\[
D(A,B)=\frac{\sum_{a\in A,b\in B}d(a,b)}
{|A||B|}
\]

Ward linkage is commonly used with Euclidean data.

##### Q184. Calculate single, complete and average linkage distances.

Given:

\[
A=\{1,2\}
\]

\[
B=\{8,10\}
\]

Pairwise distances:

| Pair | Distance |
|---|---:|
| 1 and 8 | 7 |
| 1 and 10 | 9 |
| 2 and 8 | 6 |
| 2 and 10 | 8 |

**Single linkage**

\[
\min(7,9,6,8)=\boxed6
\]

**Complete linkage**

\[
\max(7,9,6,8)=\boxed9
\]

**Average linkage**

\[
\frac{7+9+6+8}{4}
\]

\[
=\boxed{7.5}
\]

##### Q185. Solve hierarchical clustering for `[1, 2, 8, 10]` using single linkage.

Initially:

\[
\{1\},\{2\},\{8\},\{10\}
\]

**Step 1**

Closest observations are 1 and 2.

Distance = 1.

\[
\{1,2\},\{8\},\{10\}
\]

**Step 2**

The next closest observations are 8 and 10.

Distance = 2.

\[
\{1,2\},\{8,10\}
\]

**Step 3**

Distance between the remaining clusters:

\[
\min(7,9,6,8)=6
\]

The clusters merge at distance 6.

If two clusters are required:

\[
C_1=\{1,2\}
\]

\[
C_2=\{8,10\}
\]

##### Q186. Write a Python program for agglomerative clustering and dendrogram visualization.

```python
import matplotlib.pyplot as plt

from scipy.cluster.hierarchy import linkage, dendrogram

from sklearn.cluster import AgglomerativeClustering

X = [[1], [2], [8], [10]]

model = AgglomerativeClustering(
    n_clusters=2,
    linkage="single"
)

labels = model.fit_predict(X)

print(labels)

Z = linkage(X, method="single")

print(Z)

dendrogram(
    Z,
    labels=["1", "2", "8", "10"]
)

plt.xlabel("Observations")
plt.ylabel("Distance")

plt.title("Hierarchical Clustering")

plt.show()
```

**Verified numerical output**

```text
[1 1 0 0]

[[0. 1. 1. 2.]
 [2. 3. 2. 2.]
 [4. 5. 6. 4.]]
```

The four columns of the linkage matrix represent:

- First cluster being merged.
- Second cluster being merged.
- Merge distance.
- Number of original observations in the new cluster.

The program implements agglomerative clustering. Classical DIANA requires a separate divisive implementation.

##### Q187. What are the advantages and disadvantages of hierarchical clustering?

| Advantages | Disadvantages |
|---|---|
| Produces an understandable hierarchy | Computationally expensive for large datasets |
| Dendrogram helps visualize relationships | Often requires O(n²) memory |
| Supports different linkage methods | Sensitive to distance and linkage choices |
| Full hierarchy can be created before choosing K | Earlier merges are usually irreversible |

Feature scaling is generally important when features have different units.

##### Q188. What is the difference between K-Means and hierarchical clustering?

| K-Means | Hierarchical clustering |
|---|---|
| Centroid-based | Hierarchy-based |
| Requires K before ordinary fitting | A hierarchy can be constructed before selecting a cut |
| Iteratively updates clusters | Merges or splits clusters |
| Efficient for many large datasets | Often expensive for large datasets |
| Sensitive to initial centroids | Sensitive to linkage method |
| Produces a flat grouping | Produces nested cluster relationships |

---

### 16. DBSCAN

##### Q189. What is DBSCAN?

DBSCAN stands for **Density-Based Spatial Clustering of Applications with Noise**.

It is an unsupervised clustering algorithm that identifies dense regions and separates them from low-density areas.

Important properties:

- Does not require K in advance.
- Can discover irregularly shaped clusters.
- Can identify noise observations.
- Uses neighbourhood density.

##### Q190. What are the main parameters of DBSCAN?

| Parameter | Meaning |
|---|---|
| `eps` | Maximum neighbourhood radius |
| `min_samples` | Minimum neighbourhood size for a core point |
| `metric` | Distance measurement |

In Scikit-learn, `min_samples` includes the observation itself.

##### Q191. What are core points, border points and noise points?

**Core point**

An observation having at least `min_samples` observations within its epsilon neighbourhood, including itself.

**Border point**

An observation that does not meet the core condition but lies within the epsilon neighbourhood of a core point.

**Noise point**

An observation that is neither a core nor a border point in the resulting clustering.

| Point type | Sufficient neighbours? | Within neighbourhood of a core point? |
|---|---|---|
| Core | Yes | At least itself |
| Border | No | Yes |
| Noise | No | No |

##### Q192. How does DBSCAN work?

1. Select an unvisited observation.
2. Find all observations within epsilon distance.
3. Check whether it satisfies the minimum neighbourhood requirement.
4. If it is a core point, start or expand a cluster.
5. Continue expanding through connected core points.
6. Include reachable border observations.
7. Repeat for remaining observations.
8. Label unassigned observations as noise.

A point provisionally considered noise may later become a border point when another cluster expands.

##### Q193. Solve a DBSCAN numerical example.

Given:

\[
X=[1,2,3,8,9,10,20]
\]

\[
eps=1.1,\quad min\_samples=3
\]

Assume the observation itself is counted.

| Point | Neighbourhood | Count | Type |
|---:|---|---:|---|
| 1 | 1, 2 | 2 | Border |
| 2 | 1, 2, 3 | 3 | Core |
| 3 | 2, 3 | 2 | Border |
| 8 | 8, 9 | 2 | Border |
| 9 | 8, 9, 10 | 3 | Core |
| 10 | 9, 10 | 2 | Border |
| 20 | 20 | 1 | Noise |

**Final answer**

- Cluster 1 = `{1, 2, 3}`
- Cluster 2 = `{8, 9, 10}`
- Core points = `{2, 9}`
- Border points = `{1, 3, 8, 10}`
- Noise = `{20}`

##### Q194. Write a Python program to implement DBSCAN.

```python
import numpy as np

from sklearn.cluster import DBSCAN

X = np.array([
    0, 0.1, 0.2, 0.4,
    2, 2.1, 2.2, 2.3,
    5
]).reshape(-1, 1)

model = DBSCAN(
    eps=0.21,
    min_samples=4
)

labels = model.fit_predict(X)

clusters = len(set(labels)) - int(-1 in labels)

noise = np.sum(labels == -1)

print(labels)

print(model.core_sample_indices_)

print("Clusters:", clusters)

print("Noise:", noise)
```

**Verified output**

```text
[ 0  0  0  0  1  1  1  1 -1]

[2 5 6]

Clusters: 2

Noise: 1
```

`-1` represents noise.

`core_sample_indices_` contains the positions of the core observations.

##### Q195. What happens when epsilon is too small or too large?

| Epsilon too small | Epsilon too large |
|---|---|
| Many points become noise | Different clusters may merge |
| Clusters may fragment | Too few clusters |
| Neighbourhoods contain few observations | Neighbourhoods contain many observations |

##### Q196. What happens when `min_samples` increases?

With a fixed epsilon:

- More observations are required to form a dense region.
- Fewer observations may qualify as core points.
- More observations may become noise.
- Small clusters can disappear.

##### Q197. How do you choose epsilon in DBSCAN?

A common technique uses a K-distance graph.

1. Select a suitable `min_samples`.
2. Find nearest-neighbour distances using a consistent neighbour-count convention.
3. Calculate the relevant neighbour distance for each point.
4. Sort these distances.
5. Plot them.
6. Identify a noticeable bend as a candidate epsilon.
7. Validate the resulting clusters.

##### Q198. What are the advantages and disadvantages of DBSCAN?

| Advantages | Disadvantages |
|---|---|
| Does not require cluster count | Sensitive to epsilon |
| Detects noise | Difficult with varying densities |
| Finds irregular shapes | Distance becomes less informative in high dimensions |
| No centroid initialization | Requires suitable scaling and metric |

With a suitable spatial index, typical neighbour-search performance can be around O(n log n). Worst-case time can reach O(n²), and some implementations can also require quadratic memory.

##### Q199. What is the difference between K-Means and DBSCAN?

| K-Means | DBSCAN |
|---|---|
| Centroid-based | Density-based |
| Requires K | Does not require K |
| Assigns every point to a cluster | Can identify noise |
| Sensitive to outliers | Can separate isolated observations |
| Often suitable for compact, roughly spherical groups | Supports many irregular shapes |
| Uses centroids | Uses neighbourhoods |
| Main parameters K and initialization | Main parameters epsilon and minimum samples |

##### Q200. Which algorithm would you use for two moon-shaped clusters containing noise?

DBSCAN is a suitable candidate.

Reasons:

- It can discover irregularly shaped dense regions.
- It can label isolated observations as noise.
- It does not assume that clusters are centered around arithmetic means.

Standard K-Means may incorrectly divide the two moon-shaped groups because of its nearest-centroid assignment rule.

---

### 17. OPTICS

##### Q201. What is OPTICS?

OPTICS stands for **Ordering Points To Identify the Clustering Structure**.

It is a density-based clustering algorithm related to DBSCAN.

It creates an ordering of observations and records reachability information to represent clustering structure across different density levels.

##### Q202. Why was OPTICS introduced when DBSCAN already exists?

DBSCAN normally uses a single global epsilon value.

Suppose a dataset contains:

- One very dense cluster.
- One moderately dense cluster.
- One sparse cluster.

A single epsilon value may be unsuitable for all three.

OPTICS represents density information across a range of neighbourhood scales, allowing more flexible cluster extraction.[2]

##### Q203. What is core distance in OPTICS?

Core distance is the smallest radius required for an observation to satisfy the minimum neighbourhood condition.

It corresponds to the distance of the relevant nearest neighbour under the selected counting convention.

A smaller core distance generally indicates a denser local neighbourhood.

##### Q204. What is reachability distance in OPTICS?

For an observation q reached from a core observation p:

\[
Reachability(q|p)=
\max(CoreDistance(p),Distance(p,q))
\]

Example:

\[
CoreDistance(p)=3
\]

\[
Distance(p,q)=5
\]

\[
Reachability(q|p)=\max(3,5)=\boxed5
\]

If the actual distance were 2:

\[
Reachability(q|p)=\max(3,2)=\boxed3
\]

OPTICS maintains suitable reachability values while processing observations.

##### Q205. What is a reachability plot?

A reachability plot displays:

- X-axis — OPTICS observation ordering.
- Y-axis — Reachability distance.

Interpretation:

- Low valleys generally represent dense clusters.
- High peaks can indicate transitions between clusters.
- Different valley depths can represent different densities.

##### Q206. Write a Python program to implement OPTICS.

```python
import numpy as np

from sklearn.cluster import OPTICS

X = np.array([
    0, 0.1, 0.2, 0.4,
    2, 2.1, 2.2, 2.3,
    5
]).reshape(-1, 1)

model = OPTICS(
    min_samples=4,
    cluster_method="dbscan",
    eps=0.21
)

labels = model.fit_predict(X)

print(labels)

print(
    model.reachability_[model.ordering_].round(2)
)
```

**Verified output**

```text
[-1 -1  0  0 -1  1  1  1 -1]

[inf 0.4 0.3 0.2 1.6 0.3 0.2 0.2 2.7]
```

Important parameters:

| Parameter | Purpose |
|---|---|
| `min_samples` | Minimum neighbourhood size |
| `max_eps` | Maximum neighbourhood radius considered |
| `cluster_method` | Cluster extraction strategy |
| `xi` | Steepness criterion for Xi extraction |
| `eps` | Extraction radius when using DBSCAN-style extraction |

The initial infinite reachability value indicates that the first processed observation had no previous observation from which it was reached.

##### Q207. Why does the previous OPTICS output differ from DBSCAN despite using the same epsilon and minimum samples?

OPTICS constructs an observation ordering and reachability distances before extracting clusters.

DBSCAN expands clusters directly from dense points.

In OPTICS, some early observations around the boundary of a dense region can have high reachability values. DBSCAN-style extraction from OPTICS may consequently mark them as noise even when ordinary DBSCAN would include them as border points.[2]

This is why both implementations can produce different noise counts.

##### Q208. What is the difference between DBSCAN and OPTICS?

| DBSCAN | OPTICS |
|---|---|
| Uses a selected density radius | Represents a range of density scales |
| Produces clusters directly | Produces ordering and reachability information |
| Can struggle with varying densities | Can handle varying-density structure more flexibly |
| Usually simpler to configure | More complex interpretation |
| Epsilon and minimum samples | Core distance, reachability, minimum samples and extraction settings |
| Usually faster for one chosen epsilon | Useful for exploring several density levels |

---

### 18. K-Medoids, CLARA and CLARANS

##### Q209. What is K-Medoids clustering?

K-Medoids is a partition-based unsupervised clustering algorithm similar to K-Means.

It uses actual observations as cluster representatives, called medoids.

The objective is to minimize the sum of dissimilarities between observations and their assigned medoids.

\[
J=\sum_{i=1}^{n}\min_{m\in M}d(x_i,m)
\]

Where M represents the selected medoids.

##### Q210. What is the difference between a centroid and a medoid?

| Centroid | Medoid |
|---|---|
| Arithmetic mean | Actual representative observation |
| May be outside the original dataset | Belongs to the original dataset |
| Sensitive to extreme observations | Generally more resistant to extreme observations |
| Used by K-Means | Used by K-Medoids |

##### Q211. Calculate the centroid and medoid for `[1, 2, 3, 100]`.

**Centroid**

\[
Centroid=\frac{1+2+3+100}{4}
\]

\[
=\boxed{26.5}
\]

**Medoid using absolute distance**

| Candidate | Total absolute distance |
|---:|---:|
| 1 | 0 + 1 + 2 + 99 = 102 |
| 2 | 1 + 0 + 1 + 98 = 100 |
| 3 | 2 + 1 + 0 + 97 = 100 |
| 100 | 99 + 98 + 97 + 0 = 294 |

Both 2 and 3 achieve the minimum total distance.

**Answer**

- Centroid = 26.5.
- Valid medoids = 2 or 3.

The medoid remains close to the main group despite the extreme observation.

##### Q212. What is PAM?

PAM stands for **Partitioning Around Medoids**.

It is a classical K-Medoids algorithm.

Working:

1. Select K initial medoids.
2. Assign each observation to the nearest medoid.
3. Examine swaps between medoids and non-medoid observations.
4. Accept a swap when it improves the clustering cost.
5. Continue until no considered swap improves the objective.

Its main limitation is the computational cost of examining candidate swaps on large datasets.

##### Q213. Write a simple Python program to find the best two medoids for a small dataset.

The following program checks every possible pair. It demonstrates the K-Medoids objective using exhaustive search.

```python
import numpy as np

from itertools import combinations

X = np.array([1, 2, 3, 8, 9, 10])

def cost(medoids):

    distances = np.abs(X[:, None] - medoids)

    return distances.min(axis=1).sum()

best = min(
    combinations(X, 2),
    key=cost
)

print(list(map(int, best)))

print(cost(best))
```

**Verified output**

```text
[2, 9]
4
```

The best representatives are 2 and 9.

This exhaustive implementation is suitable for understanding small examples. Its cost grows rapidly with the number of candidate medoid combinations.

##### Q214. What is CLARA?

CLARA stands for **Clustering Large Applications**.

It is a sampling-based extension of K-Medoids designed to handle larger datasets.

Working:

1. Select a sample from the complete dataset.
2. Apply PAM to the sample.
3. Obtain candidate medoids.
4. Assign the complete dataset to those medoids.
5. Evaluate the clustering cost across all observations.
6. Repeat with additional samples.
7. Retain the best evaluated medoids.[3]

Advantages:

- Reduces the cost of performing PAM on large datasets.
- Uses actual observations as representatives.

Disadvantages:

- Results depend on sample quality.
- Rare clusters may be missed.
- A poor sample can produce poor representative points.

##### Q215. What is CLARANS?

CLARANS stands for **Clustering Large Applications based upon Randomized Search**.

It is a randomized search approach to K-Medoids.

Working:

1. Select an initial set of K medoids.
2. Randomly select a neighbouring solution by swapping a medoid and a non-medoid.
3. Evaluate the change in clustering cost.
4. Move to the new solution if the cost improves.
5. Continue searching until the neighbour-search condition is reached.
6. Restart from additional solutions and retain the best one.

Important parameters include `numlocal`, controlling local searches, and `maxneighbor`, controlling how many unsuccessful candidate neighbours are examined before ending a local search.[4]

##### Q216. What is the difference between K-Means, PAM, CLARA and CLARANS?

| Feature | K-Means | PAM | CLARA | CLARANS |
|---|---|---|---|---|
| Representative | Mean | Medoid | Medoid | Medoid |
| Main approach | Centroid updates | Medoid swaps | Dataset sampling | Randomized swap search |
| Outlier sensitivity | Higher | Lower | Lower | Lower |
| Large dataset suitability | Generally good | Limited | Better than ordinary PAM | Depends on search budget |
| Requires K | Yes | Yes | Yes | Yes |

##### Q217. What is the main difference between CLARA and CLARANS?

- CLARA samples observations and performs medoid search on those samples.
- CLARANS randomly explores neighbouring medoid solutions.

**Easy memory trick**

- CLARA — Random data samples.
- CLARANS — Random solution search.

---

### 19. PCA and Clustering

##### Q218. Is PCA a clustering algorithm?

**No.**

PCA is an unsupervised dimensionality reduction technique.

It creates new features called principal components.

Clustering algorithms assign observations to groups.

| PCA | K-Means |
|---|---|
| Reduces dimensions | Creates clusters |
| Maximizes retained variance | Minimizes WCSS |
| Produces principal components | Produces cluster assignments and centroids |
| Useful for visualization | Useful for segmentation |

##### Q219. Why is PCA used when visualizing clustering results?

Suppose a dataset contains 13 features, as in the Wine dataset.

It is difficult to visualize all 13 dimensions directly.

PCA can convert those features into two principal components:

\[
(n,13)\rightarrow(n,2)
\]

A scatter plot can then display:

- PC1 on the X-axis.
- PC2 on the Y-axis.
- Cluster labels using different colors.

##### Q220. Should PCA be performed before or after clustering?

Both approaches are possible.

| PCA before clustering | PCA after clustering |
|---|---|
| Clustering uses reduced features | Clustering uses original or scaled features |
| Can reduce computation | Preserves the chosen original clustering space |
| May remove useful information | PCA mainly supports visualization |
| Can change distances and clusters | Does not change previously assigned clusters |

The intended purpose of PCA determines the correct order.

##### Q221. Write a program to reduce the Iris dataset into two principal components.

```python
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

X = load_iris().data

X_scaled = StandardScaler().fit_transform(X)

pca = PCA(n_components=2)

X_reduced = pca.fit_transform(X_scaled)

print(X.shape)

print(X_reduced.shape)

print(pca.explained_variance_ratio_.round(4))

print(round(
    pca.explained_variance_ratio_.sum() * 100, 2
))
```

**Verified output**

```text
(150, 4)
(150, 2)
[0.7296 0.2285]
95.81
```

The two principal components preserve approximately 95.81% of the variance of the complete standardized Iris dataset.

The Phase 3 example used training data only and obtained a slightly different result because the fitted observations were different.

##### Q222. If PCA preserves 95% variance, does it guarantee 95% classification accuracy?

**No.**

Explained variance measures the amount of feature variation retained.

Classification accuracy measures the proportion of correct predictions.

A feature with low variance may still contain important information for distinguishing classes.

---

### 20. Association Rule Mining and Apriori

##### Q223. What is the Apriori algorithm?

Apriori is an unsupervised algorithm used to identify frequent itemsets and generate association rules from transactional data.

Applications:

- Market basket analysis.
- Product recommendations.
- Cross-selling.
- Customer purchasing behaviour.
- Frequently occurring event combinations.

Example:

\[
Milk\rightarrow Bread
\]

This rule indicates that customers buying milk frequently also purchase bread.

##### Q224. What is an item, itemset and transaction?

| Term | Meaning |
|---|---|
| Item | Individual product |
| Itemset | Collection of products |
| Transaction | Items purchased together |
| Frequent itemset | Itemset satisfying minimum support |
| Association rule | Relationship between itemsets |
| Antecedent | Left side of a rule |
| Consequent | Right side of a rule |

Example:

\[
\{Milk,Bread\}\rightarrow\{Butter\}
\]

- Antecedent = Milk and Bread.
- Consequent = Butter.

##### Q225. What is the Apriori principle?

The Apriori principle states:

**Every nonempty subset of a frequent itemset must also be frequent.**

Equivalently:

**If an itemset is infrequent, all its supersets must also be infrequent.**

Example:

If `{Milk, Bread}` is infrequent, then:

- `{Milk, Bread, Butter}`
- `{Milk, Bread, Tea}`
- `{Milk, Bread, Coffee}`

must also be infrequent.

This property reduces unnecessary candidate evaluations.

##### Q226. What is support?

Support measures how frequently an itemset appears in the complete transaction dataset.

\[
\boxed{
Support(A)=\frac{Count(A)}{Total\ transactions}
}
\]

For two itemsets:

\[
Support(A\rightarrow B)=
\frac{Count(A\cup B)}{N}
\]

Here, \(A\cup B\) represents transactions containing all items in A and B.

##### Q227. What is confidence?

Confidence measures the proportion of transactions containing A that also contain B.

\[
\boxed{
Confidence(A\rightarrow B)=
\frac{Support(A\cup B)}{Support(A)}
}
\]

It is equivalent to conditional probability:

\[
P(B|A)
\]

##### Q228. What is lift?

Lift compares the observed confidence of a rule with the overall frequency of its consequent.

\[
\boxed{
Lift(A\rightarrow B)=
\frac{Confidence(A\rightarrow B)}{Support(B)}
}
\]

Equivalent formula:

\[
Lift(A\rightarrow B)=
\frac{Support(A\cup B)}
{Support(A)Support(B)}
\]

| Lift value | Interpretation |
|---:|---|
| Greater than 1 | Positive association |
| Equal to 1 | Independence for the measured events |
| Less than 1 | Negative association |

##### Q229. Explain the working of the Apriori algorithm step by step.

1. Set minimum support and confidence.
2. Generate candidate one-itemsets.
3. Calculate their support.
4. Remove infrequent itemsets.
5. Join frequent itemsets to generate larger candidates.
6. Prune candidates containing infrequent subsets.
7. Calculate candidate support.
8. Repeat until no larger frequent itemsets remain.
9. Generate association rules from frequent itemsets.
10. Retain rules satisfying the confidence requirement.
11. Examine lift and practical usefulness.

##### Q230. Solve a complete Apriori numerical problem.

Consider the following transactions.

| Transaction | Items |
|---|---|
| T1 | Milk, Bread, Tea |
| T2 | Milk, Bread |
| T3 | Milk, Bread |
| T4 | Bread, Tea |
| T5 | Tea |

Minimum support = 60%.

Minimum confidence = 75%.

**Step 1 — Calculate minimum support count**

\[
Minimum\ count=5\times0.60=3
\]

An itemset must appear in at least three transactions.

**Step 2 — Generate candidate one-itemsets**

| Item | Count | Support | Frequent? |
|---|---:|---:|---|
| Milk | 3 | 60% | Yes |
| Bread | 4 | 80% | Yes |
| Tea | 3 | 60% | Yes |

Frequent one-itemsets:

\[
L_1=\{Milk,Bread,Tea\}
\]

**Step 3 — Generate candidate two-itemsets**

| Itemset | Transactions | Count | Support |
|---|---|---:|---:|
| Milk, Bread | T1, T2, T3 | 3 | 60% |
| Milk, Tea | T1 | 1 | 20% |
| Bread, Tea | T1, T4 | 2 | 40% |

Frequent two-itemset:

\[
L_2=\{\{Milk,Bread\}\}
\]

**Step 4 — Generate three-itemsets**

The candidate `{Milk, Bread, Tea}` contains infrequent subsets.

Therefore, it is pruned.

**Step 5 — Generate association rules**

**Rule 1**

\[
Milk\rightarrow Bread
\]

Support:

\[
\frac35=60\%
\]

Confidence:

\[
\frac33=100\%
\]

Lift:

\[
\frac{1}{0.8}=\boxed{1.25}
\]

**Rule 2**

\[
Bread\rightarrow Milk
\]

Support:

\[
\frac35=60\%
\]

Confidence:

\[
\frac34=75\%
\]

Lift:

\[
\frac{0.75}{0.6}=\boxed{1.25}
\]

**Final rules**

| Rule | Support | Confidence | Lift |
|---|---:|---:|---:|
| Milk → Bread | 60% | 100% | 1.25 |
| Bread → Milk | 60% | 75% | 1.25 |

Both rules satisfy the specified thresholds.

##### Q231. Is confidence symmetric?

**No.**

\[
Confidence(A\rightarrow B)
\neq Confidence(B\rightarrow A)
\]

In the previous example:

- Milk → Bread = 100%.
- Bread → Milk = 75%.

The denominators are different.

However, support and lift are symmetric for the same two itemsets.

##### Q232. Does a high confidence value guarantee a useful association rule?

No.

Suppose:

\[
Confidence(A\rightarrow B)=90\%
\]

But:

\[
Support(B)=90\%
\]

Then:

\[
Lift=\frac{0.9}{0.9}=1
\]

Customers purchasing A are no more likely to purchase B than the overall customer population.

Lift is therefore important when interpreting association rules.

##### Q233. Write a Python program to find frequent itemsets using the Apriori principle.

```python
from itertools import combinations

transactions = [
    {"Milk", "Bread", "Tea"},
    {"Milk", "Bread"},
    {"Milk", "Bread"},
    {"Bread", "Tea"},
    {"Tea"}
]

minimum_support = 0.6

items = sorted(set().union(*transactions))

frequent = {}

for k in range(1, len(items) + 1):

    for candidate in combinations(items, k):

        if k > 1:

            subsets = combinations(candidate, k - 1)

            if any(s not in frequent for s in subsets):
                continue

        count = sum(
            set(candidate) <= transaction
            for transaction in transactions
        )

        support = count / len(transactions)

        if support >= minimum_support:
            frequent[candidate] = support

print(frequent)
```

**Verified output**

```text
{
    ('Bread',): 0.8,
    ('Milk',): 0.6,
    ('Tea',): 0.6,
    ('Bread', 'Milk'): 0.6
}
```

This educational implementation demonstrates support calculation and subset pruning. It uses combinations to generate candidates, which is less efficient than optimized Apriori implementations for large datasets.

##### Q234. How is Apriori implemented using the mlxtend library?

Important components:

| Function | Purpose |
|---|---|
| `TransactionEncoder()` | Convert transactions into Boolean indicator columns |
| `fit()` | Learn unique items |
| `transform()` | Encode transactions |
| `apriori()` | Identify frequent itemsets |
| `association_rules()` | Generate rules |
| `min_support` | Minimum itemset frequency |
| `min_threshold` | Minimum selected rule metric |
| `use_colnames=True` | Display original item names |

A typical encoded transaction table looks like:

| Bread | Milk | Tea |
|---|---|---|
| True | True | True |
| True | True | False |
| True | True | False |
| True | False | True |
| False | False | True |

The `mlxtend` package was unavailable in the execution environment, so the preceding numerical example was verified using the self-contained Python implementation.

##### Q235. What are the advantages and disadvantages of Apriori?

| Advantages | Disadvantages |
|---|---|
| Easy to understand | Generates many candidate itemsets |
| Produces interpretable rules | Requires repeated counting or dataset scans |
| Prunes infrequent candidates | Computationally expensive for dense datasets |
| Useful for transactional analysis | Sensitive to minimum support and confidence |

For m distinct items, there can be up to:

\[
2^m-1
\]

nonempty itemsets.

This explains the potential exponential growth in computational requirements.

---

### 21. Anomaly Detection and Isolation Forest

##### Q236. What is anomaly detection?

Anomaly detection identifies observations that deviate significantly from expected patterns.

Applications:

- Fraud detection.
- Manufacturing defect detection.
- Abnormal sensor reading detection.
- Unusual activity detection.
- Equipment failure identification.

##### Q237. What are the different types of anomalies?

| Type | Meaning | Example |
|---|---|---|
| Point anomaly | One unusual observation | Extremely high temperature reading |
| Contextual anomaly | Unusual under particular conditions | High power usage during shutdown |
| Collective anomaly | A sequence or group is unusual | Unexpected repeated activity pattern |

##### Q238. What is Isolation Forest?

Isolation Forest is an anomaly detection algorithm that identifies unusual observations by measuring how easily they can be isolated using random partitions.

Its main principle is that rare and different observations often require fewer partitions to isolate.

##### Q239. How does Isolation Forest work?

1. Randomly select training observations.
2. Randomly select a feature.
3. Select a random split value within that feature's range.
4. Divide the observations.
5. Continue recursively to isolate observations.
6. Repeat using multiple random trees.
7. Calculate average path lengths.
8. Assign anomaly scores.

| Average path length | Interpretation |
|---|---|
| Short | Easier isolation, more anomalous |
| Long | Harder isolation, more typical |

##### Q240. What is the contamination parameter in Isolation Forest?

Contamination represents the expected proportion of outliers used to determine the anomaly decision threshold when supplied as a numerical fraction.

Example:

```python
IsolationForest(contamination=0.1)
```

This requests a threshold corresponding to approximately 10% anomalous training observations, subject to score ties.

For 1,000 observations:

\[
1000\times0.1=100
\]

Approximately 100 training observations are expected to be flagged.

`contamination="auto"` uses the estimator's automatic threshold rule.

##### Q241. Write a Python program to detect anomalies using Isolation Forest.

```python
from sklearn.ensemble import IsolationForest

X = [
    [10], [11], [12], [13],
    [14], [15], [16], [100]
]

model = IsolationForest(
    contamination=0.125,
    random_state=42
)

labels = model.fit_predict(X)

print(labels)
```

**Verified output**

```text
[ 1  1  1  1  1  1  1 -1]
```

In Isolation Forest:

- `1` represents an inlier.
- `-1` represents an outlier.

The observation 100 is flagged as anomalous.

##### Q242. What is the difference between Isolation Forest and DBSCAN?

| Isolation Forest | DBSCAN |
|---|---|
| Primarily anomaly detection | Primarily density-based clustering |
| Uses random partitions | Uses neighbourhood density |
| Short paths indicate anomalies | Insufficient density indicates noise |
| Can score new observations | Standard Scikit-learn DBSCAN lacks a general `predict()` method |
| Uses contamination or automatic threshold | Uses epsilon and minimum samples |

##### Q243. What are the advantages and disadvantages of Isolation Forest?

**Advantages**

- Does not require labeled anomalies for ordinary unsupervised fitting.
- Uses random subsamples.
- Suitable for many numerical datasets.
- Usually requires less feature scaling than distance-based methods.

**Disadvantages**

- Threshold selection affects anomaly counts.
- Unusual observations are not necessarily errors.
- Some contextual anomalies require additional engineered features.
- Irrelevant features can reduce detection quality.

Important hyperparameters include `n_estimators`, `max_samples`, `max_features` and `contamination`.

---

### 22. Reinforcement Learning and Q-Learning

##### Q244. What is Reinforcement Learning?

Reinforcement Learning is a type of machine learning in which an agent learns through interactions with an environment.

The agent selects actions, receives rewards and improves its behaviour to maximize expected cumulative reward.

##### Q245. What are the main components of Reinforcement Learning?

| Component | Meaning | Robot example |
|---|---|---|
| Agent | Decision-maker | Robot |
| Environment | External surroundings | Room |
| State | Current situation | Current position |
| Action | Available decision | Move left or right |
| Reward | Feedback | +10 for reaching destination |
| Policy | Action selection strategy | Navigation strategy |
| Episode | One complete interaction sequence | Start to destination |
| Value | Expected future return | Usefulness of a position |

##### Q246. How does Reinforcement Learning work?

1. The agent observes the current state.
2. It selects an action.
3. The environment responds.
4. The agent receives a reward.
5. The agent observes the next state.
6. The learning algorithm updates its knowledge.
7. The process repeats.

##### Q247. What is a policy in Reinforcement Learning?

A policy determines which action an agent selects in a particular state.

\[
\pi(a|s)
\]

It represents the probability of selecting action a in state s for a stochastic policy.

Example:

If an obstacle is detected ahead, a robot may select a turning action.

##### Q248. What is an episode?

An episode is a sequence of interactions starting from an initial state and ending at a terminal condition.

Examples:

- One complete chess game.
- One robot navigation attempt.
- One complete simulated driving task.

##### Q249. What is the difference between exploration and exploitation?

| Exploration | Exploitation |
|---|---|
| Try unfamiliar actions | Select the best currently known action |
| Discover potentially better strategies | Use existing knowledge |
| May produce lower immediate rewards | Often produces better immediate rewards |
| Helps avoid premature commitment | Helps maximize known reward |

An effective RL agent needs an appropriate balance between both.

##### Q250. What is epsilon-greedy action selection?

Epsilon-greedy is a method of balancing exploration and exploitation.

- With probability \(\epsilon\), select a random action.
- With probability \(1-\epsilon\), select a best-known action.

Example:

\[
\epsilon=0.1
\]

- 10% probability of using the random-action selection branch.
- 90% probability of selecting the greedy action directly.

The random-action branch can also select the current best action.

##### Q251. What is cumulative reward?

Cumulative reward represents the total reward received over time.

For three rewards:

\[
R_1=5,\quad R_2=10,\quad R_3=15
\]

Undiscounted cumulative reward:

\[
5+10+15=\boxed{30}
\]

##### Q252. What is the discount factor in Reinforcement Learning?

The discount factor \(\gamma\) controls how strongly future rewards influence present decisions.

\[
G_t=R_{t+1}
+\gamma R_{t+2}
+\gamma^2R_{t+3}+\cdots
\]

| Gamma | Behaviour |
|---|---|
| 0 | Focus only on immediate reward |
| Close to 0 | Prefer short-term reward |
| Close to 1 | Give more importance to future reward |

##### Q253. Calculate discounted cumulative reward.

Given:

\[
R_1=10,\quad R_2=20,\quad R_3=30
\]

\[
\gamma=0.5
\]

\[
G=10+0.5(20)+0.5^2(30)
\]

\[
=10+10+7.5
\]

\[
=\boxed{27.5}
\]

##### Q254. What is Q-Learning?

Q-Learning is a model-free, off-policy Reinforcement Learning algorithm.

It learns the expected long-term value of selecting an action in a particular state and subsequently following an optimal policy.

It does not require prior knowledge of the environment's transition model.

##### Q255. What is a Q-table?

A Q-table stores estimated values for state-action combinations.

Example:

| State | Left | Right | Up | Down |
|---|---:|---:|---:|---:|
| S1 | 2 | 5 | 1 | 0 |
| S2 | 4 | 8 | 2 | 1 |
| S3 | 7 | 3 | 9 | 2 |

For state S2, the highest Q-value is 8.

The greedy action is Right.

##### Q256. What is the Q-Learning update formula?

\[
\boxed{
Q_{new}(s,a)=Q(s,a)+
\alpha
\left[
r+\gamma\max_{a'}Q(s',a')-Q(s,a)
\right]
}
\]

| Symbol | Meaning |
|---|---|
| \(Q(s,a)\) | Current state-action value |
| \(\alpha\) | Learning rate |
| \(r\) | Immediate reward |
| \(\gamma\) | Discount factor |
| \(s'\) | Next state |
| \(\max Q(s',a')\) | Best estimated next-state action value |

For a terminal transition, future reward is taken as zero.

##### Q257. Solve a Q-Learning numerical problem.

Given:

\[
Q(s,a)=2
\]

\[
\alpha=0.5
\]

\[
r=5
\]

\[
\gamma=0.9
\]

\[
\max Q(s',a')=4
\]

**Step 1 — Calculate target**

\[
Target=5+0.9(4)=8.6
\]

**Step 2 — Calculate temporal difference error**

\[
TD\ Error=8.6-2=6.6
\]

**Step 3 — Update Q-value**

\[
Q_{new}=2+0.5(6.6)
\]

\[
=2+3.3
\]

\[
=\boxed{5.3}
\]

##### Q258. Write a simple Python program to implement Q-Learning updates.

Consider three states and two possible actions.

- State 0 is the starting state.
- State 1 is an intermediate state.
- State 2 is the terminal state.
- Action 1 moves toward the destination.

```python
import numpy as np

Q = np.zeros((3, 2))

alpha = 0.5
gamma = 0.9

for episode in range(3):

    transitions = [
        (0, 1, 0, 1),
        (1, 1, 10, 2)
    ]

    for state, action, reward, next_state in transitions:

        if next_state == 2:
            target = reward

        else:
            target = reward + gamma * Q[next_state].max()

        Q[state, action] += alpha * (
            target - Q[state, action]
        )

print(Q)
```

**Verified output**

```text
[[0.   4.5 ]
 [0.   8.75]
 [0.   0.  ]]
```

The reward of 10 at the destination gradually influences the Q-values of earlier states.

This example demonstrates Q-value updates using predefined transitions. A complete RL agent would also select actions and interact with an environment.

##### Q259. What are the advantages and limitations of Q-Learning?

| Advantages | Limitations |
|---|---|
| Does not require an environment transition model | Large Q-tables consume memory |
| Simple update formula | Requires sufficient exploration |
| Learns through interaction | Can require many experiences |
| Suitable for small discrete environments | Difficult for large continuous state spaces |

For S states and A actions, Q-table storage is:

\[
O(SA)
\]

##### Q260. What is the difference between Q-Learning and supervised learning?

| Q-Learning | Supervised learning |
|---|---|
| Learns from rewards | Learns from labeled examples |
| Interacts with environment | Commonly uses a fixed dataset |
| Maximizes cumulative reward | Minimizes prediction loss |
| Feedback may be delayed | Target is generally available during training |
| Learns action values | Learns input-output relationships |

---

### 23. High-Priority Algorithm MCQs

##### Q261. Which algorithm is most suitable for predicting continuous house prices?

A. Logistic Regression 
B. Linear Regression 
C. K-Means 
D. Apriori

**Correct answer — B. Linear Regression**

House price is a continuous numerical target.

##### Q262. What does ordinary least squares minimize?

A. Sum of residuals 
B. Sum of squared residuals 
C. Classification accuracy 
D. Entropy

**Correct answer — B. Sum of squared residuals**

Squaring prevents opposite errors from cancelling.

##### Q263. If the regression equation is \(y=3x+5\), what is the predicted value when x = 4?

A. 12 
B. 15 
C. 17 
D. 20

**Correct answer — C. 17**

\[
3(4)+5=17
\]

##### Q264. What is the output of the sigmoid function when input is zero?

A. 0 
B. 1 
C. 0.5 
D. −1

**Correct answer — C. 0.5**

\[
\frac1{1+e^0}=\frac12
\]

##### Q265. Which loss function is commonly used in binary Logistic Regression?

A. MSE 
B. Binary Cross-Entropy 
C. Silhouette Score 
D. Gini Index

**Correct answer — B. Binary Cross-Entropy**

##### Q266. Which classification algorithm is based on probability and conditional independence?

A. SVM 
B. Decision Tree 
C. Naive Bayes 
D. K-Means

**Correct answer — C. Naive Bayes**

##### Q267. What is the maximum entropy of a binary classification node?

A. 0 
B. 0.5 
C. 1 
D. 2

**Correct answer — C. 1**

This occurs when both classes have equal proportions, using base-2 logarithms.

##### Q268. What is the maximum Gini impurity of a binary classification node?

A. 0 
B. 0.5 
C. 1 
D. 2

**Correct answer — B. 0.5**

\[
1-(0.5^2+0.5^2)=0.5
\]

##### Q269. What is the entropy of a pure node?

A. 0 
B. 0.5 
C. 1 
D. Infinity

**Correct answer — A. 0**

There is no uncertainty about the class.

##### Q270. Which split would an entropy-based Decision Tree select?

A. Minimum Information Gain 
B. Maximum Information Gain 
C. Maximum child entropy 
D. Maximum number of features

**Correct answer — B. Maximum Information Gain**

##### Q271. Which technique prevents excessive growth of a Decision Tree?

A. Broadcasting 
B. Pruning 
C. One-hot encoding 
D. Oversampling

**Correct answer — B. Pruning**

##### Q272. Which algorithm is an example of lazy learning?

A. Linear Regression 
B. Logistic Regression 
C. KNN 
D. Decision Tree

**Correct answer — C. KNN**

It performs much of its computation during prediction.

##### Q273. What happens when K is extremely small in KNN?

A. Increased overfitting risk 
B. Guaranteed underfitting 
C. All points receive identical predictions 
D. Features become normalized

**Correct answer — A. Increased overfitting risk**

A small neighbourhood is more sensitive to local noise.

##### Q274. Which algorithm primarily attempts to maximize the classification margin?

A. KNN 
B. SVM 
C. Decision Tree 
D. Apriori

**Correct answer — B. SVM**

##### Q275. Which SVM kernel commonly handles nonlinear relationships using distance-based similarity?

A. Linear 
B. RBF 
C. Identity 
D. Average

**Correct answer — B. RBF**

##### Q276. What happens when the value of C in SVM is increased?

A. Stronger regularization 
B. Lower penalty for classification violations 
C. Greater penalty for classification violations 
D. Guaranteed higher test accuracy

**Correct answer — C.**

Higher C places more importance on reducing training margin violations.

##### Q277. Which algorithm combines multiple Decision Trees using bootstrap sampling and randomized feature selection?

A. SVM 
B. Random Forest 
C. Logistic Regression 
D. KNN

**Correct answer — B. Random Forest**

##### Q278. What percentage of observations is approximately omitted from a standard large bootstrap sample?

A. 10% 
B. 25% 
C. 36.8% 
D. 63.2%

**Correct answer — C. 36.8%**

Approximately 63.2% appear at least once.

##### Q279. Which ensemble technique primarily reduces variance through independent model averaging?

A. Bagging 
B. Boosting 
C. PCA 
D. Encoding

**Correct answer — A. Bagging**

##### Q280. Which regularization method can make coefficients exactly zero?

A. Ridge 
B. Lasso 
C. Standardization 
D. Min-Max scaling

**Correct answer — B. Lasso**

Lasso uses L1 regularization.

##### Q281. What does K represent in K-Means?

A. Number of input features 
B. Number of neighbours 
C. Number of clusters 
D. Number of training iterations

**Correct answer — C. Number of clusters**

##### Q282. What does K-Means minimize?

A. Classification error 
B. WCSS 
C. Cross-entropy 
D. Information Gain

**Correct answer — B. WCSS**

##### Q283. Which technique improves initial centroid selection in K-Means?

A. K-Means++ 
B. SMOTE 
C. PCA 
D. Laplace smoothing

**Correct answer — A. K-Means++**

##### Q284. What is the centroid of points `(2, 4)` and `(6, 8)`?

A. `(8, 12)` 
B. `(4, 6)` 
C. `(2, 2)` 
D. `(3, 4)`

**Correct answer — B. `(4, 6)`**

Each coordinate is calculated using its arithmetic mean.

##### Q285. Which silhouette score represents the best-separated clustering among these options?

A. −0.8 
B. 0 
C. 0.4 
D. 0.9

**Correct answer — D. 0.9**

A score closer to 1 indicates better separation under the silhouette criterion.

##### Q286. If \(a=3\) and \(b=6\), what is the silhouette score?

A. 0.25 
B. 0.5 
C. 0.75 
D. −0.5

**Correct answer — B. 0.5**

\[
\frac{6-3}{6}=0.5
\]

##### Q287. Which clustering algorithm can detect noise without specifying K?

A. K-Means 
B. DBSCAN 
C. KNN 
D. Logistic Regression

**Correct answer — B. DBSCAN**

##### Q288. Which label represents noise in Scikit-learn DBSCAN?

A. 0 
B. 1 
C. −1 
D. None

**Correct answer — C. −1**

##### Q289. Which clustering algorithm follows a bottom-up approach?

A. DIANA 
B. AGNES 
C. Linear Regression 
D. Apriori

**Correct answer — B. AGNES**

##### Q290. Which clustering algorithm follows a top-down approach?

A. AGNES 
B. K-Means 
C. DIANA 
D. DBSCAN

**Correct answer — C. DIANA**

##### Q291. Which linkage method uses the minimum distance between observations belonging to different clusters?

A. Complete linkage 
B. Average linkage 
C. Single linkage 
D. Ward linkage

**Correct answer — C. Single linkage**

##### Q292. Which clustering algorithm always uses actual observations as cluster representatives?

A. K-Means 
B. K-Medoids 
C. PCA 
D. DBSCAN

**Correct answer — B. K-Medoids**

##### Q293. Which algorithm uses random samples of a larger dataset to perform medoid-based clustering?

A. CLARA 
B. CLARANS 
C. AGNES 
D. OPTICS

**Correct answer — A. CLARA**

##### Q294. Which clustering algorithm uses reachability distance?

A. KNN 
B. K-Means 
C. OPTICS 
D. Linear Regression

**Correct answer — C. OPTICS**

##### Q295. If an itemset is infrequent, what happens to its supersets according to Apriori?

A. All are frequent 
B. All are infrequent 
C. All have confidence 1 
D. All have lift 0

**Correct answer — B. All are infrequent**

This is the fundamental Apriori pruning property.

##### Q296. If support of A is 0.5 and support of A together with B is 0.3, what is confidence of A → B?

A. 0.15 
B. 0.3 
C. 0.6 
D. 0.8

**Correct answer — C. 0.6**

\[
Confidence=\frac{0.3}{0.5}=0.6
\]

##### Q297. If confidence is 0.8 and support of the consequent is 0.4, what is lift?

A. 0.2 
B. 0.4 
C. 1 
D. 2

**Correct answer — D. 2**

\[
Lift=\frac{0.8}{0.4}=2
\]

##### Q298. A lift value of 1 indicates what relationship?

A. Strong positive association 
B. Negative association 
C. Statistical independence of the measured events 
D. Perfect confidence

**Correct answer — C.**

The antecedent does not change the observed probability of the consequent.

##### Q299. Which observations are generally isolated using fewer partitions in Isolation Forest?

A. Common observations 
B. Duplicate observations 
C. Anomalous observations 
D. Mean observations

**Correct answer — C. Anomalous observations**

##### Q300. What is the objective of Q-Learning?

A. Minimize WCSS 
B. Maximize expected cumulative reward 
C. Minimize entropy 
D. Maximize correlation

**Correct answer — B. Maximize expected cumulative reward**

---

### 24. Scenario-Based Technical Interview Questions

##### Q301. Which algorithm would you select for predicting employee salary?

I would start with Linear Regression because salary is a numerical target and the model provides an interpretable baseline.

If the relationships between salary and input features were strongly nonlinear, I would also evaluate a Random Forest Regressor or Gradient Boosting Regressor.

I would compare their performance using MAE, RMSE and validation scores.

##### Q302. Which algorithm would you select for email spam classification?

I would start with Multinomial Naive Bayes or a linear classifier such as Logistic Regression.

Multinomial Naive Bayes is suitable for nonnegative word-frequency features, computationally efficient and useful for high-dimensional text classification.

I would evaluate precision and recall because incorrectly blocking legitimate emails and missing spam have different consequences.

##### Q303. Which algorithm would you select for a small labeled image dataset?

I would consider KNN and SVM as traditional ML baselines.

I could extract suitable numerical image features, scale them appropriately and train both classifiers.

For more complex images, I would evaluate pretrained deep learning embeddings followed by a classifier such as SVM.

The final choice would depend on validation performance, inference time and available computational resources.

##### Q304. Which algorithm would you select for identifying customer groups without predefined labels?

I would start with K-Means after selecting and scaling meaningful numerical features.

I would evaluate candidate values of K using the Elbow Method and silhouette score.

If the groups had irregular shapes or contained substantial noise, I would also evaluate DBSCAN or OPTICS.

##### Q305. Which algorithm is more suitable when model interpretability is extremely important?

Linear Regression, Logistic Regression and shallow Decision Trees are suitable candidates.

- Linear Regression explains numerical predictions through coefficients.
- Logistic Regression explains changes in class log-odds.
- Decision Trees provide understandable decision rules.

I would select the simplest model that provides acceptable validation performance.

##### Q306. Why might Random Forest outperform a Decision Tree?

An individual Decision Tree can learn noise and become sensitive to small changes in training data.

Random Forest combines multiple randomized trees trained using bootstrap samples and feature subsets.

This diversity reduces variance through aggregation and frequently improves generalization.

However, the improvement must be verified on the actual dataset.

##### Q307. How would you improve KNN performance on the handwritten Digits dataset?

I would:

- Verify that each image is represented consistently using 64 pixel features.
- Check whether additional scaling improves validation performance.
- Compare different K values through cross-validation.
- Evaluate uniform and distance-based voting.
- Compare Manhattan and Euclidean distance.
- Examine the confusion matrix for frequently confused digits.
- Evaluate on the untouched testing dataset after selecting the model.

Since the Digits features have a common original pixel scale, additional standardization should be evaluated experimentally.

##### Q308. Why might a K-Means model produce different results on repeated executions?

K-Means can use different initial centroids during different executions.

Different starting positions may lead to different local solutions.

To improve reproducibility and stability, I would use:

```python
from sklearn.cluster import KMeans

model = KMeans(
    n_clusters=3,
    init="k-means++",
    n_init=20,
    random_state=42
)
```

K-Means++ improves initialization, multiple runs help find a lower-inertia solution, and the fixed random state makes the experiment reproducible.

##### Q309. Why should classification accuracy and silhouette score not be compared directly?

Classification accuracy measures how many predicted labels match known target labels.

Silhouette score measures how well observations fit their clusters according to distances.

Their mathematical definitions, objectives and ranges are different.

For example:

- KNN accuracy = 95%.
- K-Means silhouette score = 0.67.

These values do not establish that KNN is better than K-Means because the algorithms solve different problems.

##### Q310. How would you explain the difference between your KNN practical and K-Means practical in an interview?

In my KNN practical, I worked on supervised handwritten digit classification. Each image was represented using numerical pixel features and had a known digit label. The algorithm classified new observations using nearby labeled training examples.

In my K-Means practical, I worked on unsupervised clustering using Iris flower measurements. The algorithm grouped similar flowers by repeatedly assigning observations to their nearest centroid and updating those centroids.

The main difference was that KNN used known labels to make predictions, while K-Means discovered groups from feature similarity. I evaluated classification using measures such as accuracy and evaluated clustering using measures such as WCSS and silhouette score.

##### Q311. How can traditional Machine Learning algorithms be applied to intelligent video surveillance?

| Application | Possible algorithm |
|---|---|
| Classifying extracted person and vehicle features | SVM or Random Forest |
| Matching stored face feature vectors | KNN or similarity-based matching |
| Grouping similar activity patterns | K-Means |
| Identifying unusual activity measurements | Isolation Forest |
| Detecting dense spatial groups | DBSCAN |
| Reducing high-dimensional visual features | PCA |
| Estimating a binary event probability | Logistic Regression |

These are possible engineering approaches. The actual algorithm must be selected according to the required accuracy, latency, available hardware and operating conditions.

##### Q312. If deep learning is available, why should we still learn traditional Machine Learning algorithms?

Traditional Machine Learning algorithms remain useful because they can:

- Perform well on small and structured datasets.
- Require fewer computational resources.
- Provide interpretable predictions.
- Train quickly.
- Serve as strong baseline models.
- Work with manually extracted or pretrained features.

For example, a computer vision system can use a pretrained neural network to extract image embeddings and an SVM or KNN classifier to classify those embeddings.

Understanding traditional machine learning also helps explain fundamental concepts such as feature scaling, optimization, overfitting, distance calculations, probability and model generalization.

**Sources:**

1. [R: DIvisive ANAlysis Clustering](https://stat.ethz.ch/R-manual/R-devel/library/cluster/html/diana.html?utm_source=chatgpt.com) (stat.ethz.ch)
2. [2.3. Clustering](https://scikit-learn.org/stable/modules/clustering?utm_source=chatgpt.com) (scikit-learn 1.10.0 documentation)
3. [cluster: "Finding Groups in Data": Cluster Analysis Extended Rousseeuw et al.](https://stat.ethz.ch/CRAN/web/packages/cluster/cluster.pdf?utm_source=chatgpt.com#page=15) (stat.ethz.ch)
4. [CLARANS: a method for clustering objects for spatial data mining - Knowledge and Data Engineering, IEEE Transactions on](https://www.cs.upc.edu/~bejar/URL/material_art/DM%20clustring%20Clarans.pdf?utm_source=chatgpt.com#page=5) (cs.upc.edu)

---

## #9 · User · 12/21/2026, 5:42:22 PM

Start Next Phase

---

## #10 · ChatGPT · 12/21/2026, 5:47:43 PM · gpt-6.3-astra-wm

### Phase 5 — Model Evaluation, Optimization and Scikit-learn Programming

#### 1. Model Evaluation Fundamentals

##### Q1. What is model evaluation?

**Answer:** Model evaluation is the process of measuring how well a trained machine learning model performs on unseen data.

Its main purposes are to:

- Measure prediction performance.
- Identify overfitting and underfitting.
- Compare different algorithms.
- Select the best model.
- Check whether the model is suitable for real-world applications.

| Problem type | Evaluation metrics |
|---|---|
| Classification | Accuracy, Precision, Recall, F1-score, ROC-AUC |
| Regression | MAE, MSE, RMSE, R² |
| Clustering | Silhouette Score, Davies-Bouldin Index, CH Index, ARI |

##### Q2. What is the difference between training, validation and testing data?

| Training data | Validation data | Testing data |
|---|---|---|
| Trains the model | Selects and improves the model | Evaluates final performance |
| Learns model parameters | Tunes hyperparameters | Measures generalization |
| Used during fitting | Used during model selection | Kept separate until final evaluation |

**Example:** For a dataset containing 1,000 records:

- Training — 700 records.
- Validation — 150 records.
- Testing — 150 records.

These percentages can change depending on the dataset.

##### Q3. What is generalization?

**Answer:** Generalization is the ability of a trained model to make accurate predictions on new, unseen data.

For example, a face recognition model trained using indoor photographs should also perform well on previously unseen photographs taken under different lighting conditions.

##### Q4. Why should we avoid evaluating a model only on training data?

**Answer:** The model has already learned from training data, so its training performance may be unrealistically high.

For example:

- Training accuracy = 100%.
- Testing accuracy = 72%.

This indicates that the model may have memorized training examples and failed to generalize.

---

#### 2. Confusion Matrix

##### Q5. What is a confusion matrix?

**Answer:** A confusion matrix is a table that compares actual class labels with predicted class labels.

It shows the number and types of correct and incorrect predictions.

For binary classification, Scikit-learn uses the following arrangement when labels are ordered `[0, 1]`.

| Actual / Predicted | Negative (0) | Positive (1) |
|---|---:|---:|
| Negative (0) | TN | FP |
| Positive (1) | FN | TP |

- Rows represent actual values.
- Columns represent predicted values.
- Diagonal elements represent correct predictions.
- Other elements represent incorrect predictions.

##### Q6. Explain TP, TN, FP and FN with an example.

**Answer:** Consider a security system that detects unauthorized persons.

Assume:

- Positive = Unauthorized person.
- Negative = Authorized person.

| Term | Meaning | Example |
|---|---|---|
| True Positive (TP) | Correct positive prediction | Unauthorized person detected |
| True Negative (TN) | Correct negative prediction | Authorized person allowed |
| False Positive (FP) | Incorrect positive prediction | Authorized person flagged |
| False Negative (FN) | Incorrect negative prediction | Unauthorized person missed |

**Easy way to remember:**

- True = Correct prediction.
- False = Incorrect prediction.
- Positive = Predicted positive.
- Negative = Predicted negative.

##### Q7. What are Type I and Type II errors?

| Type I error | Type II error |
|---|---|
| False Positive | False Negative |
| Incorrectly rejects a true null hypothesis | Fails to reject a false null hypothesis |
| False alarm | Missed detection |
| Genuine user flagged | Intruder missed |

This mapping assumes the null hypothesis represents the negative class.

##### Q8. How many elements are present in a confusion matrix?

**Answer:** For a classification problem containing \(K\) classes:

\[
\text{Matrix size}=K\times K
\]

\[
\text{Total elements}=K^2
\]

| Classes | Matrix size | Elements |
|---:|---:|---:|
| 2 | 2 × 2 | 4 |
| 3 | 3 × 3 | 9 |
| 5 | 5 × 5 | 25 |
| 10 | 10 × 10 | 100 |

---

#### 3. Accuracy, Precision, Recall and F1-Score

##### Q9. What is accuracy?

**Answer:** Accuracy measures the proportion of correctly classified observations out of all observations.

\[
Accuracy=\frac{TP+TN}{TP+TN+FP+FN}
\]

Example:

Out of 100 predictions, 90 are correct.

\[
Accuracy=\frac{90}{100}=90\%
\]

**Suitable when:**

- Classes are reasonably balanced.
- Different classification errors have similar consequences.

**Limitation:** Accuracy can be misleading for imbalanced datasets.

##### Q10. What is precision?

**Answer:** Precision measures how many predicted positive observations are actually positive.

\[
Precision=\frac{TP}{TP+FP}
\]

Example:

A security system generates 20 intrusion alerts, but only 15 are genuine intrusions.

\[
Precision=\frac{15}{20}=75\%
\]

**High precision means fewer false alarms relative to all positive predictions.**

Applications include:

- Spam detection.
- Fraud alerts requiring manual investigation.
- Security alert systems.

##### Q11. What is recall?

**Answer:** Recall measures how many actual positive observations are correctly detected.

\[
Recall=\frac{TP}{TP+FN}
\]

Example:

There are 20 actual intrusions, and the system detects 18.

\[
Recall=\frac{18}{20}=90\%
\]

**High recall means fewer missed positive cases.**

Recall is also called:

- Sensitivity.
- True Positive Rate (TPR).

##### Q12. What is the difference between precision and recall?

| Precision | Recall |
|---|---|
| How many positive predictions were correct? | How many actual positives were detected? |
| \(TP/(TP+FP)\) | \(TP/(TP+FN)\) |
| Focuses on false positives | Focuses on false negatives |
| Important when false alarms are costly | Important when missed detections are costly |

**Memory trick:**

- Precision → Predicted positives.
- Recall → Real positives.

##### Q13. What is F1-score?

**Answer:** F1-score is the harmonic mean of precision and recall.

\[
F1=2\times\frac{Precision\times Recall}{Precision+Recall}
\]

An equivalent formula is:

\[
F1=\frac{2TP}{2TP+FP+FN}
\]

Its value generally ranges from 0 to 1.

- 1 indicates perfect precision and recall.
- 0 indicates that no true positives were correctly identified when positive cases or predictions exist.

F1-score is useful when both precision and recall are important.

##### Q14. Why does F1-score use the harmonic mean?

**Answer:** The harmonic mean penalizes situations where one metric is very low.

Suppose:

- Precision = 1.
- Recall = 0.2.

Arithmetic mean:

\[
\frac{1+0.2}{2}=0.6
\]

Harmonic mean:

\[
F1=\frac{2(1)(0.2)}{1+0.2}
\]

\[
F1=0.3333
\]

The F1-score exposes the poor recall more clearly.

##### Q15. What is specificity?

**Answer:** Specificity measures the proportion of actual negative observations correctly classified.

\[
Specificity=\frac{TN}{TN+FP}
\]

It is also called the **True Negative Rate (TNR)**.

For a security system where intrusion is the positive class, specificity measures how successfully genuine users avoid false alarms.

##### Q16. What are False Positive Rate and False Negative Rate?

**Answer:**

**False Positive Rate (FPR)** measures the proportion of actual negatives incorrectly classified as positive.

\[
FPR=\frac{FP}{FP+TN}
\]

\[
FPR=1-Specificity
\]

**False Negative Rate (FNR)** measures the proportion of actual positives incorrectly classified as negative.

\[
FNR=\frac{FN}{FN+TP}
\]

\[
FNR=1-Recall
\]

##### Q17. What is balanced accuracy?

**Answer:** Balanced accuracy is the average recall across classes.

For binary classification:

\[
Balanced\ Accuracy=\frac{Sensitivity+Specificity}{2}
\]

It gives equal importance to positive and negative classes, making it useful for imbalanced datasets.

##### Q18. What are the important classification formulas to remember?

| Metric | Formula |
|---|---|
| Accuracy | \(\frac{TP+TN}{TP+TN+FP+FN}\) |
| Error rate | \(\frac{FP+FN}{TP+TN+FP+FN}\) |
| Precision | \(\frac{TP}{TP+FP}\) |
| Recall | \(\frac{TP}{TP+FN}\) |
| Sensitivity | \(\frac{TP}{TP+FN}\) |
| Specificity | \(\frac{TN}{TN+FP}\) |
| FPR | \(\frac{FP}{FP+TN}\) |
| FNR | \(\frac{FN}{FN+TP}\) |
| F1-score | \(\frac{2TP}{2TP+FP+FN}\) |
| Balanced accuracy | \(\frac{TPR+TNR}{2}\) |

---

#### 4. Classification Numerical Questions

##### Q19. Given the following confusion matrix, calculate all major classification metrics.

| Actual / Predicted | Negative | Positive |
|---|---:|---:|
| Negative | 50 | 10 |
| Positive | 5 | 35 |

**Answer:**

Identify the values.

- TN = 50
- FP = 10
- FN = 5
- TP = 35

Total observations:

\[
50+10+5+35=100
\]

**Step 1 — Accuracy**

\[
Accuracy=\frac{35+50}{100}
\]

\[
\boxed{Accuracy=85\%}
\]

**Step 2 — Precision**

\[
Precision=\frac{35}{35+10}
\]

\[
=\frac{35}{45}=0.7778
\]

\[
\boxed{Precision=77.78\%}
\]

**Step 3 — Recall**

\[
Recall=\frac{35}{35+5}
\]

\[
=\frac{35}{40}=0.875
\]

\[
\boxed{Recall=87.5\%}
\]

**Step 4 — F1-score**

\[
F1=\frac{2(35)}{2(35)+10+5}
\]

\[
=\frac{70}{85}
\]

\[
\boxed{F1=82.35\%}
\]

**Step 5 — Specificity**

\[
Specificity=\frac{50}{50+10}
\]

\[
\boxed{Specificity=83.33\%}
\]

**Step 6 — False Positive Rate**

\[
FPR=\frac{10}{60}
\]

\[
\boxed{FPR=16.67\%}
\]

**Step 7 — False Negative Rate**

\[
FNR=\frac{5}{40}
\]

\[
\boxed{FNR=12.5\%}
\]

**Step 8 — Balanced accuracy**

\[
=\frac{87.5+83.33}{2}
\]

\[
\boxed{Balanced\ Accuracy=85.42\%}
\]

##### Q20. A model has precision of 80% and recall of 60%. Calculate F1-score.

**Answer:**

\[
P=0.8,\quad R=0.6
\]

\[
F1=\frac{2PR}{P+R}
\]

\[
=\frac{2(0.8)(0.6)}{0.8+0.6}
\]

\[
=\frac{0.96}{1.4}
\]

\[
\boxed{F1=68.57\%}
\]

##### Q21. A model correctly detects 90 out of 100 actual positive cases. It incorrectly flags 30 negative cases. Calculate precision and recall.

**Answer:**

- TP = 90.
- FN = 100 − 90 = 10.
- FP = 30.

Precision:

\[
=\frac{90}{90+30}
=\frac{90}{120}=75\%
\]

Recall:

\[
=\frac{90}{90+10}
=\frac{90}{100}=90\%
\]

\[
\boxed{Precision=75\%,\ Recall=90\%}
\]

Accuracy cannot be calculated because TN or the total number of observations is unknown.

##### Q22. A model has precision of 100%. Does it mean recall is also 100%?

**Answer:** No.

Suppose:

- TP = 10.
- FP = 0.
- FN = 90.

\[
Precision=\frac{10}{10+0}=100\%
\]

\[
Recall=\frac{10}{10+90}=10\%
\]

Every positive prediction is correct, but the model misses 90 actual positive cases.

##### Q23. What happens when a model predicts every observation as negative?

**Answer:**

Assuming actual positive cases exist:

- TP = 0.
- FP = 0.
- FN = All actual positives.
- TN = All actual negatives.
- Recall = 0.
- F1-score = 0.
- Precision is mathematically undefined because \(TP+FP=0\).

Scikit-learn allows this situation to be handled using `zero_division=0`.

---

#### 5. Binary and Multiclass Evaluation

##### Q24. What is the difference between binary and multiclass classification?

| Binary classification | Multiclass classification |
|---|---|
| Two possible classes | More than two classes |
| 2 × 2 confusion matrix | K × K confusion matrix |
| Spam or genuine | Handwritten digits 0–9 |
| Authorized or unauthorized | Different employee identities |

##### Q25. How are precision and recall calculated for multiclass classification?

**Answer:** Each class is temporarily considered positive, and all remaining classes are considered negative.

This approach is called **One-vs-Rest** evaluation.

Consider the following confusion matrix.

| Actual / Predicted | A | B | C |
|---|---:|---:|---:|
| A | 5 | 1 | 0 |
| B | 1 | 2 | 0 |
| C | 0 | 1 | 0 |

For class A:

- TP = 5.
- FP = 1.
- FN = 1.
- TN = 3.

\[
Precision_A=\frac{5}{6}=83.33\%
\]

\[
Recall_A=\frac{5}{6}=83.33\%
\]

Similarly, calculate the metrics for the remaining classes.

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| A | 0.8333 | 0.8333 | 0.8333 | 6 |
| B | 0.5000 | 0.6667 | 0.5714 | 3 |
| C | 0.0000 | 0.0000 | 0.0000 | 1 |

Here, undefined precision for class C is assigned zero.

##### Q26. What is support in a classification report?

**Answer:** Support is the number of actual observations belonging to a particular class.

From the previous example:

- Class A support = 6.
- Class B support = 3.
- Class C support = 1.

Total support = 10.

##### Q27. What is macro averaging?

**Answer:** Macro averaging calculates a metric independently for every class and takes their arithmetic mean.

Every class receives equal importance.

\[
Macro\ F1=\frac{F1_A+F1_B+F1_C}{3}
\]

Using the previous example:

\[
=\frac{0.8333+0.5714+0}{3}
\]

\[
\boxed{Macro\ F1=0.4683}
\]

**Use when:** Performance on minority classes is important.

##### Q28. What is weighted averaging?

**Answer:** Weighted averaging calculates the average metric according to the number of actual observations in each class.

\[
Weighted\ F1=
\frac{\sum Support_i\times F1_i}{\sum Support_i}
\]

\[
=\frac{6(0.8333)+3(0.5714)+1(0)}{10}
\]

\[
\boxed{Weighted\ F1=0.6714}
\]

Classes with more observations receive greater importance.

##### Q29. What is micro averaging?

**Answer:** Micro averaging combines TP, FP and FN counts across all classes before calculating the metric.

\[
Micro\ Precision=\frac{\sum TP}{\sum TP+\sum FP}
\]

For the previous example:

- Total correct predictions = 7.
- Total incorrect predictions = 3.

\[
Micro\ Precision=\frac{7}{7+3}=0.7
\]

\[
Micro\ Recall=0.7
\]

\[
\boxed{Micro\ F1=0.7}
\]

For ordinary single-label multiclass classification covering all classes:

\[
Micro\ Precision=Micro\ Recall=Micro\ F1=Accuracy
\]

##### Q30. What is the difference between micro, macro and weighted averaging?

| Property | Micro | Macro | Weighted |
|---|---|---|---|
| Calculation | Combines counts | Average of class metrics | Support-weighted average |
| Equal class importance | No | Yes | No |
| Majority class influence | High | Equal to other classes | High |
| Useful for | Overall correctness | Minority-class evaluation | Overall class-weighted performance |
| Previous F1 result | 0.7000 | 0.4683 | 0.6714 |

**Important:** Macro F1 is the average of individual class F1-scores. Calculating the F1-score of macro precision and macro recall can produce a different result.

##### Q31. What is a classification report?

**Answer:** A classification report provides a detailed summary of classification performance.

It contains:

- Precision.
- Recall.
- F1-score.
- Support.
- Accuracy.
- Macro average.
- Weighted average.

```python
from sklearn.metrics import classification_report

actual = [0, 0, 1, 1]
predicted = [0, 1, 1, 1]

print(classification_report(
    actual, predicted, zero_division=0
))
```

**Output:**

```text
              precision    recall  f1-score   support

           0       1.00      0.50      0.67         2
           1       0.67      1.00      0.80         2

    accuracy                           0.75         4
   macro avg       0.83      0.75      0.73         4
weighted avg       0.83      0.75      0.73         4
```

---

#### 6. Imbalanced Datasets and Security Applications

##### Q32. What is an imbalanced dataset?

**Answer:** An imbalanced dataset contains significantly different numbers of observations across classes.

Example:

| Class | Records |
|---|---:|
| Genuine transactions | 9,900 |
| Fraudulent transactions | 100 |

The majority class contains 99% of the observations.

##### Q33. Why is accuracy misleading for imbalanced datasets?

**Answer:** Suppose a model predicts every transaction as genuine.

- TN = 9,900.
- FN = 100.
- TP = 0.
- FP = 0.

\[
Accuracy=\frac{9900}{10000}=99\%
\]

However:

\[
Recall=\frac{0}{100}=0\%
\]

The model misses every fraudulent transaction despite achieving 99% accuracy.

Better evaluation measures include:

- Precision.
- Recall.
- F1-score.
- Balanced accuracy.
- Precision-recall curve.
- Average precision.

##### Q34. How can we handle an imbalanced dataset?

**Answer:**

| Technique | Working |
|---|---|
| Oversampling | Increases minority-class observations |
| Undersampling | Reduces majority-class observations |
| SMOTE | Generates synthetic minority-class examples |
| Class weights | Increases the penalty for minority-class errors |
| Threshold tuning | Changes the decision boundary |
| Stratified splitting | Preserves class proportions |
| Appropriate metrics | Measures minority-class performance |

Example:

```python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression(class_weight="balanced")
```

`class_weight="balanced"` automatically assigns higher weights to less frequent classes.

**Important:** Apply oversampling and SMOTE only to training data, inside each training fold during cross-validation.

##### Q35. A security model achieves 90% recall and 95% specificity. Is it necessarily reliable?

**Answer:** Its practical usefulness also depends on how frequently intrusions occur.

Suppose there are 10,000 observations.

- Actual intrusions = 100.
- Genuine observations = 9,900.

Calculate TP:

\[
TP=100(0.90)=90
\]

Calculate FN:

\[
FN=100-90=10
\]

Calculate TN:

\[
TN=9900(0.95)=9405
\]

Calculate FP:

\[
FP=9900-9405=495
\]

Precision:

\[
Precision=\frac{90}{90+495}
\]

\[
\boxed{Precision=15.38\%}
\]

Accuracy:

\[
Accuracy=\frac{9405+90}{10000}
\]

\[
\boxed{Accuracy=94.95\%}
\]

Although the system detects 90% of intrusions, only approximately 15 out of every 100 generated alerts represent genuine intrusions.

##### Q36. Which metric is most important for a face recognition access-control system?

**Answer:** First define what the positive class represents.

Suppose positive means that a person's identity is accepted as genuine.

| Event | Result |
|---|---|
| Genuine user accepted | TP |
| Impostor rejected | TN |
| Impostor accepted | FP |
| Genuine user rejected | FN |

Important biometric evaluation metrics include:

**False Acceptance Rate (FAR)**

\[
FAR=\frac{\text{Impostor attempts accepted}}
{\text{Total impostor attempts}}
\]

**False Rejection Rate (FRR)**

\[
FRR=\frac{\text{Genuine attempts rejected}}
{\text{Total genuine attempts}}
\]

For high-security access control, minimizing FAR is usually the priority. FRR must also remain acceptable so genuine users can access the system.

##### Q37. Which metric should be selected for different machine learning applications?

| Application | Important metric | Reason |
|---|---|---|
| Intrusion detection | Recall | Reduce missed intrusions |
| Spam filtering | Precision | Reduce genuine emails marked as spam |
| Fraud screening | Recall and precision | Detect fraud while controlling investigation workload |
| Face verification | FAR and FRR | Balance unauthorized access and genuine-user rejection |
| Balanced digit classification | Accuracy | Classes and error costs may be similar |
| Imbalanced multiclass classification | Macro F1 | Give equal importance to classes |
| House price prediction | MAE or RMSE | Measure prediction errors |
| Customer clustering | Silhouette score | Measure cluster separation and compactness |

---

#### 7. Decision Threshold and Precision-Recall Trade-Off

##### Q38. What is a decision threshold?

**Answer:** A decision threshold converts a prediction score or probability into a class label.

Suppose the threshold is 0.5 and the rule is to predict positive when the probability is at least 0.5.

| Probability | Prediction |
|---:|---|
| 0.90 | Positive |
| 0.75 | Positive |
| 0.50 | Positive |
| 0.35 | Negative |
| 0.10 | Negative |

```python
import numpy as np

probabilities = np.array([0.90, 0.75, 0.50, 0.35, 0.10])

predictions = (probabilities >= 0.5).astype(int)

print(predictions)
```

**Output:**

```text
[1 1 1 0 0]
```

##### Q39. What happens when we increase or decrease the decision threshold?

| Increase threshold | Decrease threshold |
|---|---|
| Fewer positive predictions | More positive predictions |
| FP decreases or remains unchanged | FP increases or remains unchanged |
| FN increases or remains unchanged | FN decreases or remains unchanged |
| Recall decreases or remains unchanged | Recall increases or remains unchanged |
| Precision often increases | Precision often decreases |

Precision can fluctuate depending on the actual ordering of observations.

##### Q40. Explain the precision-recall trade-off with a numerical example.

**Answer:**

Consider these four observations.

| Observation | Actual class | Predicted probability |
|---|---:|---:|
| A | 1 | 0.90 |
| B | 0 | 0.80 |
| C | 1 | 0.40 |
| D | 0 | 0.10 |

Predict positive when probability ≥ threshold.

**At threshold 0.90**

Predictions = `[1, 0, 0, 0]`

- TP = 1.
- FP = 0.
- FN = 1.

\[
Precision=\frac{1}{1}=100\%
\]

\[
Recall=\frac{1}{2}=50\%
\]

**At threshold 0.40**

Predictions = `[1, 1, 1, 0]`

- TP = 2.
- FP = 1.
- FN = 0.

\[
Precision=\frac{2}{3}=66.67\%
\]

\[
Recall=\frac{2}{2}=100\%
\]

Lowering the threshold detected the remaining positive observation while introducing one false positive.

##### Q41. How should we select the best decision threshold?

**Answer:** Select a threshold using validation data according to application requirements.

Suppose:

- Cost of one FP = ₹10.
- Cost of one FN = ₹1,000.

\[
Total\ Cost=FP\times Cost_{FP}+FN\times Cost_{FN}
\]

| Threshold | FP | FN | Total cost |
|---:|---:|---:|---:|
| 0.50 | 20 | 5 | ₹5,200 |
| 0.30 | 60 | 1 | ₹1,600 |

The threshold of 0.30 is better under these assumed costs, even though it produces more false positives.

##### Q42. What is F-beta score?

**Answer:** F-beta score is a generalized version of F1-score that allows different importance to precision and recall.

\[
F_\beta=(1+\beta^2)
\frac{Precision\times Recall}
{\beta^2Precision+Recall}
\]

| Metric | Priority |
|---|---|
| F0.5 | Precision |
| F1 | Equal importance |
| F2 | Recall |

F2-score can be useful when missing positive cases is particularly costly.

---

#### 8. ROC Curve and AUC

##### Q43. What is an ROC curve?

**Answer:** ROC stands for **Receiver Operating Characteristic**.

It represents classification performance across different decision thresholds.

- X-axis = False Positive Rate.
- Y-axis = True Positive Rate.

\[
TPR=\frac{TP}{TP+FN}
\]

\[
FPR=\frac{FP}{FP+TN}
\]

A good ROC curve approaches the top-left corner, where TPR is high and FPR is low.

##### Q44. What is AUC?

**Answer:** AUC stands for **Area Under the Curve**.

ROC-AUC measures the model's ability to rank positive observations above negative observations.

| ROC-AUC | Interpretation |
|---:|---|
| 1.0 | Perfect ranking |
| 0.9 | Strong ranking |
| 0.8 | Generally good ranking |
| 0.5 | Random-level ranking |
| Below 0.5 | Ranking worse than random |

The acceptable value depends on the application.

An AUC of 0.90 means a randomly selected positive observation has a 90% ranking success rate against a randomly selected negative observation, counting ties as half.

##### Q45. Calculate ROC-AUC for the following observations.

| Actual class | Score |
|---:|---:|
| 1 | 0.90 |
| 0 | 0.80 |
| 1 | 0.40 |
| 0 | 0.10 |

**Answer:**

Positive scores = `[0.90, 0.40]`

Negative scores = `[0.80, 0.10]`

Compare every positive score with every negative score.

| Positive | Negative | Correct ranking |
|---:|---:|---|
| 0.90 | 0.80 | Yes |
| 0.90 | 0.10 | Yes |
| 0.40 | 0.80 | No |
| 0.40 | 0.10 | Yes |

Total comparisons = 4.

Correct comparisons = 3.

\[
ROC\text{-}AUC=\frac{3}{4}
\]

\[
\boxed{ROC\text{-}AUC=0.75}
\]

##### Q46. What is a precision-recall curve?

**Answer:** A precision-recall curve shows the relationship between precision and recall at different classification thresholds.

- X-axis = Recall.
- Y-axis = Precision.

It is especially useful when positive observations are rare.

Using the previous example:

| Threshold | Precision | Recall | FPR |
|---:|---:|---:|---:|
| 0.90 | 1.000 | 0.50 | 0.00 |
| 0.80 | 0.500 | 0.50 | 0.50 |
| 0.40 | 0.667 | 1.00 | 0.50 |
| 0.10 | 0.500 | 1.00 | 1.00 |

![ROC and precision-recall curves](files/Phase5_ROC_PR.png)

[Phase5_ROC_PR.png](files/Phase5_ROC_PR.png)

##### Q47. What is Average Precision (AP)?

**Answer:** Average precision summarizes the precision-recall curve by weighting precision according to increases in recall.

\[
AP=\sum_n(R_n-R_{n-1})P_n
\]

For the previous example:

\[
AP=(0.5-0)(1)+(1-0.5)(0.6667)
\]

\[
=0.5+0.3333
\]

\[
\boxed{AP=0.8333}
\]

Average precision and trapezoidal area under the precision-recall curve can produce different values.

##### Q48. What is the difference between ROC-AUC and PR-AUC?

| ROC-AUC | PR-AUC |
|---|---|
| Uses TPR and FPR | Uses precision and recall |
| Evaluates positive-negative ranking | Focuses on positive-class detection quality |
| Random baseline approximately 0.5 | Random baseline relates to positive-class proportion |
| Can look strong with rare positives despite many false alerts | Highlights false alerts relative to true alerts |

For highly imbalanced intrusion detection, inspect the precision-recall curve alongside ROC-AUC and the operating threshold.

##### Q49. Write Python code to calculate ROC-AUC and Average Precision.

**Answer:**

```python
from sklearn.metrics import roc_auc_score
from sklearn.metrics import average_precision_score

actual = [1, 0, 1, 0]
scores = [0.90, 0.80, 0.40, 0.10]

auc = roc_auc_score(actual, scores)
ap = average_precision_score(actual, scores)

print("ROC-AUC:", auc)
print("Average Precision:", round(ap, 4))
```

**Output:**

```text
ROC-AUC: 0.75
Average Precision: 0.8333
```

Use continuous prediction scores or probabilities so the calculation can evaluate different thresholds.

---

#### 9. Regression Evaluation Metrics

##### Q50. What is a residual?

**Answer:** A residual is the difference between an actual value and its predicted value.

\[
Residual=y_i-\hat y_i
\]

Example:

- Actual price = ₹50,000.
- Predicted price = ₹46,000.

\[
Residual=50000-46000=4000
\]

##### Q51. What is Mean Absolute Error (MAE)?

**Answer:** MAE calculates the average absolute difference between actual and predicted values.

\[
MAE=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat y_i|
\]

**Advantages:**

- Easy to interpret.
- Same unit as the target variable.
- Less sensitive to extreme errors than MSE.

**Best value:** 0.

##### Q52. What is Mean Squared Error (MSE)?

**Answer:** MSE calculates the average squared difference between actual and predicted values.

\[
MSE=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2
\]

Squaring gives greater importance to large prediction errors.

**Advantages:**

- Penalizes large errors.
- Useful as a regression training objective.
- Differentiable with respect to predictions.

**Disadvantage:** Sensitive to outliers and expressed in squared units.

##### Q53. What is Root Mean Squared Error (RMSE)?

**Answer:** RMSE is the square root of MSE.

\[
RMSE=\sqrt{\frac{1}{n}
\sum_{i=1}^{n}(y_i-\hat y_i)^2}
\]

It penalizes large errors while remaining in the original unit of the target variable.

##### Q54. What is R-squared?

**Answer:** R², also called the coefficient of determination, measures how much of the variation in the target variable is explained by the model relative to the mean-prediction reference.

\[
R^2=1-\frac{SS_{res}}{SS_{tot}}
\]

Where:

\[
SS_{res}=\sum(y_i-\hat y_i)^2
\]

\[
SS_{tot}=\sum(y_i-\bar y)^2
\]

| R² value | Meaning |
|---:|---|
| 1 | Perfect prediction |
| 0.85 | Explains 85% of target variation on the evaluated data |
| 0 | Same squared error as predicting the evaluated target mean |
| Negative | Worse squared error than the mean reference |

##### Q55. Calculate MAE, MSE, RMSE and R² for the following dataset.

| Actual | Predicted |
|---:|---:|
| 3 | 2 |
| 5 | 5 |
| 7 | 9 |

**Answer:**

**Step 1 — Calculate errors.**

| Actual | Predicted | Error | Absolute error | Squared error |
|---:|---:|---:|---:|---:|
| 3 | 2 | 1 | 1 | 1 |
| 5 | 5 | 0 | 0 | 0 |
| 7 | 9 | -2 | 2 | 4 |
| Total | | | 3 | 5 |

**Step 2 — MAE**

\[
MAE=\frac{1+0+2}{3}
\]

\[
\boxed{MAE=1}
\]

**Step 3 — MSE**

\[
MSE=\frac{1+0+4}{3}
\]

\[
\boxed{MSE=1.6667}
\]

**Step 4 — RMSE**

\[
RMSE=\sqrt{1.6667}
\]

\[
\boxed{RMSE=1.291}
\]

**Step 5 — R²**

Calculate mean:

\[
\bar y=\frac{3+5+7}{3}=5
\]

\[
SS_{res}=5
\]

\[
SS_{tot}=(3-5)^2+(5-5)^2+(7-5)^2
\]

\[
=4+0+4=8
\]

\[
R^2=1-\frac{5}{8}
\]

\[
\boxed{R^2=0.375}
\]

The model explains 37.5% of the variation in the evaluated target values.

##### Q56. What is the difference between MAE, MSE, RMSE and R²?

| Property | MAE | MSE | RMSE | R² |
|---|---|---|---|---|
| Best value | 0 | 0 | 0 | 1 |
| Better direction | Lower | Lower | Lower | Higher |
| Original target unit | Yes | Squared | Yes | Unitless |
| Sensitivity to large errors | Lower | High | High | Uses squared errors |
| Main purpose | Average absolute error | Penalize large errors | Error in original units | Explained variation |

##### Q57. Can R² be negative?

**Answer:** Yes.

Suppose:

\[
SS_{res}=150,\quad SS_{tot}=100
\]

\[
R^2=1-\frac{150}{100}
\]

\[
\boxed{R^2=-0.5}
\]

This indicates that the model performs worse than the mean-prediction reference.

##### Q58. Does R² = 0.85 mean 85% prediction accuracy?

**Answer:** No. It means that the model explains 85% of the target variation on the evaluated data.

Classification accuracy measures the proportion of correct class predictions. Regression R² measures relative squared-error performance.

##### Q59. Write a Python program to calculate regression evaluation metrics.

**Answer:**

```python
import numpy as np
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

actual = [3, 5, 7]
predicted = [2, 5, 9]

mae = mean_absolute_error(actual, predicted)
mse = mean_squared_error(actual, predicted)
rmse = np.sqrt(mse)
r2 = r2_score(actual, predicted)

print("MAE:", mae)
print("MSE:", round(mse, 4))
print("RMSE:", round(rmse, 4))
print("R2:", r2)
```

**Output:**

```text
MAE: 1.0
MSE: 1.6667
RMSE: 1.291
R2: 0.375
```

**Time complexity:** \(O(n)\) for each metric.

---

#### 10. Clustering Evaluation

##### Q60. How do we evaluate clustering when actual labels are unavailable?

**Answer:** We use internal evaluation metrics that measure cluster compactness and separation.

- Silhouette Score.
- Davies-Bouldin Index.
- Calinski-Harabasz Index.

When reference labels are available, external evaluation metrics such as Adjusted Rand Index can be used.

##### Q61. What is Silhouette Score?

**Answer:** Silhouette Score measures how similar a data point is to its own cluster compared with its nearest alternative cluster.

\[
s(i)=\frac{b(i)-a(i)}{\max(a(i),b(i))}
\]

Where:

- \(a(i)\) = Average distance to other points in the same cluster.
- \(b(i)\) = Smallest average distance to points in another cluster.

| Score | Meaning |
|---:|---|
| Close to +1 | Well-separated observation |
| Close to 0 | Observation near a cluster boundary |
| Negative | Observation may fit another cluster better |

The overall score is the mean of all individual silhouette scores.

##### Q62. Calculate the Silhouette Score if \(a=2\) and \(b=6\).

**Answer:**

\[
s=\frac{b-a}{\max(a,b)}
\]

\[
=\frac{6-2}{6}
\]

\[
=\frac{4}{6}
\]

\[
\boxed{s=0.6667}
\]

The observation fits reasonably well within its assigned cluster.

##### Q63. Calculate the overall Silhouette Score for clusters {1,3} and {7,9}.

**Answer:**

For observation 1:

\[
a=|1-3|=2
\]

\[
b=\frac{|1-7|+|1-9|}{2}
=\frac{6+8}{2}=7
\]

\[
s(1)=\frac{7-2}{7}=0.7143
\]

Similarly:

| Observation | a | b | Silhouette |
|---:|---:|---:|---:|
| 1 | 2 | 7 | 0.7143 |
| 3 | 2 | 5 | 0.6000 |
| 7 | 2 | 5 | 0.6000 |
| 9 | 2 | 7 | 0.7143 |

\[
Overall=\frac{0.7143+0.6+0.6+0.7143}{4}
\]

\[
\boxed{Silhouette=0.6571}
\]

##### Q64. What is the Davies-Bouldin Index?

**Answer:** The Davies-Bouldin Index measures the similarity between clusters using their internal scatter and the distance between their centers.

\[
DB=\frac{1}{K}\sum_{i=1}^{K}
\max_{j\neq i}
\left(\frac{S_i+S_j}{M_{ij}}\right)
\]

Where:

- \(S_i\) = Average distance of cluster points from their centroid.
- \(M_{ij}\) = Distance between cluster centroids.
- \(K\) = Number of clusters.

**Lower value indicates better clustering.**

For clusters `{1,3}` and `{7,9}`:

- Centroids = 2 and 8.
- Average scatter of each cluster = 1.
- Distance between centroids = 6.

\[
DB=\frac{1+1}{6}
\]

\[
\boxed{DB=0.3333}
\]

##### Q65. What is the Calinski-Harabasz Index?

**Answer:** The Calinski-Harabasz Index measures the ratio of between-cluster dispersion to within-cluster dispersion, adjusted for the number of clusters and observations.

\[
CH=\frac{B/(K-1)}{W/(n-K)}
\]

Where:

- \(B\) = Between-cluster sum of squares.
- \(W\) = Within-cluster sum of squares.
- \(K\) = Number of clusters.
- \(n\) = Number of observations.

**Higher value generally indicates better clustering.**

For the previous clusters:

\[
B=2(2-5)^2+2(8-5)^2=36
\]

\[
W=1+1+1+1=4
\]

\[
CH=\frac{36/(2-1)}{4/(4-2)}
\]

\[
=\frac{36}{2}
\]

\[
\boxed{CH=18}
\]

##### Q66. What is the Adjusted Rand Index (ARI)?

**Answer:** ARI measures the agreement between predicted clustering and reference labels while adjusting for agreement expected by chance.

It evaluates whether pairs of observations are grouped together or separated consistently.

| ARI value | Meaning |
|---:|---|
| 1 | Perfect agreement |
| Approximately 0 | Chance-level agreement |
| Negative | Worse agreement than expected by chance |

Example:

```python
from sklearn.metrics import adjusted_rand_score

actual = [0, 0, 1, 1]
predicted = [1, 1, 0, 0]

print(adjusted_rand_score(actual, predicted))
```

**Output:**

```text
1.0
```

The grouping is identical even though the cluster numbers are exchanged.

##### Q67. Compare the clustering evaluation metrics.

| Metric | Best direction | Reference labels required | Measures |
|---|---|---|---|
| Silhouette | Higher | No | Compactness and separation |
| Davies-Bouldin | Lower | No | Cluster similarity |
| Calinski-Harabasz | Higher | No | Between/within dispersion |
| Adjusted Rand Index | Higher | Yes | Agreement with reference grouping |
| Inertia | Lower for fixed K | No | Within-cluster squared distances |

##### Q68. Can we use classification accuracy directly to evaluate K-Means clustering?

**Answer:** Direct label accuracy can be misleading because cluster numbers are arbitrary.

Example:

```text
Actual:     [0, 0, 1, 1]
Predicted:  [1, 1, 0, 0]
```

- Direct accuracy = 0%.
- ARI = 1.

Both groupings are identical.

##### Q69. Why can Silhouette Score fail for some clustering results?

**Answer:** Scikit-learn requires:

\[
2\leq\text{Number of distinct clusters}\leq n-1
\]

It cannot calculate the standard score when all observations belong to one cluster or every observation forms its own cluster.

Additional limitations include:

- Distance calculations can be expensive.
- Irregularly shaped clusters may receive misleading scores.
- Feature scaling can affect results.
- DBSCAN noise labels require careful handling. If noise is excluded, report how many observations were excluded.

---

#### 11. Overfitting, Underfitting and Bias-Variance Trade-Off

##### Q70. What is overfitting?

**Answer:** Overfitting occurs when a model learns training-specific details and noise, reducing its ability to generalize.

Example:

- Training accuracy = 99%.
- Validation accuracy = 73%.

**Causes:**

- Excessively complex model.
- Insufficient training data.
- Too many irrelevant features.
- Excessive training.
- Insufficient regularization.

**Solutions:**

- Collect more representative data.
- Apply regularization.
- Reduce model complexity.
- Perform feature selection.
- Use cross-validation.
- Apply early stopping where supported.
- Prune decision trees.

##### Q71. What is underfitting?

**Answer:** Underfitting occurs when a model fails to learn important patterns in the training data.

Example:

- Training accuracy = 62%.
- Validation accuracy = 60%.

**Causes:**

- Model is too simple.
- Insufficient useful features.
- Excessive regularization.
- Insufficient training.

**Solutions:**

- Increase model complexity.
- Add useful features.
- Reduce excessive regularization.
- Train longer when optimization is incomplete.
- Select a more suitable algorithm.

##### Q72. What is the difference between overfitting and underfitting?

| Property | Underfitting | Good fit | Overfitting |
|---|---|---|---|
| Training performance | Poor | Good | Very high |
| Validation performance | Poor | Good | Significantly lower |
| Bias | High | Balanced | Usually low |
| Variance | Usually low | Balanced | High |
| Complexity | Too low | Appropriate | Excessive |

##### Q73. What are bias and variance?

**Answer:**

**Bias** is error caused by overly restrictive assumptions in a model.

- High bias commonly causes underfitting.
- Example — Fitting a straight line to a strongly nonlinear relationship.

**Variance** measures how much model predictions change when the training dataset changes.

- High variance commonly causes overfitting.
- Example — An unrestricted decision tree learning small changes in training data.

##### Q74. What is the bias-variance trade-off?

**Answer:** The bias-variance trade-off is the balance between model simplicity and sensitivity to training data.

For squared prediction error:

\[
Expected\ Error=Bias^2+Variance+Irreducible\ Noise
\]

- Increasing complexity generally reduces bias.
- Increasing complexity can increase variance.
- The objective is to minimize prediction error on unseen data.

##### Q75. Explain bias and variance using KNN.

| K value | Model behavior | Bias | Variance |
|---|---|---|---|
| K = 1 | Highly sensitive to individual points | Low | High |
| Moderate K | Smoother decision boundary | Balanced | Balanced |
| Very large K | Excessive smoothing | High | Low |

The best K should be selected using validation data or cross-validation.

##### Q76. Identify the problem in each model.

| Model | Training accuracy | Validation accuracy |
|---|---:|---:|
| A | 99% | 70% |
| B | 65% | 63% |
| C | 94% | 92% |

**Answer:**

- **Model A:** Likely overfitting.
- **Model B:** Potential underfitting.
- **Model C:** Good generalization if the scores meet the application requirements and exceed the baseline.

---

#### 12. Regularization

##### Q77. What is regularization?

**Answer:** Regularization reduces overfitting by adding a penalty for model complexity to the training objective.

\[
Total\ Loss=Original\ Loss+Regularization\ Penalty
\]

It discourages unnecessarily large model coefficients.

##### Q78. What is L1 regularization?

**Answer:** L1 regularization adds the sum of absolute coefficient values to the loss.

\[
Loss=MSE+\lambda\sum_{j=1}^{p}|w_j|
\]

It is used in Lasso Regression.

**Advantages:**

- Can reduce some coefficients exactly to zero.
- Performs automatic feature selection.
- Useful when many features are irrelevant.

##### Q79. What is L2 regularization?

**Answer:** L2 regularization adds the sum of squared coefficients to the loss.

\[
Loss=MSE+\lambda\sum_{j=1}^{p}w_j^2
\]

It is used in Ridge Regression.

**Advantages:**

- Shrinks large coefficients.
- Reduces variance.
- Useful when input features are correlated.
- Usually retains all features.

##### Q80. What is Elastic Net regularization?

**Answer:** Elastic Net combines L1 and L2 regularization.

\[
Loss=MSE+\lambda_1\sum|w_j|
+\lambda_2\sum w_j^2
\]

It combines feature selection with coefficient shrinkage.

##### Q81. Compare L1, L2 and Elastic Net.

| Property | L1 | L2 | Elastic Net |
|---|---|---|---|
| Algorithm | Lasso | Ridge | Elastic Net |
| Penalty | Absolute weights | Squared weights | Both |
| Feature selection | Yes | Usually no | Yes |
| Zero coefficients | Possible | Uncommon | Possible |
| Correlated features | May select one | Shrinks coefficients together | Can retain groups |

##### Q82. Calculate the L1 and L2 penalties for weights [2, -3, 4] and λ = 0.1.

**Answer:**

L1 penalty:

\[
0.1(|2|+|-3|+|4|)
\]

\[
=0.1(9)=\boxed{0.9}
\]

L2 penalty:

\[
0.1(2^2+(-3)^2+4^2)
\]

\[
=0.1(4+9+16)
\]

\[
=0.1(29)=\boxed{2.9}
\]

##### Q83. What happens when regularization strength increases?

**Answer:**

- Model coefficients generally become smaller.
- Model flexibility decreases.
- Variance generally decreases.
- Bias may increase.
- Excessive regularization can cause underfitting.

**Important Scikit-learn parameter difference:**

| Algorithm | Parameter | Stronger regularization |
|---|---|---|
| Ridge | `alpha` | Higher alpha |
| Lasso | `alpha` | Higher alpha |
| Logistic Regression | `C` | Lower C |
| SVM | `C` | Lower C |

```python
from sklearn.linear_model import Ridge, Lasso, ElasticNet

ridge = Ridge(alpha=1.0)
lasso = Lasso(alpha=0.1)
elastic = ElasticNet(alpha=0.1, l1_ratio=0.5)
```

---

#### 13. Cross-Validation

##### Q84. What is cross-validation?

**Answer:** Cross-validation evaluates a model using multiple training and validation splits.

It provides a more reliable estimate of model performance than relying on a single validation split.

##### Q85. Explain K-Fold Cross-Validation.

**Answer:**

1. Divide the dataset into K approximately equal folds.
2. Use K−1 folds for training.
3. Use the remaining fold for validation.
4. Repeat until every fold has been used for validation.
5. Calculate the average validation score.

For 5-fold cross-validation:

| Iteration | Fold 1 | Fold 2 | Fold 3 | Fold 4 | Fold 5 |
|---|---|---|---|---|---|
| 1 | Validation | Train | Train | Train | Train |
| 2 | Train | Validation | Train | Train | Train |
| 3 | Train | Train | Validation | Train | Train |
| 4 | Train | Train | Train | Validation | Train |
| 5 | Train | Train | Train | Train | Validation |

##### Q86. A model produces 5-fold accuracy scores of 90%, 92%, 88%, 94% and 91%. Calculate the mean accuracy.

**Answer:**

\[
Mean=\frac{90+92+88+94+91}{5}
\]

\[
=\frac{455}{5}
\]

\[
\boxed{Mean\ Accuracy=91\%}
\]

The population standard deviation of these fold scores is 2 percentage points.

##### Q87. What is Stratified K-Fold Cross-Validation?

**Answer:** Stratified K-Fold preserves approximately the same class proportions in every fold.

Suppose a dataset contains:

- 900 negative observations.
- 100 positive observations.

Using 5-fold stratified cross-validation, each validation fold contains approximately:

- 180 negative observations.
- 20 positive observations.

It is particularly useful for imbalanced classification problems.

##### Q88. What is the difference between KFold and StratifiedKFold?

| KFold | StratifiedKFold |
|---|---|
| Splits observations into folds | Splits while preserving class proportions |
| Common for regression | Common for classification |
| Class proportions may vary | Maintains approximate class proportions |
| May create folds missing rare classes | Reduces that risk when enough examples exist |

##### Q89. What are other types of cross-validation?

| Method | Working | Application |
|---|---|---|
| K-Fold | K separate validation folds | General evaluation |
| Stratified K-Fold | Preserves class proportions | Classification |
| Leave-One-Out | One observation for validation each time | Very small datasets |
| Group K-Fold | Keeps related groups together | Patient, employee or device data |
| TimeSeriesSplit | Trains on earlier observations and validates on later ones | Time-series forecasting |
| Nested CV | Inner tuning and outer evaluation | Comparing tuned models |

##### Q90. How would you apply cross-validation to a face recognition project?

**Answer:** I would prevent closely related images from appearing in both training and validation data.

For example, randomly splitting consecutive video frames can produce unrealistically high performance because adjacent frames are extremely similar.

Depending on the objective:

- For recognizing registered employees, separate capture sessions or videos.
- For evaluating generalization to unseen identities, separate people using group-based splitting.
- For real-world evaluation, include different lighting, camera angles and image quality.

##### Q91. Write a Python program for 5-fold stratified cross-validation.

**Answer:**

```python
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.model_selection import StratifiedKFold
from sklearn.model_selection import cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression

X, y = load_wine(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

scores = cross_val_score(
    model,
    X_train,
    y_train,
    cv=cv,
    scoring="f1_macro"
)

print("Mean:", round(scores.mean(), 4))
print("Standard deviation:", round(scores.std(), 4))
```

**Output:**

```text
Mean: 0.9796
Standard deviation: 0.0273
```

**Explanation:**

- `n_splits=5` creates five folds.
- `shuffle=True` shuffles observations before constructing folds.
- `scoring="f1_macro"` evaluates macro F1-score.
- `cross_val_score()` returns one validation score per fold.
- The scaler learns separately inside each training fold.

**Training complexity:** Approximately five model fits.

---

#### 14. Hyperparameter Tuning and Optimization

##### Q92. What is the difference between parameters and hyperparameters?

| Parameters | Hyperparameters |
|---|---|
| Learned during training | Configured before a particular training run |
| Updated by the learning algorithm | Selected manually or through tuning |
| Coefficients and intercept | Learning rate, K, maximum depth |

Examples:

| Algorithm | Hyperparameters |
|---|---|
| KNN | `n_neighbors`, `weights` |
| Decision Tree | `max_depth`, `min_samples_split` |
| Random Forest | `n_estimators`, `max_depth` |
| SVM | `C`, `kernel`, `gamma` |
| Logistic Regression | `C`, `max_iter` |
| K-Means | `n_clusters`, `n_init` |

##### Q93. What is hyperparameter tuning?

**Answer:** Hyperparameter tuning is the process of finding suitable hyperparameter values to improve validation performance.

Common methods include:

- Manual search.
- Grid search.
- Randomized search.
- Bayesian optimization.

##### Q94. What is GridSearchCV?

**Answer:** `GridSearchCV` evaluates every specified combination of hyperparameter values using cross-validation.

Example:

```python
parameters = {
    "n_neighbors": [3, 5, 7],
    "weights": ["uniform", "distance"]
}
```

Total combinations:

\[
3\times2=6
\]

With 5-fold cross-validation:

\[
6\times5=30
\]

GridSearchCV performs 30 validation-related fits and, by default, one additional fit using the best configuration on the full training set.

##### Q95. What is RandomizedSearchCV?

**Answer:** `RandomizedSearchCV` evaluates a specified number of randomly sampled hyperparameter combinations.

It is useful when:

- The search space is large.
- Training is expensive.
- Hyperparameters have continuous values.
- Testing every combination is impractical.

##### Q96. Compare GridSearchCV and RandomizedSearchCV.

| GridSearchCV | RandomizedSearchCV |
|---|---|
| Evaluates every specified combination | Evaluates sampled combinations |
| Suitable for small search spaces | Suitable for large search spaces |
| Can be computationally expensive | Allows a fixed search budget |
| Uses a parameter grid | Uses parameter values or distributions |
| Finds best evaluated grid configuration | Finds best sampled configuration |

##### Q97. A Random Forest has three values for n_estimators, four values for max_depth and two values for min_samples_split. How many models are trained using 5-fold GridSearchCV?

**Answer:**

Number of combinations:

\[
3\times4\times2=24
\]

Cross-validation fits:

\[
24\times5=120
\]

With default final refitting:

\[
\boxed{121\text{ model fits}}
\]

##### Q98. What are the important attributes of GridSearchCV?

| Attribute | Purpose |
|---|---|
| `best_params_` | Best hyperparameter combination |
| `best_score_` | Best mean cross-validation score |
| `best_estimator_` | Fitted model using selected hyperparameters when refitting is enabled |
| `cv_results_` | Detailed search results |
| `best_index_` | Index of the selected configuration |

##### Q99. Why do Scikit-learn scoring names sometimes start with `neg_`?

**Answer:** Scikit-learn's model-selection scoring system generally treats higher scores as better.

Error metrics such as MSE should be minimized. Scikit-learn converts them into negative scores.

```python
scoring = "neg_mean_squared_error"
```

Suppose:

- Model A score = −20.
- Model B score = −50.

Model A is better because its MSE is 20.

To obtain the ordinary MSE:

```python
mse = -scores.mean()
```

---

#### 15. Baseline Models and Data Leakage

##### Q100. What is a baseline model?

**Answer:** A baseline model is a simple reference model used to determine whether a more advanced model provides meaningful improvement.

Examples:

- Predict the most frequent class.
- Predict the average target value.
- Predict the median target value.
- Use a simple rule-based prediction.

Scikit-learn provides:

```python
from sklearn.dummy import DummyClassifier
from sklearn.dummy import DummyRegressor

classifier = DummyClassifier(
    strategy="most_frequent"
)

regressor = DummyRegressor(
    strategy="mean"
)
```

For minimizing absolute error, predicting the training median is a useful baseline.

##### Q101. A machine learning model achieves 95% accuracy. Is it a good model?

**Answer:** We need to compare it with the baseline and inspect individual class performance.

Suppose:

- Majority-class baseline = 97%.
- Machine learning model = 95%.

The model has lower overall accuracy than the baseline. It might still be useful if it substantially improves minority-class detection.

##### Q102. What is data leakage?

**Answer:** Data leakage occurs when information unavailable during real-world prediction influences model training or selection.

It produces unrealistically high evaluation scores.

Common examples include:

- Scaling the complete dataset before splitting.
- Imputing missing values using the full dataset.
- Performing feature selection before cross-validation.
- Using future information in forecasting.
- Including a feature derived from the target.
- Allowing duplicate observations across train and test sets.
- Repeatedly selecting hyperparameters using test results.

##### Q103. Why is scaling before train-test splitting incorrect?

**Answer:** The scaler calculates statistical information such as mean and standard deviation.

If it learns from the full dataset, information from testing observations influences the training transformation.

**Incorrect code:**

```python
X = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2
)
```

**Correct working code:**

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = load_iris(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

print(X_train.shape)
print(X_test.shape)
```

**Output:**

```text
(120, 4)
(30, 4)
```

##### Q104. How can we prevent data leakage?

**Answer:**

- Split data before fitting preprocessing operations.
- Fit imputers, encoders and scalers using training data.
- Use `Pipeline` for preprocessing and training.
- Perform feature selection inside cross-validation.
- Apply resampling only to training folds.
- Separate related observations using group-based splitting.
- Preserve chronological order for time-series data.
- Keep the final test dataset separate from model selection.

---

### 16. Scikit-learn Fundamentals

##### Q105. What is Scikit-learn?

**Answer:** Scikit-learn is an open-source Python machine learning library providing tools for:

- Classification.
- Regression.
- Clustering.
- Data preprocessing.
- Feature selection.
- Model evaluation.
- Cross-validation.
- Hyperparameter tuning.

Its import name is `sklearn`.

##### Q106. What is an estimator?

**Answer:** An estimator is an object that learns information from data using the `fit()` method.

Examples include:

```python
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import StandardScaler

model1 = LinearRegression()
model2 = DecisionTreeClassifier()
scaler = StandardScaler()
```

All three are estimators because they learn information during fitting.

##### Q107. What is a transformer?

**Answer:** A transformer is an estimator that modifies input data using the `transform()` method.

Examples:

- `StandardScaler`
- `MinMaxScaler`
- `SimpleImputer`
- `OneHotEncoder`
- `PCA`

##### Q108. What is the difference between an estimator, transformer and predictor?

| Object | Main purpose | Important methods |
|---|---|---|
| Estimator | Learn from data | `fit()` |
| Transformer | Transform input features | `fit()`, `transform()` |
| Predictor | Predict output values | `fit()`, `predict()` |

A transformer or predictor is generally also an estimator.

##### Q109. What are the important built-in datasets in Scikit-learn?

| Dataset | Samples | Features | Task |
|---|---:|---:|---|
| Iris | 150 | 4 | Multiclass classification |
| Wine | 178 | 13 | Multiclass classification |
| Digits | 1,797 | 64 | Digit classification |
| Breast Cancer | 569 | 30 | Binary classification |
| Diabetes | 442 | 10 | Regression |

```python
from sklearn.datasets import load_iris

data = load_iris()

print(data.data.shape)
print(data.target.shape)
print(data.target_names)
```

**Output:**

```text
(150, 4)
(150,)
['setosa' 'versicolor' 'virginica']
```

##### Q110. What are X and y in machine learning?

**Answer:**

- `X` contains input features.
- `y` contains target values.

Example:

| Hours studied | Attendance | Result |
|---:|---:|---:|
| 2 | 65 | 0 |
| 5 | 80 | 1 |
| 8 | 95 | 1 |

```python
X = [[2, 65],
     [5, 80],
     [8, 95]]

y = [0, 1, 1]
```

For a Pandas DataFrame:

```python
X = df.drop(columns=["result"])
y = df["result"]
```

For built-in datasets:

```python
from sklearn.datasets import load_iris

X, y = load_iris(return_X_y=True)
```

##### Q111. Why is X normally two-dimensional and y one-dimensional?

**Answer:**

A feature matrix requires rows and columns.

\[
X.shape=(n\_samples,n\_features)
\]

A single target variable requires one value per observation.

\[
y.shape=(n\_samples,)
\]

Example:

```python
import numpy as np

X = np.array([[10], [20], [30]])
y = np.array([0, 1, 1])

print(X.shape)
print(y.shape)
```

**Output:**

```text
(3, 1)
(3,)
```

##### Q112. Explain `train_test_split()` and its parameters.

**Answer:**

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    shuffle=True,
    stratify=y
)
```

| Parameter | Meaning |
|---|---|
| `X` | Input features |
| `y` | Target labels |
| `test_size=0.2` | 20% testing data |
| `train_size` | Training proportion or count |
| `random_state=42` | Reproducible random split |
| `shuffle=True` | Shuffle before splitting |
| `stratify=y` | Preserve class proportions |

**Return order:**

1. `X_train`
2. `X_test`
3. `y_train`
4. `y_test`

##### Q113. Why is random_state commonly set to 42?

**Answer:** `random_state` controls the random number sequence.

Using the same integer generally produces reproducible results under the same setup.

The number 42 has no special machine learning advantage. Other fixed integers can also be used.

##### Q114. Explain `fit()`, `transform()` and `fit_transform()`.

| Method | Purpose | Example |
|---|---|---|
| `fit()` | Learns information from data | Calculate mean and standard deviation |
| `transform()` | Applies learned information | Scale new observations |
| `fit_transform()` | Learns and transforms | Scale training observations |

```python
from sklearn.preprocessing import StandardScaler

X_train = [[10], [20], [30]]
X_test = [[40]]

scaler = StandardScaler()

train_scaled = scaler.fit_transform(X_train)
test_scaled = scaler.transform(X_test)

print(train_scaled.round(3))
print(test_scaled.round(3))
```

**Output:**

```text
[[-1.225]
 [ 0.   ]
 [ 1.225]]

[[2.449]]
```

The test observation is transformed using the training mean and standard deviation.

##### Q115. Explain `predict()`, `predict_proba()` and `score()`.

| Method | Returns |
|---|---|
| `predict(X)` | Predicted class labels or numerical values |
| `predict_proba(X)` | Estimated probability for each class, when supported |
| `score(X, y)` | Estimator's default evaluation score |

For many classifiers:

```python
model.score(X_test, y_test)
```

Returns accuracy.

For many regressors:

```python
model.score(X_test, y_test)
```

Returns R².

For K-Means, `score()` returns negative inertia.

##### Q116. What is the meaning of `predict_proba(X_test)[:, 1]`?

**Answer:** Consider the probability matrix:

```text
[[0.80, 0.20],
 [0.30, 0.70],
 [0.10, 0.90]]
```

If `model.classes_` is `[0, 1]`:

- First column contains probabilities for class 0.
- Second column contains probabilities for class 1.

```python
import numpy as np

probabilities = np.array([
    [0.80, 0.20],
    [0.30, 0.70],
    [0.10, 0.90]
])

print(probabilities[:, 1])
```

**Output:**

```text
[0.2 0.7 0.9]
```

Always check `model.classes_` before choosing a probability column.

##### Q117. What are important preprocessing transformers?

| Transformer | Purpose |
|---|---|
| `StandardScaler` | Standardize features |
| `MinMaxScaler` | Scale features to a specified range |
| `RobustScaler` | Scale using median and interquartile range |
| `SimpleImputer` | Replace missing values |
| `OneHotEncoder` | Encode nominal categories |
| `OrdinalEncoder` | Encode categorical features as integers |
| `LabelEncoder` | Encode target labels |
| `PolynomialFeatures` | Create polynomial and interaction features |
| `PCA` | Reduce feature dimensions |

##### Q118. Which machine learning algorithms require feature scaling?

| Algorithm | Scaling importance |
|---|---|
| KNN | Very important |
| K-Means | Very important |
| SVM | Very important |
| Logistic Regression | Generally recommended |
| Regularized Linear Regression | Important |
| PCA | Important when feature scales differ |
| Decision Tree | Usually unnecessary |
| Random Forest | Usually unnecessary |

Distance-based algorithms are particularly sensitive to feature magnitude.

---

#### 17. Pipeline and ColumnTransformer

##### Q119. What is a Pipeline in Scikit-learn?

**Answer:** A Pipeline combines multiple preprocessing steps and a final estimator into one object.

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression())
])
```

When `model.fit()` is called:

1. The scaler learns from training features.
2. The scaler transforms the training features.
3. Logistic Regression learns from the transformed features.

When `model.predict()` is called:

1. The existing scaler transforms new features.
2. The trained classifier generates predictions.

##### Q120. What are the advantages of Pipeline?

**Answer:**

- Reduces preprocessing data leakage.
- Combines preprocessing and training.
- Ensures consistent transformations.
- Simplifies cross-validation.
- Supports hyperparameter tuning.
- Allows saving preprocessing and model together.
- Reduces deployment errors.

##### Q121. What is the difference between Pipeline and make_pipeline?

**Answer:**

`Pipeline` requires manually assigned step names.

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

model = Pipeline([
    ("scale", StandardScaler()),
    ("lr", LogisticRegression())
])
```

`make_pipeline()` automatically creates step names.

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

model = make_pipeline(
    StandardScaler(),
    LogisticRegression()
)
```

Manual names are convenient during hyperparameter tuning.

##### Q122. What is ColumnTransformer?

**Answer:** `ColumnTransformer` applies different preprocessing techniques to different columns.

Suppose a dataset contains:

| Age | Salary | City |
|---:|---:|---|
| 22 | 25000 | Vadodara |
| 25 | 35000 | Surat |
| 28 | 45000 | Ahmedabad |

- Age and Salary require numerical preprocessing.
- City requires categorical encoding.

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import OneHotEncoder

preprocessor = ColumnTransformer([
    ("numeric", StandardScaler(), ["Age", "Salary"]),
    ("category", OneHotEncoder(
        handle_unknown="ignore"
    ), ["City"])
])
```

##### Q123. What is the difference between Pipeline and ColumnTransformer?

| Pipeline | ColumnTransformer |
|---|---|
| Applies operations sequentially | Applies operations to selected columns |
| Output of one step enters the next | Combines separately transformed columns |
| Useful for complete model workflow | Useful for mixed data types |

They are commonly used together.

---

### 18. Complete Scikit-learn Programming Questions

##### Q124. How can I run all the verified Scikit-learn programs?

**Answer:** The following Python file contains all 13 requested programs, an additional RandomizedSearchCV implementation and optional ROC and precision-recall plotting.

**[Phase5_Scikit_Learn.py](files/Phase5_Scikit_Learn.py)**

Install the required libraries:

```bash
python -m pip install numpy pandas scipy scikit-learn joblib matplotlib
```

Run every program:

```bash
python Phase5_Scikit_Learn.py
```

Run only the KNN program:

```bash
python Phase5_Scikit_Learn.py --only 4
```

Display evaluation graphs:

```bash
python Phase5_Scikit_Learn.py --only 10 --plots
```

Save the complete trained pipeline to a new file:

```bash
python Phase5_Scikit_Learn.py --only 13 --save model.joblib
```

All 14 examples were executed successfully using Scikit-learn 1.8.0. The following results come from these practice experiments. Some outputs can vary across library versions.

---

#### Program 1 — Linear Regression

##### Q125. Write a Python program to implement Linear Regression and calculate MAE, MSE, RMSE and R².

**Answer:**

**Approach:**

1. Load the Diabetes dataset.
2. Separate features and target.
3. Split the dataset.
4. Train Linear Regression.
5. Predict test values.
6. Calculate regression metrics.

```python
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

X, y = load_diabetes(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()

model.fit(X_train, y_train)

pred = model.predict(X_test)

mae = mean_absolute_error(y_test, pred)
mse = mean_squared_error(y_test, pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, pred)

print("MAE:", round(mae, 3))
print("MSE:", round(mse, 3))
print("RMSE:", round(rmse, 3))
print("R2:", round(r2, 4))
```

**Input:** Diabetes dataset containing 442 observations and 10 features.

**Output:**

```text
MAE: 42.794
MSE: 2900.194
RMSE: 53.853
R2: 0.4526
```

**Explanation:**

- `LinearRegression()` creates an ordinary least-squares regression model.
- `fit()` learns coefficients and intercept.
- `predict()` returns continuous numerical predictions.
- R² indicates approximately 45.26% of the evaluated target variation is explained.

Important attributes:

```python
print(model.coef_)
print(model.intercept_)
```

**Approximate dense training complexity:** \(O(nd^2)\) when \(n\geq d\), where \(n\) is sample count and \(d\) is feature count.

---

#### Program 2 — Logistic Regression

##### Q126. Write a Python program to implement Logistic Regression for binary classification.

**Answer:**

**Approach:** Standardize numerical features, train Logistic Regression and evaluate classification performance.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import recall_score, roc_auc_score

X, y = load_breast_cancer(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)

model.fit(X_train, y_train)

pred = model.predict(X_test)
prob = model.predict_proba(X_test)[:, 0]

print(confusion_matrix(y_test, pred))

print("Accuracy:",
      round(accuracy_score(y_test, pred), 4))

print("Recall:",
      round(recall_score(y_test, pred, pos_label=0), 4))

print("AUC:",
      round(roc_auc_score(y_test == 0, prob), 4))
```

**Input:** Educational Breast Cancer dataset containing 569 observations and 30 features.

**Output:**

```text
[[41  1]
 [ 1 71]]

Accuracy: 0.9825
Recall: 0.9762
AUC: 0.9954
```

**Explanation:**

- `StandardScaler()` standardizes input features.
- `max_iter=1000` allows up to 1,000 optimization iterations.
- The dataset labels malignant observations as class 0 and benign observations as class 1.
- `pos_label=0` calculates recall for the selected class.
- Probability column 0 is used consistently for its ROC-AUC.

---

#### Program 3 — Decision Tree Classification

##### Q127. Write a Python program to classify Iris flowers using a Decision Tree.

**Answer:**

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix

X, y = load_iris(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = DecisionTreeClassifier(
    max_depth=3,
    random_state=42
)

model.fit(X_train, y_train)

pred = model.predict(X_test)

print("Accuracy:",
      round(accuracy_score(y_test, pred), 4))

print(confusion_matrix(y_test, pred))
```

**Input:** Iris dataset containing 150 observations, four features and three classes.

**Output:**

```text
Accuracy: 0.9667

[[10  0  0]
 [ 0  9  1]
 [ 0  0 10]]
```

**Explanation:**

- `max_depth=3` restricts tree complexity.
- The model correctly classifies 29 out of 30 observations.
- One class 1 observation is incorrectly classified as class 2.
- Feature scaling is generally unnecessary for decision trees.

**Prediction complexity:** \(O(h)\) per observation, where \(h\) is tree depth.

---

#### Program 4 — KNN Classification

##### Q128. Write a Python program to recognize handwritten digits using KNN.

**Answer:**

**Approach:** Represent each digit as 64 pixel features and classify it using its three nearest training observations.

```python
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import f1_score

X, y = load_digits(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = KNeighborsClassifier(n_neighbors=3)

model.fit(X_train, y_train)

pred = model.predict(X_test)

print("Training shape:", X_train.shape)
print("Testing shape:", X_test.shape)

print("Accuracy:",
      round(accuracy_score(y_test, pred), 4))

print("F1:",
      round(f1_score(y_test, pred, average="macro"), 4))

print("Prediction:", model.predict(X_test[:1]))
print("Actual:", y_test[0])
```

**Output:**

```text
Training shape: (1437, 64)
Testing shape: (360, 64)
Accuracy: 0.9861
F1: 0.9859
Prediction: [5]
Actual: 5
```

**Explanation:**

- Every digit is represented by an 8 × 8 image.
- \(8\times8=64\) input features.
- `n_neighbors=3` considers three nearest observations.
- The model correctly classifies 355 out of 360 digits.
- All pixels share the same intensity scale, so this short implementation uses the original values.

**Complexity for brute-force KNN:**

- Training storage — \(O(nd)\).
- Distance calculations per prediction — \(O(nd)\).
- Neighbor selection adds implementation-dependent cost.

---

#### Program 5 — K-Means Clustering

##### Q129. Write a Python program to perform K-Means clustering and evaluate cluster quality.

**Answer:**

```python
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.metrics import davies_bouldin_score
from sklearn.metrics import calinski_harabasz_score
from sklearn.metrics import adjusted_rand_score

X = [[1], [3], [7], [9]]

model = KMeans(
    n_clusters=2,
    n_init=10,
    random_state=42
)

labels = model.fit_predict(X)

print("Labels:", labels)
print("Centers:", model.cluster_centers_.ravel())
print("Inertia:", model.inertia_)

print("Silhouette:",
      round(silhouette_score(X, labels), 4))

print("DB Index:",
      round(davies_bouldin_score(X, labels), 4))

print("CH Index:",
      calinski_harabasz_score(X, labels))

print("ARI:",
      adjusted_rand_score([1, 1, 0, 0], labels))
```

**Output:**

```text
Labels: [0 0 1 1]
Centers: [2. 8.]
Inertia: 4.0
Silhouette: 0.6571
DB Index: 0.3333
CH Index: 18.0
ARI: 1.0
```

**Explanation:**

- `n_clusters=2` creates two groups.
- `n_init=10` tries ten initializations.
- `fit_predict()` trains and returns cluster assignments.
- `cluster_centers_` stores final centroids.
- `inertia_` stores within-cluster squared distances.

Cluster numbers can be exchanged without changing the grouping.

**Time complexity:** Approximately \(O(rnKdi)\).

Where \(r\) is the number of initializations, \(K\) is the cluster count and \(i\) is the number of iterations per run.

---

#### Program 6 — Naive Bayes Classification

##### Q130. Write a Python program to classify the Wine dataset using Gaussian Naive Bayes.

**Answer:**

```python
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, f1_score

X, y = load_wine(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = GaussianNB()

model.fit(X_train, y_train)

pred = model.predict(X_test)

print("Accuracy:",
      round(accuracy_score(y_test, pred), 4))

print("Macro F1:",
      round(f1_score(y_test, pred, average="macro"), 4))
```

**Output:**

```text
Accuracy: 0.9722
Macro F1: 0.9743
```

**Explanation:**

- Gaussian Naive Bayes is suitable for continuous numerical features when class-conditional Gaussian distributions provide a reasonable approximation.
- It calculates class probabilities using Bayes' theorem.
- It assumes conditional independence between features given the class.
- It correctly classifies 35 out of 36 observations.

**Training complexity:** Approximately \(O(nd)\).

---

#### Program 7 — Support Vector Machine

##### Q131. Write a Python program to implement SVM classification using an RBF kernel.

**Answer:**

```python
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, f1_score

X, y = load_wine(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = make_pipeline(
    StandardScaler(),
    SVC(kernel="rbf", C=1)
)

model.fit(X_train, y_train)

pred = model.predict(X_test)

print("Accuracy:",
      round(accuracy_score(y_test, pred), 4))

print("Macro F1:",
      round(f1_score(y_test, pred, average="macro"), 4))
```

**Output:**

```text
Accuracy: 0.9722
Macro F1: 0.971
```

**Explanation:**

- `kernel="rbf"` allows nonlinear decision boundaries.
- `C=1` controls the penalty for classification errors.
- `StandardScaler()` prevents large-magnitude features from dominating.
- The model correctly classifies 35 out of 36 observations.

Kernel SVM training can become computationally expensive as the number of observations increases.

---

#### Program 8 — Random Forest Classification

##### Q132. Write a Python program to implement Random Forest classification.

**Answer:**

```python
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score

X, y = load_digits(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

pred = model.predict(X_test)

print("Accuracy:",
      round(accuracy_score(y_test, pred), 4))

print("Macro F1:",
      round(f1_score(y_test, pred, average="macro"), 4))
```

**Output:**

```text
Accuracy: 0.9611
Macro F1: 0.9607
```

**Explanation:**

- `n_estimators=100` creates 100 decision trees.
- Trees are trained using randomized samples and feature selection.
- The classifier combines class probability estimates from individual trees.
- It correctly classifies 346 out of 360 digits.
- Combining multiple trees generally reduces variance.

**Prediction complexity:** Approximately \(O(Th)\), where \(T\) is the number of trees and \(h\) is average tree depth.

---

#### Program 9 — Missing Values and Categorical Encoding

##### Q133. Write a Python program to handle missing numerical and categorical values and perform One-Hot Encoding.

**Answer:**

**Approach:**

- Replace missing ages with the training median.
- Replace missing cities with the most frequent training category.
- Convert cities into binary columns.
- Handle previously unseen cities.

```python
import numpy as np
import pandas as pd

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline

train = pd.DataFrame({
    "age": [20, 30, np.nan, 40],
    "city": ["A", "B", "A", np.nan]
})

test = pd.DataFrame({
    "age": [np.nan, 50],
    "city": ["B", "C"]
})

categorical = make_pipeline(
    SimpleImputer(strategy="most_frequent"),
    OneHotEncoder(
        handle_unknown="ignore",
        sparse_output=False
    )
)

preprocessor = ColumnTransformer([
    ("num", SimpleImputer(strategy="median"), ["age"]),
    ("cat", categorical, ["city"])
])

train_processed = preprocessor.fit_transform(train)

test_processed = preprocessor.transform(test)

print(train_processed)
print(test_processed)
```

**Output:**

```text
[[20.  1.  0.]
 [30.  0.  1.]
 [30.  1.  0.]
 [40.  1.  0.]]

[[30.  0.  1.]
 [50.  0.  0.]]
```

**Explanation:**

- Training median age = 30.
- Most frequent city = A.
- City A becomes `[1, 0]`.
- City B becomes `[0, 1]`.
- Unseen city C becomes `[0, 0]`.
- `handle_unknown="ignore"` prevents an unknown-category error.

---

#### Program 10 — Classification Metrics and Confusion Matrix

##### Q134. Write a Python program to calculate accuracy, precision, recall, F1-score, specificity and confusion matrix.

**Answer:**

```python
from sklearn.metrics import accuracy_score
from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import f1_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report

actual = [0] * 60 + [1] * 40

predicted = (
    [0] * 50 +
    [1] * 10 +
    [0] * 5 +
    [1] * 35
)

cm = confusion_matrix(
    actual, predicted, labels=[0, 1]
)

tn, fp, fn, tp = cm.ravel()

specificity = tn / (tn + fp)

print(cm)

print("Accuracy:",
      round(accuracy_score(actual, predicted), 4))

print("Precision:",
      round(precision_score(actual, predicted), 4))

print("Recall:",
      round(recall_score(actual, predicted), 4))

print("F1:",
      round(f1_score(actual, predicted), 4))

print("Specificity:", round(specificity, 4))

print(classification_report(
    actual, predicted,
    digits=3,
    zero_division=0
))
```

**Output:**

```text
[[50 10]
 [ 5 35]]

Accuracy: 0.85
Precision: 0.7778
Recall: 0.875
F1: 0.8235
Specificity: 0.8333
```

```text
              precision    recall  f1-score   support

           0      0.909     0.833     0.870        60
           1      0.778     0.875     0.824        40

    accuracy                          0.850       100
   macro avg      0.843     0.854     0.847       100
weighted avg      0.857     0.850     0.851       100
```

**Important statement:**

```python
tn, fp, fn, tp = cm.ravel()
```

`ravel()` converts the 2D matrix into a one-dimensional array in row-major order.

This unpacking works for a binary confusion matrix with the specified label order.

**Time complexity:** \(O(n)\) for fixed class count.

##### Q135. Write a program to calculate accuracy, precision, recall and F1-score without using Scikit-learn.

**Answer:**

This implementation is particularly useful for written assessments.

```python
actual = [1, 0, 1, 1, 0, 0, 1, 0]
pred =   [1, 0, 1, 0, 0, 1, 1, 0]

tp = tn = fp = fn = 0

for a, p in zip(actual, pred):

    if a == 1 and p == 1:
        tp += 1

    elif a == 0 and p == 0:
        tn += 1

    elif a == 0 and p == 1:
        fp += 1

    else:
        fn += 1

accuracy = (tp + tn) / len(actual)

precision = tp / (tp + fp) if tp + fp else 0

recall = tp / (tp + fn) if tp + fn else 0

denominator = 2 * tp + fp + fn

f1 = 2 * tp / denominator if denominator else 0

print("TP:", tp)
print("TN:", tn)
print("FP:", fp)
print("FN:", fn)

print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print("F1:", f1)
```

**Output:**

```text
TP: 3
TN: 3
FP: 1
FN: 1
Accuracy: 0.75
Precision: 0.75
Recall: 0.75
F1: 0.75
```

**Time complexity:** \(O(n)\).

**Auxiliary space complexity:** \(O(1)\).

---

#### Program 11 — Comparing Multiple Machine Learning Models

##### Q136. Write a Python program to compare Logistic Regression, Decision Tree and KNN and select the best model.

**Answer:**

**Approach:** Compare every model using identical cross-validation folds on training data. Evaluate the selected model on the held-out test set.

```python
from sklearn.datasets import load_wine

from sklearn.model_selection import train_test_split
from sklearn.model_selection import StratifiedKFold
from sklearn.model_selection import cross_val_score

from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier

from sklearn.metrics import f1_score

X, y = load_wine(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

models = {
    "Baseline": DummyClassifier(
        strategy="most_frequent"
    ),

    "Logistic": make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000)
    ),

    "Tree": DecisionTreeClassifier(
        max_depth=3,
        random_state=42
    ),

    "KNN": make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=5)
    )
}

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

results = {}

for name, model in models.items():

    scores = cross_val_score(
        model,
        X_train,
        y_train,
        cv=cv,
        scoring="f1_macro"
    )

    results[name] = scores.mean()

    print(name,
          round(scores.mean(), 4),
          round(scores.std(), 4))

best_name = max(results, key=results.get)

best_model = models[best_name]

best_model.fit(X_train, y_train)

pred = best_model.predict(X_test)

print("Best model:", best_name)

print("Test F1:",
      round(f1_score(y_test, pred, average="macro"), 4))
```

**Output:**

| Model | Mean CV Macro F1 | Standard deviation |
|---|---:|---:|
| Baseline | 0.1909 | 0.0035 |
| Logistic Regression | 0.9796 | 0.0273 |
| Decision Tree | 0.8987 | 0.0556 |
| KNN | 0.9512 | 0.0365 |

```text
Best model: Logistic
Test F1: 0.971
```

**Explanation:**

Logistic Regression achieved the highest mean cross-validation macro F1 in this experiment.

The selected model was then trained on the complete training portion and evaluated on the test portion.

---

#### Program 12 — GridSearchCV

##### Q137. Write a Python program to find the best K value for KNN using GridSearchCV.

**Answer:**

```python
from sklearn.datasets import load_digits

from sklearn.model_selection import train_test_split
from sklearn.model_selection import GridSearchCV
from sklearn.model_selection import StratifiedKFold

from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

X, y = load_digits(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = Pipeline([
    ("scale", "passthrough"),
    ("knn", KNeighborsClassifier())
])

parameters = {
    "scale": ["passthrough", StandardScaler()],
    "knn__n_neighbors": [1, 3, 5],
    "knn__weights": ["uniform", "distance"]
}

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

grid = GridSearchCV(
    model,
    parameters,
    cv=cv,
    scoring="accuracy"
)

grid.fit(X_train, y_train)

print("Best parameters:", grid.best_params_)

print("CV accuracy:",
      round(grid.best_score_, 4))

print("Test accuracy:",
      round(grid.score(X_test, y_test), 4))
```

**Output:**

```text
Best parameters:
{
    'knn__n_neighbors': 5,
    'knn__weights': 'uniform',
    'scale': 'passthrough'
}

CV accuracy: 0.9875
Test accuracy: 0.9833
```

**Explanation:**

- `passthrough` skips the scaling step.
- `knn__n_neighbors` accesses the KNN step's parameter.
- `uniform` gives equal importance to neighbors.
- `distance` gives greater importance to closer neighbors.
- The selected configuration uses K = 5.

Total configurations:

\[
2\times3\times2=12
\]

Total cross-validation fits:

\[
12\times5=60
\]

Including final refitting:

\[
\boxed{61\text{ fits}}
\]

##### Q138. Why are double underscores used in GridSearchCV?

**Answer:** Double underscores access parameters belonging to individual Pipeline steps.

Example:

```python
Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", KNeighborsClassifier())
])
```

To tune K:

```python
parameters = {
    "classifier__n_neighbors": [3, 5, 7]
}
```

- `classifier` is the step name.
- `n_neighbors` is the parameter name.
- `__` connects them.

---

#### Program 13 — Complete Machine Learning Pipeline

##### Q139. Write a complete Python program for preprocessing, training, evaluation, prediction, saving and loading a machine learning model.

**Answer:**

**Problem:** Predict a binary outcome using study hours and learning mode, including missing values and unseen categories.

```python
import numpy as np
import pandas as pd
import joblib

from pathlib import Path
from tempfile import TemporaryDirectory

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix

# 1. Create dataset

X = pd.DataFrame({
    "hours": [
        1, 2, np.nan, 4, 5, 6, 7, 8,
        2.5, 3, 4.5, 5.5, 1.5, 2.2,
        5.2, 6.2, 7.2, 3.2, 4.2, np.nan
    ],

    "mode": ["A", "B", np.nan, "A", "B"] * 4
})

y = [
    0, 0, 0, 0, 1, 1, 1, 1,
    0, 0, 1, 1, 0, 0, 1, 1,
    1, 0, 1, 0
]

# 2. Split dataset

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# 3. Numerical preprocessing

numeric = make_pipeline(
    SimpleImputer(strategy="median"),
    StandardScaler()
)

# 4. Categorical preprocessing

categorical = make_pipeline(
    SimpleImputer(strategy="most_frequent"),

    OneHotEncoder(
        handle_unknown="ignore",
        sparse_output=False
    )
)

# 5. Combine preprocessing

preprocessor = ColumnTransformer([
    ("num", numeric, ["hours"]),
    ("cat", categorical, ["mode"])
])

# 6. Create complete pipeline

model = make_pipeline(
    preprocessor,
    LogisticRegression(max_iter=1000)
)

# 7. Train model

model.fit(X_train, y_train)

# 8. Evaluate model

pred = model.predict(X_test)

print("Accuracy:", model.score(X_test, y_test))

print(confusion_matrix(y_test, pred))

# 9. Predict new observations

new_data = pd.DataFrame({
    "hours": [2, 7],
    "mode": ["C", "A"]
})

probabilities = model.predict_proba(new_data)[:, 1]

print("Probabilities:", probabilities.round(4))

# 10. Save and reload pipeline

with TemporaryDirectory() as directory:

    path = Path(directory) / "model.joblib"

    joblib.dump(model, path)

    loaded_model = joblib.load(path)

    print("Predictions:",
          loaded_model.predict(new_data))
```

**Output:**

```text
Accuracy: 0.8

[[2 1]
 [0 2]]

Probabilities: [0.1783 0.9286]
Predictions: [0 1]
```

**Explanation:**

- Missing numerical values are replaced using the training median.
- Numerical features are standardized.
- Missing categorical values are replaced using the most frequent training category.
- Categorical features are one-hot encoded.
- Logistic Regression learns from transformed features.
- Unseen category C is handled successfully.
- The saved pipeline produces the same class predictions after loading.

The dataset is intentionally small for learning the complete workflow. Its five-observation test result is insufficient for judging real-world predictive reliability.

##### Q140. Why should we save the complete Pipeline instead of saving only the trained model?

**Answer:** The trained model expects features in the same format used during training.

The complete Pipeline preserves:

- Missing-value replacement statistics.
- Scaling mean and standard deviation.
- Learned categories.
- Feature transformations.
- Model parameters.

Saving only the classifier can cause inconsistent preprocessing during prediction.

```python
joblib.dump(model, "model.joblib")

loaded_model = joblib.load("model.joblib")

predictions = loaded_model.predict(new_data)
```

Load only trusted model files because joblib loading can execute code embedded in a malicious file.

---

#### Program 14 — RandomizedSearchCV

##### Q141. Write a Python program to optimize SVM using RandomizedSearchCV.

**Answer:**

```python
from scipy.stats import loguniform

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.model_selection import RandomizedSearchCV
from sklearn.model_selection import StratifiedKFold

from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC

X, y = load_iris(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = Pipeline([
    ("scale", StandardScaler()),
    ("svc", SVC(kernel="rbf"))
])

parameters = {
    "svc__C": loguniform(0.1, 100),
    "svc__gamma": loguniform(0.001, 1)
}

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

search = RandomizedSearchCV(
    model,
    parameters,
    n_iter=8,
    cv=cv,
    scoring="f1_macro",
    random_state=42
)

search.fit(X_train, y_train)

print({
    k: round(float(v), 4)
    for k, v in search.best_params_.items()
})

print("CV F1:", round(search.best_score_, 4))

print("Test F1:",
      round(search.score(X_test, y_test), 4))
```

**Output:**

```text
{'svc__C': 15.703, 'svc__gamma': 0.0625}

CV F1: 0.9663
Test F1: 0.9666
```

**Explanation:**

- `n_iter=8` evaluates eight sampled configurations.
- `loguniform()` samples positive values across different orders of magnitude.
- `C` controls regularization.
- `gamma` controls the influence range of training observations in the RBF kernel.

Total model fits:

\[
8\times5+1=\boxed{41}
\]

---

### 19. Scikit-learn Debugging Questions

##### Q142. Why does Scikit-learn produce an "Expected 2D array, got 1D array instead" error?

**Incorrect code:**

```python
from sklearn.linear_model import LinearRegression

X = [1, 2, 3, 4]
y = [2, 4, 6, 8]

model = LinearRegression()
model.fit(X, y)
```

**Error:**

```text
ValueError: Expected 2D array, got 1D array instead
```

**Cause:** The input features must contain rows and columns.

**Correct code:**

```python
import numpy as np
from sklearn.linear_model import LinearRegression

X = np.array([1, 2, 3, 4]).reshape(-1, 1)
y = [2, 4, 6, 8]

model = LinearRegression()
model.fit(X, y)

print(model.predict([[5]]))
```

**Output:**

```text
[10.]
```

##### Q143. What is the difference between `reshape(-1, 1)` and `reshape(1, -1)`?

```python
import numpy as np

X = np.array([10, 20, 30])

print(X.reshape(-1, 1))
print(X.reshape(1, -1))
```

**Output:**

```text
[[10]
 [20]
 [30]]

[[10 20 30]]
```

| Operation | Meaning |
|---|---|
| `reshape(-1, 1)` | Three observations with one feature |
| `reshape(1, -1)` | One observation with three features |

`-1` allows NumPy to calculate the required dimension automatically.

##### Q144. Why does `model.predict(X_test[0])` produce an error?

**Answer:** `X_test[0]` usually returns a one-dimensional NumPy array.

```python
X_test[0].shape
```

Example output:

```text
(4,)
```

**Correct methods:**

```python
model.predict(X_test[0:1])
```

Or:

```python
model.predict(X_test[0].reshape(1, -1))
```

Both provide a two-dimensional input.

For a Pandas DataFrame:

```python
model.predict(X_test.iloc[[0]])
```

##### Q145. How do you fix the "Input X contains NaN" error?

**Cause:** The selected algorithm cannot directly process missing values.

**Correct code:**

```python
import numpy as np

from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

X = [[1], [2], [np.nan], [4], [5]]
y = [0, 0, 1, 1, 1]

model = make_pipeline(
    SimpleImputer(strategy="median"),
    LogisticRegression()
)

model.fit(X, y)

print(model.predict([[5]]))
```

**Output:**

```text
[1]
```

The imputer replaces missing values before training.

##### Q146. How do you fix "X has 3 features, but model is expecting 4 features"?

**Cause:** The model was trained with four features, but the new observation contains only three.

**Incorrect:**

```python
model.predict([[5.1, 3.5, 1.4]])
```

**Correct working code:**

```python
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier

X, y = load_iris(return_X_y=True)

model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

new_data = [[5.1, 3.5, 1.4, 0.2]]

print(model.predict(new_data))
```

**Output:**

```text
[0]
```

The number, meaning and order of features must match training.

##### Q147. Why does `precision_score()` produce an error for multiclass classification?

**Incorrect code:**

```python
from sklearn.metrics import precision_score

actual = [0, 1, 2]
pred = [0, 1, 1]

print(precision_score(actual, pred))
```

**Error:**

```text
ValueError: Target is multiclass but average='binary'
```

**Cause:** The default averaging method expects binary classification.

**Correct code:**

```python
from sklearn.metrics import precision_score

actual = [0, 1, 2]
pred = [0, 1, 1]

print(precision_score(
    actual,
    pred,
    average="macro",
    zero_division=0
))
```

**Output:**

```text
0.5
```

##### Q148. Why does a NotFittedError occur?

**Incorrect code:**

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()

model.predict([[10]])
```

**Cause:** Prediction is attempted before training.

**Correct code:**

```python
from sklearn.linear_model import LinearRegression

X = [[1], [2], [3]]
y = [2, 4, 6]

model = LinearRegression()

model.fit(X, y)

print(model.predict([[10]]))
```

**Output:**

```text
[20.]
```

##### Q149. Why can Logistic Regression produce a ConvergenceWarning?

**Answer:** The optimization algorithm may fail to reach a satisfactory solution within the allowed iterations.

Possible causes include:

- Features with different scales.
- Insufficient iterations.
- Poorly conditioned input features.

**Correct approach:**

```python
from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

X, y = load_wine(return_X_y=True)

model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)

model.fit(X, y)
```

Scaling and increasing iterations can help. Persistent warnings require checking the data and solver configuration.

##### Q150. What is wrong with using `fit_transform()` on both training and testing data?

**Incorrect code:**

```python
X_train = scaler.fit_transform(X_train)
X_test = scaler.fit_transform(X_test)
```

**Cause:** The second call learns new statistics from the test data, creating inconsistent transformations.

**Correct code:**

```python
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
```

##### Q151. Why can `predict_proba()` fail for SVC?

**Answer:** An ordinary `SVC()` model does not enable probability estimation by default.

For an already trained standard SVC, continuous decision scores can be obtained using:

```python
scores = model.decision_function(X_test)
```

For a binary ROC-AUC calculation:

```python
from sklearn.metrics import roc_auc_score

auc = roc_auc_score(y_test, scores)
```

Decision scores can evaluate ranking without converting them into probabilities.

---

### 20. Output-Prediction Questions

##### Q152. Predict the output.

```python
from sklearn.metrics import confusion_matrix

actual = [1, 0, 1, 0, 1]
pred = [1, 0, 0, 1, 1]

print(confusion_matrix(actual, pred))
```

**Answer:**

```text
[[1 1]
 [1 2]]
```

**Explanation:**

- TN = 1.
- FP = 1.
- FN = 1.
- TP = 2.

##### Q153. Predict the output.

```python
from sklearn.metrics import accuracy_score

actual = [1, 0, 1, 1]
pred = [1, 0, 0, 1]

print(accuracy_score(actual, pred))
```

**Answer:**

```text
0.75
```

Three out of four predictions are correct.

##### Q154. Predict the output.

```python
from sklearn.metrics import precision_score, recall_score

actual = [1, 1, 1, 0]
pred = [1, 0, 1, 0]

print(precision_score(actual, pred))
print(round(recall_score(actual, pred), 2))
```

**Answer:**

```text
1.0
0.67
```

- TP = 2.
- FP = 0.
- FN = 1.

\[
Precision=\frac{2}{2}=1
\]

\[
Recall=\frac{2}{3}=0.6667
\]

##### Q155. Predict the output.

```python
from sklearn.datasets import load_digits

X, y = load_digits(return_X_y=True)

print(X.shape)
print(y.shape)
print(len(set(y)))
```

**Answer:**

```text
(1797, 64)
(1797,)
10
```

There are 1,797 digit images, 64 features per image and ten distinct classes.

##### Q156. Predict the output.

```python
from sklearn.metrics import mean_squared_error

actual = [2, 4, 6]
pred = [1, 4, 8]

print(round(mean_squared_error(actual, pred), 2))
```

**Answer:**

```text
1.67
```

\[
MSE=\frac{(2-1)^2+(4-4)^2+(6-8)^2}{3}
\]

\[
=\frac{1+0+4}{3}=1.6667
\]

##### Q157. Predict the output.

```python
from sklearn.metrics import r2_score

actual = [2, 4, 6]
predicted = [4, 4, 4]

print(r2_score(actual, predicted))
```

**Answer:**

```text
0.0
```

Every prediction equals the actual target mean.

Therefore:

\[
SS_{res}=SS_{tot}
\]

\[
R^2=1-1=0
\]

---

### 21. High-Priority MCQs

##### Q158. Which metric is most directly affected by false positives when TP remains constant?

A. Recall 
B. Precision 
C. Sensitivity 
D. True Positive Rate

**Correct answer: B. Precision**

\[
Precision=\frac{TP}{TP+FP}
\]

Increasing FP decreases precision when TP is positive and fixed.

##### Q159. Which metric is also called sensitivity?

A. Accuracy 
B. Precision 
C. Recall 
D. Specificity

**Correct answer: C. Recall**

Recall, sensitivity and True Positive Rate represent the same metric.

##### Q160. Which metric is the harmonic mean of precision and recall?

A. Accuracy 
B. F1-score 
C. ROC-AUC 
D. Specificity

**Correct answer: B. F1-score**

\[
F1=\frac{2PR}{P+R}
\]

##### Q161. Which evaluation metric is generally useful for highly imbalanced multiclass classification when every class is equally important?

A. Accuracy 
B. Macro F1-score 
C. MSE 
D. R²

**Correct answer: B. Macro F1-score**

Every class contributes equally to the final score.

##### Q162. What is the ROC-AUC of a random-ranking classifier in expectation?

A. 0 
B. 0.25 
C. 0.5 
D. 1

**Correct answer: C. 0.5**

A random ranking has an equal chance of placing either class above the other.

##### Q163. Which regression metric penalizes large errors more heavily through squaring?

A. MAE 
B. MSE 
C. Median absolute error 
D. Accuracy

**Correct answer: B. MSE**

Squaring increases the contribution of large errors.

##### Q164. Which clustering metric should be minimized?

A. Silhouette Score 
B. Adjusted Rand Index 
C. Calinski-Harabasz Index 
D. Davies-Bouldin Index

**Correct answer: D. Davies-Bouldin Index**

Lower values indicate lower cluster similarity relative to separation.

##### Q165. Which regularization technique can produce exactly zero coefficients?

A. L1 
B. L2 only 
C. Standardization 
D. Cross-validation

**Correct answer: A. L1**

L1 regularization encourages sparse coefficients.

##### Q166. Which technique preserves approximate class proportions across folds?

A. KFold 
B. PCA 
C. StratifiedKFold 
D. K-Means

**Correct answer: C. StratifiedKFold**

It distributes observations according to class proportions.

##### Q167. A model has low training error and high validation error. What does this indicate?

A. Underfitting 
B. Overfitting 
C. High bias only 
D. Perfect generalization

**Correct answer: B. Overfitting**

The model performs well on training observations but generalizes poorly.

##### Q168. Which method should be applied to test data after fitting a scaler?

A. `fit()` 
B. `fit_transform()` 
C. `transform()` 
D. `train()`

**Correct answer: C. `transform()`**

Testing data should use the statistics learned from training data.

##### Q169. What does `GridSearchCV.best_score_` return when tuning accuracy?

A. Final test accuracy 
B. Training accuracy 
C. Best mean cross-validation accuracy 
D. Number of correct predictions

**Correct answer: C. Best mean cross-validation accuracy**

The held-out test set is evaluated separately.

##### Q170. Which function combines different preprocessing operations for different columns?

A. `ColumnTransformer` 
B. `GridSearchCV` 
C. `train_test_split` 
D. `classification_report`

**Correct answer: A. `ColumnTransformer`**

It applies specified transformations to selected feature columns.

##### Q171. Which Scikit-learn class provides a simple classification baseline?

A. `RandomForestClassifier` 
B. `DummyClassifier` 
C. `StandardScaler` 
D. `LabelEncoder`

**Correct answer: B. `DummyClassifier`**

It generates predictions using simple strategies such as predicting the majority class.

---

### 22. Important Technical Interview Questions

##### Q172. How would you evaluate a machine learning model from scratch?

**Answer:**

“I would first understand the problem, class distribution and consequences of prediction errors. Then I would create a suitable training and testing split and establish a baseline. I would perform preprocessing through a Pipeline, compare algorithms using cross-validation and tune their hyperparameters. Finally, I would evaluate the selected model on unseen test data using appropriate metrics and analyze incorrect predictions.”

##### Q173. How would you improve a model achieving only 70% accuracy?

**Answer:**

“I would first check whether 70% is better than the baseline. Then I would inspect missing values, incorrect labels, class imbalance and feature quality. I would compare training and validation performance to identify overfitting or underfitting. Based on that analysis, I would improve preprocessing, engineer useful features, compare suitable algorithms and perform hyperparameter tuning.”

##### Q174. How would you evaluate your Advanced Face Recognition System?

**Answer:**

“I would evaluate the system using separate registration and testing images. I would include different lighting conditions, camera angles, facial expressions and unknown users.

For identity classification, I would calculate accuracy, per-person precision, recall and confusion matrices.

For access verification, I would measure false acceptance and false rejection rates. I would select the recognition threshold using validation data and evaluate it on independent test attempts. I would also measure prediction latency because the system needs to work in real time.”

##### Q175. What would you do if your face recognition model recognizes unknown people as registered employees?

**Answer:**

“I would treat this as a false acceptance problem. I would inspect the similarity scores of genuine and impostor attempts, evaluate a stricter acceptance threshold and measure how the change affects both FAR and FRR. I would also examine image quality, registration samples and whether the training data represents different real-world conditions.”

##### Q176. What would you do if a model performs well during testing but poorly after deployment?

**Answer:**

Possible causes include:

- Training and production data distributions differ.
- Production preprocessing differs from training preprocessing.
- Data leakage occurred during evaluation.
- New categories or missing values appear.
- The test dataset was unrepresentative.
- Data or concept drift occurred.
- Input feature order changed.

“I would compare production input distributions with training data, verify the preprocessing pipeline, examine recent labeled predictions and investigate the most common errors before deciding whether retraining is required.”

##### Q177. How do you decide which machine learning model is best?

**Answer:**

“I compare models using the same data splits and evaluation metrics. I consider cross-validation performance, consistency across folds, prediction speed, memory usage, interpretability and the consequences of incorrect predictions. For deployment, I select the model that satisfies the actual application requirements.”

##### Q178. Why should we avoid choosing a model based on test accuracy?

**Answer:**

Repeatedly choosing models using test accuracy indirectly adapts model selection to the test dataset.

Consider the verified Digits experiments from this phase.

| Configuration | Test accuracy | Correct predictions |
|---|---:|---:|
| KNN with K = 3 | 98.61% | 355/360 |
| KNN with K = 5 selected by GridSearchCV | 98.33% | 354/360 |

GridSearchCV selected K = 5 because it achieved the highest mean training-fold validation accuracy of 98.75%.

K = 3 happened to classify one additional test observation correctly.

**Interview-ready answer:**

“I would select K using cross-validation because test performance can fluctuate due to sampling. If I repeatedly change K after examining test accuracy, the test set becomes part of model selection. I would reserve independent test data for the final unbiased evaluation of the selected configuration.”

---

## #11 · User · 12/21/2026, 6:03:28 PM

Start Next Phase

---

## #12 · ChatGPT · 12/21/2026, 6:08:16 PM · gpt-6.3-astra-wm

### Phase 6 — Neural Networks, Deep Learning and CNN

#### 1. Neural Network Fundamentals

##### Q1. What is an Artificial Neural Network (ANN)?

**Answer:** An Artificial Neural Network is a machine learning model inspired by the interconnected neurons of the human brain.

It consists of interconnected artificial neurons that learn patterns from data by adjusting their weights and biases.

**Main components:**

- Input layer.
- Hidden layers.
- Output layer.
- Weights.
- Biases.
- Activation functions.

**Applications:**

- Image recognition.
- Face recognition.
- Speech recognition.
- Fraud detection.
- Object detection.
- Prediction and classification.

##### Q2. What is Deep Learning?

**Answer:** Deep Learning is a subset of Machine Learning that uses neural networks with multiple processing layers to learn complex patterns and representations from data.

For example, in face recognition:

- Initial layers learn edges and lines.
- Intermediate layers learn textures and facial patterns.
- Deeper layers learn higher-level facial representations.

##### Q3. What is the relationship between AI, Machine Learning and Deep Learning?

```mermaid
flowchart TD
    A["Artificial Intelligence"] --> B["Machine Learning"]
    A --> C["Rule-based systems"]
    B --> D["Traditional ML"]
    B --> E["Deep Learning"]
    D --> F["KNN, SVM, Decision Tree"]
    E --> G["CNN, RNN, Transformers"]
```

| Artificial Intelligence | Machine Learning | Deep Learning |
|---|---|---|
| Broad field of intelligent systems | Learns patterns from data | Learns through multilayer neural networks |
| Can use predefined rules | Uses learning algorithms | Learns hierarchical representations |
| Example — Expert system | Example — Decision Tree | Example — CNN |

##### Q4. What is the difference between traditional Machine Learning and Deep Learning?

| Traditional Machine Learning | Deep Learning |
|---|---|
| Often requires manual feature engineering | Automatically learns many useful features |
| Can work effectively with smaller datasets | Often benefits from larger datasets |
| Generally requires less computation | Generally requires more computation |
| Usually easier to interpret | Often difficult to interpret |
| Training is generally faster | Training can be computationally expensive |
| KNN, SVM, Random Forest | CNN, LSTM, Transformer |

##### Q5. What is an artificial neuron?

**Answer:** An artificial neuron is the basic computational unit of a neural network.

It performs three operations:

1. Multiplies each input by its corresponding weight.
2. Adds the weighted inputs and bias.
3. Applies an activation function.

```mermaid
flowchart LR
    A["Input x₁"] -->|"w₁"| S["Weighted sum + bias"]
    B["Input x₂"] -->|"w₂"| S
    C["Input x₃"] -->|"w₃"| S
    S --> F["Activation function"]
    F --> Y["Output"]
```

Mathematically:

\[
z=w_1x_1+w_2x_2+\cdots+w_nx_n+b
\]

\[
y=f(z)
\]

Where:

- \(x\) = Inputs.
- \(w\) = Weights.
- \(b\) = Bias.
- \(z\) = Weighted sum.
- \(f\) = Activation function.
- \(y\) = Output.

##### Q6. What are weights and biases?

**Answer:**

**Weight**

A weight determines the strength and direction of an input's contribution to a neuron.

- Positive weight increases the weighted sum for a positive input.
- Negative weight decreases it.
- Zero weight removes that input's direct contribution.

**Bias**

Bias is an additional trainable value added to the weighted sum.

\[
z=wx+b
\]

It allows the neuron to shift its activation threshold.

| Weight | Bias |
|---|---|
| Multiplied by input | Added to weighted sum |
| Controls input contribution | Shifts the activation threshold |
| Generally one per input connection | Generally one per neuron |

##### Q7. Why is bias necessary in neural networks?

**Answer:** Bias increases the flexibility of a neuron.

Without bias:

\[
y=wx
\]

The corresponding straight line must pass through the origin.

With bias:

\[
y=wx+b
\]

The line can shift upward or downward, allowing the model to learn more flexible relationships.

##### Q8. Calculate the output of a neuron with the following values.

- Inputs = [2, 3]
- Weights = [0.5, 0.2]
- Bias = −0.1
- Activation = ReLU

**Answer:**

Step 1 — Calculate weighted sum.

\[
z=(2\times0.5)+(3\times0.2)-0.1
\]

\[
z=1+0.6-0.1=1.5
\]

Step 2 — Apply ReLU.

\[
ReLU(z)=\max(0,z)
\]

\[
ReLU(1.5)=\max(0,1.5)
\]

\[
\boxed{Output=1.5}
\]

---

#### 2. Perceptron and Neural Network Architecture

##### Q9. What is a perceptron?

**Answer:** A perceptron is one of the simplest artificial neural network models used for binary classification.

It calculates a weighted sum and applies a threshold function.

\[
z=\sum_{i=1}^{n}w_ix_i+b
\]

\[
y=
\begin{cases}
1 & z\geq0\\
0 & z<0
\end{cases}
\]

A classical perceptron creates a linear decision boundary.

##### Q10. How does a perceptron learn?

**Answer:**

1. Initialize weights and bias.
2. Calculate the predicted output.
3. Compare the prediction with the actual output.
4. Calculate the prediction error.
5. Update weights and bias.
6. Repeat over training observations.

Perceptron weight update:

\[
w_i^{new}=w_i^{old}+\eta(y-\hat y)x_i
\]

Bias update:

\[
b^{new}=b^{old}+\eta(y-\hat y)
\]

Where \(\eta\) is the learning rate.

##### Q11. Implement the AND gate using a perceptron.

**Answer:**

Consider:

\[
w_1=1,\quad w_2=1,\quad b=-1.5
\]

\[
z=x_1+x_2-1.5
\]

| x₁ | x₂ | Weighted sum | Output |
|---:|---:|---:|---:|
| 0 | 0 | -1.5 | 0 |
| 0 | 1 | -0.5 | 0 |
| 1 | 0 | -0.5 | 0 |
| 1 | 1 | 0.5 | 1 |

**Python implementation:**

```python
def perceptron(x1, x2):
    z = x1 + x2 - 1.5
    return 1 if z >= 0 else 0

for x1 in [0, 1]:
    for x2 in [0, 1]:
        print(x1, x2, perceptron(x1, x2))
```

**Output:**

```text
0 0 0
0 1 0
1 0 0
1 1 1
```

##### Q12. Can a single perceptron solve the XOR problem?

**Answer:** No. XOR is not linearly separable.

| x₁ | x₂ | XOR |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

A single straight line cannot separate the two output classes correctly.

A multilayer neural network with nonlinear activation functions can solve XOR.

##### Q13. What are the different layers of a neural network?

**Answer:**

```mermaid
flowchart LR
    subgraph I["Input layer"]
        A["x₁"]
        B["x₂"]
    end
    subgraph H["Hidden layer"]
        C["h₁"]
        D["h₂"]
        E["h₃"]
    end
    subgraph O["Output layer"]
        F["Prediction"]
    end
    A --> C & D & E
    B --> C & D & E
    C & D & E --> F
```

**Input layer**

- Receives input features.
- Number of input units generally equals the number of features.

**Hidden layer**

- Performs mathematical transformations.
- Learns useful patterns and relationships.

**Output layer**

- Produces the final prediction.
- Its number of neurons and activation depend on the problem.

##### Q14. What is a Multilayer Perceptron (MLP)?

**Answer:** An MLP is a feedforward neural network containing an input layer, one or more hidden layers and an output layer.

Neurons in adjacent layers are typically fully connected.

It can solve nonlinear classification and regression problems.

##### Q15. Compare single-layer and multilayer neural networks.

| Single-layer network | Multilayer network |
|---|---|
| No hidden layer | One or more hidden layers |
| Simpler architecture | More complex architecture |
| Limited representation ability | Learns complex representations |
| Classical perceptron solves linear classification | Can solve nonlinear classification |
| Cannot solve XOR using one linear threshold | Can solve XOR |

##### Q16. How many output neurons are required for different problems?

| Problem | Output neurons | Typical activation |
|---|---:|---|
| House price prediction | 1 | Linear |
| Binary classification | 1 | Sigmoid |
| Three-class Iris classification | 3 | Softmax |
| Handwritten digit classification | 10 | Softmax |
| Five independent labels | 5 | Sigmoid per label |
| Predict height and weight | 2 | Linear |

A binary classifier can also use two output neurons with softmax.

---

### 3. Activation Functions

##### Q17. What is an activation function?

**Answer:** An activation function transforms the weighted sum of a neuron into its output.

\[
y=f(WX+b)
\]

It introduces nonlinearity, allowing neural networks to learn complex relationships.

Important activation functions include:

- Step.
- Sigmoid.
- Tanh.
- ReLU.
- Leaky ReLU.
- Softmax.

##### Q18. Why do neural networks require nonlinear activation functions?

**Answer:** Without nonlinear activation functions, multiple linear layers behave like a single linear transformation.

Suppose:

\[
h=W_1X+b_1
\]

\[
y=W_2h+b_2
\]

Substituting:

\[
y=W_2(W_1X+b_1)+b_2
\]

\[
y=(W_2W_1)X+(W_2b_1+b_2)
\]

This can be written as:

\[
y=WX+b
\]

Therefore, adding more purely linear layers does not increase the model's ability to represent nonlinear relationships.

---

#### Step Function

##### Q19. What is the step activation function?

**Answer:** The step function produces either 0 or 1 depending on a threshold.

\[
f(x)=
\begin{cases}
1 & x\geq0\\
0 & x<0
\end{cases}
\]

| Input | Output |
|---:|---:|
| -5 | 0 |
| -1 | 0 |
| 0 | 1 |
| 3 | 1 |

**Advantages:**

- Simple implementation.
- Useful in classical perceptrons.

**Disadvantages:**

- Derivative is zero wherever defined.
- Undefined derivative at the threshold.
- Unsuitable for ordinary gradient-based backpropagation.

---

#### Sigmoid Function

##### Q20. What is the sigmoid activation function?

**Answer:** Sigmoid converts a real-valued input into a value between 0 and 1.

\[
\sigma(x)=\frac{1}{1+e^{-x}}
\]

**Range:**

\[
0<\sigma(x)<1
\]

| Input | Output |
|---:|---:|
| -5 | 0.0067 |
| -2 | 0.1192 |
| 0 | 0.5000 |
| 2 | 0.8808 |
| 5 | 0.9933 |

**Applications:**

- Binary classification output.
- Multilabel classification.
- Gates in LSTM networks.

**Disadvantages:**

- Vanishing gradient problem.
- Output is not zero-centered.
- Saturates for large positive and negative inputs.

##### Q21. Calculate sigmoid for an input of 2.

**Answer:**

\[
\sigma(2)=\frac{1}{1+e^{-2}}
\]

\[
e^{-2}\approx0.1353
\]

\[
\sigma(2)=\frac{1}{1.1353}
\]

\[
\boxed{\sigma(2)=0.8808}
\]

##### Q22. What is the derivative of sigmoid?

**Answer:**

\[
\sigma'(x)=\sigma(x)(1-\sigma(x))
\]

At \(x=0\):

\[
\sigma(0)=0.5
\]

\[
\sigma'(0)=0.5(1-0.5)
\]

\[
\boxed{\sigma'(0)=0.25}
\]

The maximum sigmoid derivative is 0.25.

Repeated multiplication by small derivatives contributes to vanishing gradients.

---

#### Tanh Function

##### Q23. What is the tanh activation function?

**Answer:** Tanh stands for hyperbolic tangent.

It converts input values into a range between −1 and 1.

\[
tanh(x)=\frac{e^x-e^{-x}}{e^x+e^{-x}}
\]

**Range:**

\[
-1<tanh(x)<1
\]

| Input | Output |
|---:|---:|
| -2 | -0.9640 |
| 0 | 0 |
| 2 | 0.9640 |

**Derivative:**

\[
\frac{d}{dx}tanh(x)=1-tanh^2(x)
\]

**Advantages:**

- Zero-centered output.
- Represents both positive and negative values.

**Disadvantage:** Can suffer from vanishing gradients for large input magnitudes.

---

#### ReLU Function

##### Q24. What is ReLU?

**Answer:** ReLU stands for Rectified Linear Unit.

It converts negative values to zero and keeps positive values unchanged.

\[
ReLU(x)=\max(0,x)
\]

| Input | Output |
|---:|---:|
| -10 | 0 |
| -2 | 0 |
| 0 | 0 |
| 3 | 3 |
| 8 | 8 |

**Advantages:**

- Computationally inexpensive.
- Simple implementation.
- Helps reduce vanishing gradients for positive inputs.
- Commonly used in CNN hidden layers.

**Disadvantage:** Dying ReLU problem.

##### Q25. What is the derivative of ReLU?

**Answer:**

\[
ReLU'(x)=
\begin{cases}
1 & x>0\\
0 & x<0
\end{cases}
\]

At zero, the mathematical derivative is undefined. Deep learning frameworks commonly use zero there.

##### Q26. What is the dying ReLU problem?

**Answer:** Dying ReLU occurs when a neuron consistently receives negative weighted inputs and produces zero for all relevant training observations.

Because its gradient is zero, its weights may stop receiving useful updates.

**Causes:**

- Excessively high learning rate.
- Poor weight initialization.
- Strongly negative bias values.

**Solutions:**

- Use Leaky ReLU.
- Reduce the learning rate.
- Use appropriate weight initialization.

---

#### Leaky ReLU

##### Q27. What is Leaky ReLU?

**Answer:** Leaky ReLU allows a small nonzero output for negative inputs.

\[
f(x)=
\begin{cases}
x & x>0\\
\alpha x & x\leq0
\end{cases}
\]

Typically:

\[
\alpha=0.01
\]

| Input | ReLU | Leaky ReLU |
|---:|---:|---:|
| -10 | 0 | -0.10 |
| -5 | 0 | -0.05 |
| 0 | 0 | 0 |
| 5 | 5 | 5 |

Its small negative-side gradient helps reduce the dying ReLU problem.

---

#### Softmax Function

##### Q28. What is the softmax activation function?

**Answer:** Softmax converts multiple raw class scores into a probability distribution.

\[
Softmax(z_i)=\frac{e^{z_i}}{\sum_{j=1}^{K}e^{z_j}}
\]

Properties:

- Each output lies between 0 and 1.
- All output probabilities sum to 1.
- Commonly used for mutually exclusive multiclass classification.

##### Q29. Calculate softmax for [2, 1, 0].

**Answer:**

Step 1 — Calculate exponential values.

\[
e^2=7.389
\]

\[
e^1=2.718
\]

\[
e^0=1
\]

Step 2 — Calculate their sum.

\[
7.389+2.718+1=11.107
\]

Step 3 — Divide each exponential by the sum.

\[
P_1=\frac{7.389}{11.107}=0.6652
\]

\[
P_2=\frac{2.718}{11.107}=0.2447
\]

\[
P_3=\frac{1}{11.107}=0.0900
\]

\[
\boxed{Softmax=[0.6652,0.2447,0.0900]}
\]

Predicted class = First class.

##### Q30. What is the difference between sigmoid and softmax?

| Sigmoid | Softmax |
|---|---|
| Processes each output independently | Processes all class scores together |
| Binary and multilabel problems | Mutually exclusive multiclass problems |
| Outputs need not sum to 1 | Outputs sum to 1 |
| One or multiple independent probabilities | One probability distribution |

##### Q31. Compare all important activation functions.

| Activation | Formula | Range | Main use |
|---|---|---|---|
| Step | Threshold | {0,1} | Perceptron |
| Sigmoid | \(1/(1+e^{-x})\) | (0,1) | Binary output |
| Tanh | Hyperbolic tangent | (-1,1) | Recurrent networks |
| ReLU | \(\max(0,x)\) | [0,∞) | Hidden layers |
| Leaky ReLU | \(\max(\alpha x,x)\) | All real values | Reduce dying ReLU |
| Softmax | \(e^{z_i}/\sum e^{z_j}\) | (0,1) | Multiclass output |
| Linear | \(x\) | All real values | Regression output |

##### Q32. Write a Python program to implement activation functions using NumPy.

**Answer:**

```python
import numpy as np

x = np.array([-2.0, 0.0, 2.0])

step = (x >= 0).astype(int)

sigmoid = 1 / (1 + np.exp(-x))

tanh = np.tanh(x)

relu = np.maximum(0, x)

leaky_relu = np.where(x > 0, x, 0.01 * x)

print("Step:", step)
print("Sigmoid:", sigmoid.round(4))
print("Tanh:", tanh.round(4))
print("ReLU:", relu)
print("Leaky ReLU:", leaky_relu)
```

**Output:**

```text
Step: [0 1 1]
Sigmoid: [0.1192 0.5 0.8808]
Tanh: [-0.964 0. 0.964]
ReLU: [0. 0. 2.]
Leaky ReLU: [-0.02 0. 2.]
```

**Time complexity:** \(O(n)\).

**Auxiliary space complexity:** \(O(n)\) for each output array.

##### Q33. Write a Python program to implement numerically stable softmax.

**Answer:**

```python
import numpy as np

def softmax(x):
    shifted = x - np.max(x)
    exp_values = np.exp(shifted)

    return exp_values / np.sum(exp_values)

x = np.array([2, 1, 0])

result = softmax(x)

print(result.round(4))
print(result.sum().round(4))
```

**Output:**

```text
[0.6652 0.2447 0.09]
1.0
```

Subtracting the maximum input prevents unnecessarily large exponential values while preserving the softmax probabilities.

---

### 4. Forward Propagation and Loss Functions

##### Q34. What is forward propagation?

**Answer:** Forward propagation is the process of passing input data through neural network layers to generate a prediction.

Steps:

1. Receive input features.
2. Multiply inputs by weights.
3. Add bias.
4. Apply activation functions.
5. Pass outputs to the next layer.
6. Generate the final prediction.

For a network with one hidden layer:

\[
Z_1=W_1X+b_1
\]

\[
A_1=f(Z_1)
\]

\[
Z_2=W_2A_1+b_2
\]

\[
\hat Y=g(Z_2)
\]

##### Q35. Solve a numerical problem involving forward propagation.

Consider:

- Inputs \(x_1=2,\ x_2=1\).
- Two hidden neurons using ReLU.
- One output neuron using sigmoid.

Hidden neuron 1:

\[
h_1=ReLU(0.5x_1+0.2x_2+0.1)
\]

Hidden neuron 2:

\[
h_2=ReLU(-0.5x_1+0.4x_2+0.2)
\]

Output neuron:

\[
y=\sigma(h_1+h_2+0.2)
\]

**Answer:**

Step 1 — Calculate hidden neuron 1.

\[
h_1=ReLU(0.5(2)+0.2(1)+0.1)
\]

\[
=ReLU(1.3)=1.3
\]

Step 2 — Calculate hidden neuron 2.

\[
h_2=ReLU(-0.5(2)+0.4(1)+0.2)
\]

\[
=ReLU(-0.4)=0
\]

Step 3 — Calculate output.

\[
y=\sigma(1.3+0+0.2)
\]

\[
=\sigma(1.5)
\]

\[
=\frac{1}{1+e^{-1.5}}
\]

\[
\boxed{y=0.8176}
\]

Using a classification threshold of 0.5, the predicted class is 1.

##### Q36. What is a loss function?

**Answer:** A loss function measures the difference between actual and predicted outputs.

The objective of neural network training is to minimize the loss.

| Problem | Common loss function |
|---|---|
| Regression | Mean Squared Error |
| Binary classification | Binary Cross-Entropy |
| Multiclass classification | Categorical Cross-Entropy |
| Multilabel classification | Binary Cross-Entropy per label |
| Regression with outliers | MAE or Huber Loss |

##### Q37. What is Mean Squared Error?

**Answer:**

\[
MSE=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2
\]

Example:

Actual values = `[2, 4, 6]`

Predicted values = `[3, 4, 8]`

\[
MSE=\frac{(2-3)^2+(4-4)^2+(6-8)^2}{3}
\]

\[
=\frac{1+0+4}{3}
\]

\[
\boxed{MSE=1.6667}
\]

##### Q38. What is Binary Cross-Entropy?

**Answer:** Binary Cross-Entropy measures the difference between a binary target and its predicted probability.

\[
BCE=-[y\log(p)+(1-y)\log(1-p)]
\]

Where:

- \(y\) = Actual label, either 0 or 1.
- \(p\) = Predicted probability of class 1.

When actual class is 1:

\[
Loss=-\log(p)
\]

When actual class is 0:

\[
Loss=-\log(1-p)
\]

##### Q39. Calculate Binary Cross-Entropy for actual label 1 and predicted probability 0.8.

**Answer:**

\[
BCE=-[1\log(0.8)+0\log(0.2)]
\]

\[
=-\log(0.8)
\]

\[
\boxed{BCE=0.2231}
\]

Using natural logarithms.

##### Q40. Why does cross-entropy heavily penalize confident incorrect predictions?

**Answer:**

Assume actual class = 1.

| Predicted probability | Loss |
|---:|---:|
| 0.99 | 0.0101 |
| 0.90 | 0.1054 |
| 0.50 | 0.6931 |
| 0.10 | 2.3026 |
| 0.01 | 4.6052 |

As the probability assigned to the correct class approaches zero, cross-entropy increases significantly.

##### Q41. What is Categorical Cross-Entropy?

**Answer:** Categorical Cross-Entropy is commonly used for multiclass classification.

\[
Loss=-\sum_{i=1}^{K}y_i\log(p_i)
\]

Example:

Actual class:

\[
y=[0,1,0]
\]

Predicted probabilities:

\[
p=[0.1,0.7,0.2]
\]

\[
Loss=-[0\log(0.1)+1\log(0.7)+0\log(0.2)]
\]

\[
=-\log(0.7)
\]

\[
\boxed{Loss=0.3567}
\]

##### Q42. What is the difference between categorical and sparse categorical cross-entropy?

| Categorical Cross-Entropy | Sparse Categorical Cross-Entropy |
|---|---|
| Uses one-hot encoded labels | Uses integer class labels |
| Example `[0,1,0]` | Example `1` |
| Requires a target entry per class | Stores one class index per observation |
| Same underlying loss for equivalent hard labels | Same underlying loss for equivalent hard labels |

##### Q43. Why is cross-entropy generally preferred over MSE for classification?

**Answer:**

- Cross-entropy directly evaluates predicted class probabilities.
- It strongly penalizes confident incorrect predictions.
- When combined with sigmoid or softmax, it provides convenient gradients.
- MSE is generally more suitable for continuous numerical prediction.

---

### 5. Backpropagation and Optimization

##### Q44. What is backpropagation?

**Answer:** Backpropagation is an algorithm that calculates how much each trainable parameter contributes to the prediction loss.

It uses the chain rule to calculate gradients from the output layer backward through the network.

An optimizer then uses these gradients to update the parameters.

```mermaid
flowchart TD
    A["Training input"] --> B["Forward propagation"]
    B --> C["Prediction"]
    C --> D["Calculate loss"]
    D --> E["Backpropagation"]
    E --> F["Calculate gradients"]
    F --> G["Update weights and biases"]
    G --> H{"Training complete?"}
    H -->|No| B
    H -->|Yes| I["Trained model"]
```

##### Q45. What is a gradient?

**Answer:** A gradient represents how a function changes with respect to its input parameters.

For a loss function \(L\) and weight \(w\):

\[
\frac{\partial L}{\partial w}
\]

It indicates how changing the weight affects the loss.

- Positive gradient → Reducing the weight locally reduces loss.
- Negative gradient → Increasing the weight locally reduces loss.
- Zero gradient → No first-order change at that point.

##### Q46. What is the chain rule in backpropagation?

**Answer:** The chain rule calculates derivatives of connected mathematical functions.

Suppose:

\[
z=wx+b
\]

\[
a=f(z)
\]

\[
L=(a-y)^2
\]

Then:

\[
\frac{\partial L}{\partial w}
=
\frac{\partial L}{\partial a}
\times
\frac{\partial a}{\partial z}
\times
\frac{\partial z}{\partial w}
\]

It allows the network to calculate how an earlier weight influences the final loss through intermediate operations.

##### Q47. Solve a complete numerical example of backpropagation and weight update.

Given:

- Input \(x=2\).
- Actual output \(y=3\).
- Initial weight \(w=0.5\).
- Bias \(b=0\).
- Learning rate \(\eta=0.1\).
- Linear activation.

Loss function:

\[
L=\frac{1}{2}(\hat y-y)^2
\]

**Answer:**

**Step 1 — Forward propagation**

\[
\hat y=wx+b
\]

\[
=(0.5)(2)+0=1
\]

**Step 2 — Calculate loss**

\[
L=\frac{1}{2}(1-3)^2
\]

\[
L=2
\]

**Step 3 — Calculate weight gradient**

\[
\frac{\partial L}{\partial w}
=(\hat y-y)x
\]

\[
=(1-3)(2)=-4
\]

**Step 4 — Calculate bias gradient**

\[
\frac{\partial L}{\partial b}=\hat y-y
\]

\[
=1-3=-2
\]

**Step 5 — Update weight**

\[
w_{new}=w-\eta\frac{\partial L}{\partial w}
\]

\[
=0.5-0.1(-4)
\]

\[
\boxed{w_{new}=0.9}
\]

**Step 6 — Update bias**

\[
b_{new}=0-0.1(-2)
\]

\[
\boxed{b_{new}=0.2}
\]

**Step 7 — Calculate new prediction**

\[
\hat y=(0.9)(2)+0.2=2
\]

**Step 8 — Calculate new loss**

\[
L=\frac{1}{2}(2-3)^2
\]

\[
\boxed{New\ Loss=0.5}
\]

The loss decreased from 2 to 0.5 after one update.

##### Q48. What is Gradient Descent?

**Answer:** Gradient Descent is an optimization algorithm that minimizes a loss function by updating parameters in the direction opposite to the gradient.

\[
w_{new}=w_{old}-\eta\frac{\partial L}{\partial w}
\]

Where:

- \(w\) = Weight.
- \(\eta\) = Learning rate.
- \(\partial L/\partial w\) = Gradient.

##### Q49. What is the difference between forward propagation, backpropagation and Gradient Descent?

| Forward propagation | Backpropagation | Gradient Descent |
|---|---|---|
| Generates predictions | Calculates gradients | Updates parameters |
| Input to output | Output toward earlier layers | Uses calculated gradients |
| Calculates activations | Applies chain rule | Attempts to minimize loss |

##### Q50. What are the types of Gradient Descent?

| Property | Batch GD | Stochastic GD | Mini-batch GD |
|---|---|---|---|
| Data per update | Entire dataset | One observation | Small group |
| Update frequency | Low | High | Moderate |
| Memory requirement | Higher | Lower | Moderate |
| Gradient noise | Low | High | Moderate |
| Typical application | Small datasets | Online learning | Deep learning |

Mini-batch gradient descent is widely used because it balances computational efficiency and update frequency.

##### Q51. What is SGD?

**Answer:** SGD stands for Stochastic Gradient Descent.

In its classical form, it updates parameters after processing one randomly selected training observation.

\[
w=w-\eta\nabla L_i(w)
\]

**Advantages:**

- Frequent updates.
- Low memory requirements.
- Can work with large datasets.

**Disadvantages:**

- Noisy updates.
- Sensitive to learning rate.
- Can fluctuate around a minimum.

In deep learning frameworks, SGD optimizers are commonly used with mini-batches.

##### Q52. What is momentum?

**Answer:** Momentum improves gradient descent by retaining information from previous updates.

\[
v_t=\beta v_{t-1}+\nabla L(w_t)
\]

\[
w_{t+1}=w_t-\eta v_t
\]

It helps:

- Reduce oscillations.
- Accelerate movement in consistent directions.
- Improve convergence in some optimization problems.

##### Q53. What is Adam optimizer?

**Answer:** Adam stands for Adaptive Moment Estimation.

It maintains moving averages of:

1. Gradients.
2. Squared gradients.

It uses these statistics to adapt the update size for each parameter.

**Advantages:**

- Adaptive parameter updates.
- Often converges quickly.
- Useful for complex neural networks.
- Often provides a good starting point.

**Disadvantages:**

- Requires additional memory.
- Can still require learning-rate tuning.
- SGD may generalize better in some applications.

##### Q54. Compare SGD and Adam.

| SGD | Adam |
|---|---|
| Uses a common learning-rate schedule | Adapts updates per parameter |
| Lower memory requirement | Additional optimizer state |
| May require more tuning | Often convenient initially |
| Can converge slowly | Often faster initial progress |
| Optional momentum | Uses first and second gradient moments |

##### Q55. What is the learning rate?

**Answer:** The learning rate controls the size of parameter updates during training.

| Learning rate | Possible effect |
|---|---|
| Too small | Very slow learning |
| Appropriate | Stable convergence |
| Too large | Oscillations or divergence |

Example:

Given:

\[
w=5,\quad gradient=2,\quad\eta=0.1
\]

\[
w_{new}=5-0.1(2)=4.8
\]

##### Q56. What is the difference between epoch, batch size and iteration?

| Term | Meaning |
|---|---|
| Epoch | One complete pass through the training dataset |
| Batch size | Number of observations processed together |
| Iteration | One batch-processing step, usually one optimizer update |
| Learning rate | Size of the parameter update |

##### Q57. A dataset contains 1,000 training samples, batch size is 32 and epochs are 10. Calculate total iterations.

**Answer:**

Assuming the last incomplete batch is retained:

\[
Iterations\ per\ epoch=\left\lceil\frac{1000}{32}\right\rceil
\]

\[
=\lceil31.25\rceil=32
\]

Total iterations:

\[
32\times10=\boxed{320}
\]

The last batch contains eight observations.

---

### 6. Trainable Parameter Calculations

##### Q58. What are trainable parameters?

**Answer:** Trainable parameters are values that the model updates during training to reduce loss.

Examples:

- Connection weights.
- Biases.
- Convolution filter weights.
- Trainable Batch Normalization scale and shift parameters.

For a fully connected layer:

\[
Parameters=(Input\ neurons\times Output\ neurons)+Output\ neurons
\]

Or:

\[
\boxed{Parameters=(Input+1)\times Output}
\]

The additional 1 represents bias.

##### Q59. Calculate trainable parameters for a neural network with 3 inputs, 4 hidden neurons and 2 output neurons.

**Answer:**

Architecture:

\[
3\rightarrow4\rightarrow2
\]

Input to hidden layer:

\[
(3\times4)+4=16
\]

Hidden to output layer:

\[
(4\times2)+2=10
\]

Total:

\[
16+10=\boxed{26}
\]

##### Q60. Calculate trainable parameters for a neural network with architecture 18 → 4 → 4 → 2.

**Answer:**

| Connection | Weights | Biases | Total |
|---|---:|---:|---:|
| Input → Hidden 1 | 18 × 4 = 72 | 4 | 76 |
| Hidden 1 → Hidden 2 | 4 × 4 = 16 | 4 | 20 |
| Hidden 2 → Output | 4 × 2 = 8 | 2 | 10 |

Total weights:

\[
72+16+8=96
\]

Total biases:

\[
4+4+2=10
\]

Total trainable parameters:

\[
\boxed{96+10=106}
\]

##### Q61. Calculate parameters for a network with 784 input neurons, 128 hidden neurons and 10 output neurons.

**Answer:**

First layer:

\[
(784+1)\times128
\]

\[
=100480
\]

Second layer:

\[
(128+1)\times10=1290
\]

Total:

\[
100480+1290=\boxed{101770}
\]

##### Q62. Which neural network layers contain trainable parameters?

| Layer | Trainable parameters |
|---|---|
| Dense | Yes |
| Convolution | Yes |
| ReLU | No |
| Sigmoid | No |
| Softmax | No |
| Max Pooling | No |
| Average Pooling | No |
| Flatten | No |
| Dropout | No |
| Batch Normalization | Usually yes |
| Global Average Pooling | No |

##### Q63. Write Python code to calculate the parameters of a fully connected neural network.

**Answer:**

```python
layers = [18, 4, 4, 2]

total = 0

for i in range(len(layers) - 1):

    inputs = layers[i]
    outputs = layers[i + 1]

    parameters = (inputs + 1) * outputs

    total += parameters

    print("Layer", i + 1, "=", parameters)

print("Total:", total)
```

**Output:**

```text
Layer 1 = 76
Layer 2 = 20
Layer 3 = 10
Total: 106
```

**Time complexity:** \(O(L)\), where \(L\) is the number of layers.

**Auxiliary space complexity:** \(O(1)\).

---

### 7. Neural Network Training Problems

##### Q64. What is the vanishing gradient problem?

**Answer:** Vanishing gradient occurs when gradients become extremely small as they propagate backward through many layers.

Earlier layers receive very small updates and learn slowly.

Example:

Suppose five successive derivative factors are 0.1.

\[
0.1^5=0.00001
\]

**Causes:**

- Deep networks.
- Saturating sigmoid and tanh activations.
- Poor weight initialization.

**Solutions:**

- ReLU or Leaky ReLU.
- Appropriate weight initialization.
- Residual connections.
- Normalization techniques.
- LSTM for suitable sequential problems.

##### Q65. What is the exploding gradient problem?

**Answer:** Exploding gradient occurs when gradients become extremely large during backpropagation.

Example:

\[
10^5=100000
\]

**Consequences:**

- Unstable weight updates.
- Increasing loss.
- Numerical overflow.
- NaN or infinite values.

**Solutions:**

- Gradient clipping.
- Lower learning rate.
- Appropriate weight initialization.
- Normalization.

##### Q66. Compare vanishing and exploding gradients.

| Vanishing gradient | Exploding gradient |
|---|---|
| Extremely small gradients | Extremely large gradients |
| Slow learning | Unstable learning |
| Earlier layers barely update | Weights may change excessively |
| ReLU and residual connections help | Gradient clipping helps |

##### Q67. What is weight initialization?

**Answer:** Weight initialization is the process of assigning initial values to neural network weights before training.

Common techniques include:

| Technique | Common application |
|---|---|
| Xavier initialization | Tanh and similar activations |
| He initialization | ReLU-based networks |
| Small random initialization | Basic neural networks |

Initializing all hidden neurons with identical weights can cause them to learn identical features because of symmetry.

##### Q68. What is Dropout?

**Answer:** Dropout is a regularization technique that randomly disables a fraction of neuron activations during training.

Example:

- Hidden neurons = 100.
- Dropout rate = 0.3.
- Expected disabled activations = 30.
- Expected retained activations = 70.

It reduces excessive dependence on particular neurons and helps prevent overfitting.

During ordinary inference, dropout is disabled.

##### Q69. What is early stopping?

**Answer:** Early stopping stops training when validation performance stops improving.

Example:

| Epoch | Training loss | Validation loss |
|---:|---:|---:|
| 1 | 0.80 | 0.85 |
| 2 | 0.60 | 0.65 |
| 3 | 0.40 | 0.50 |
| 4 | 0.30 | 0.55 |
| 5 | 0.20 | 0.62 |

Epoch 3 gives the lowest validation loss.

With suitable patience and best-weight restoration, early stopping can retain the model from epoch 3.

##### Q70. What is Batch Normalization?

**Answer:** Batch Normalization normalizes intermediate activations using batch statistics during training, followed by trainable scaling and shifting.

\[
\hat x=\frac{x-\mu_B}{\sqrt{\sigma_B^2+\epsilon}}
\]

\[
y=\gamma\hat x+\beta
\]

Where:

- \(\mu_B\) = Batch mean.
- \(\sigma_B^2\) = Batch variance.
- \(\epsilon\) = Small constant for numerical stability.
- \(\gamma\) = Trainable scale.
- \(\beta\) = Trainable shift.

**Advantages:**

- Often stabilizes training.
- Can improve convergence.
- Helps control activation magnitudes.

During ordinary inference, Batch Normalization uses stored running statistics.

##### Q71. How can we prevent overfitting in deep learning?

**Answer:**

- Collect more representative training data.
- Apply appropriate data augmentation.
- Use Dropout.
- Use L1 or L2 regularization.
- Apply early stopping.
- Reduce excessive model complexity.
- Use transfer learning.
- Monitor training and validation performance.
- Prevent data leakage.

---

### 8. Types of Neural Networks

##### Q72. What is a Convolutional Neural Network (CNN)?

**Answer:** A CNN is a neural network designed to process grid-structured data such as images.

It uses learnable filters to extract local patterns such as:

- Edges.
- Corners.
- Textures.
- Shapes.
- Object parts.

Applications include:

- Face detection.
- Face recognition.
- Vehicle detection.
- Handwritten digit recognition.
- Number plate recognition.

##### Q73. What is a Recurrent Neural Network (RNN)?

**Answer:** An RNN is a neural network designed to process sequential data.

It maintains a hidden state that carries information from previous time steps.

\[
h_t=f(W_xx_t+W_hh_{t-1}+b)
\]

Applications:

- Text processing.
- Speech recognition.
- Time-series prediction.
- Sequential sensor data.

**Limitation:** Basic RNNs can struggle to learn long-term dependencies because of vanishing and exploding gradients.

##### Q74. What is LSTM?

**Answer:** LSTM stands for Long Short-Term Memory.

It is a type of recurrent neural network designed to retain useful information over longer sequences.

It contains three main gates.

| Gate | Purpose |
|---|---|
| Forget gate | Decides which previous information to discard |
| Input gate | Decides which new information to store |
| Output gate | Decides which information to output |

LSTM also maintains a cell state that helps information travel across time steps.

##### Q75. What is a Transformer?

**Answer:** A Transformer is a neural network architecture that uses attention mechanisms to learn relationships between elements in a sequence.

Important components include:

- Self-attention.
- Multi-head attention.
- Positional information.
- Feedforward layers.
- Residual connections.
- Layer normalization.

Applications:

- Large Language Models.
- Machine translation.
- Image classification.
- Vision Transformers.
- Document understanding.

##### Q76. What is self-attention?

**Answer:** Self-attention allows each element of a sequence to determine which other elements are important for understanding it.

It uses three representations:

- Query — What information is required?
- Key — What information is available?
- Value — What information should be combined?

\[
Attention(Q,K,V)=
Softmax\left(\frac{QK^T}{\sqrt{d_k}}\right)V
\]

In computer vision, attention can help connect information from distant image regions.

##### Q77. Compare ANN, CNN, RNN, LSTM and Transformer.

| Architecture | Main mechanism | Suitable data |
|---|---|---|
| ANN/MLP | Fully connected layers | Structured numerical data |
| CNN | Convolution filters | Images and spatial data |
| RNN | Recurrent hidden state | Sequential data |
| LSTM | Memory cell and gates | Longer sequential relationships |
| Transformer | Attention | Text, images and multimodal data |

CNNs, RNNs and Transformers are all types of artificial neural networks. In interview comparisons, ANN commonly refers to a fully connected MLP.

---

### 9. Convolutional Neural Networks — Detailed Preparation

##### Q78. Why are CNNs suitable for images?

**Answer:** Images contain spatial relationships between neighboring pixels.

CNNs exploit these relationships using:

1. **Local connectivity** — Each filter examines a small image region.
2. **Parameter sharing** — The same filter is applied at different locations.
3. **Hierarchical learning** — Deeper layers combine simpler patterns into more complex features.
4. **Spatial feature maps** — Preserve the arrangement of extracted features.
5. **Reduced parameter count** — Convolution layers often require fewer parameters than fully connecting every pixel to every neuron.

##### Q79. Why is a fully connected neural network inefficient for large images?

**Answer:** Consider an RGB image of size:

\[
224\times224\times3
\]

Total input values:

\[
224\times224\times3=150528
\]

If connected to 1,000 hidden neurons:

\[
Parameters=(150528+1)\times1000
\]

\[
\boxed{150529000}
\]

This requires more than 150 million parameters in the first dense layer alone.

A standard convolution layer with 32 filters of size 3 × 3 requires:

\[
(3\times3\times3+1)\times32
\]

\[
\boxed{896}
\]

These layers produce different output structures, but the calculation demonstrates how local connectivity and weight sharing reduce parameter requirements.

##### Q80. Explain the complete architecture of a CNN.

**Answer:**

```mermaid
flowchart TD
    A["Input image"] --> B["Convolution"]
    B --> C["ReLU"]
    C --> D["Pooling"]
    D --> E["Convolution"]
    E --> F["ReLU"]
    F --> G["Pooling"]
    G --> H["Flatten or global average pooling"]
    H --> I["Fully connected layer"]
    I --> J["Class scores"]
    J --> K["Predicted class"]
```

| Layer | Purpose |
|---|---|
| Input | Receives image pixels |
| Convolution | Extracts spatial features |
| ReLU | Introduces nonlinearity |
| Pooling | Reduces spatial dimensions |
| Flatten | Converts feature maps into a vector |
| Dense | Combines extracted features |
| Softmax | Converts class scores into probabilities |

##### Q81. How does a CNN recognize a face?

**Answer:**

1. The image enters the CNN as numerical pixel values.
2. Early convolution layers learn edges and intensity changes.
3. Intermediate layers combine these patterns into textures and facial structures.
4. Deeper layers learn more complex facial representations.
5. The network produces an identity prediction or a facial embedding.
6. The result can be compared with registered identities.

A face detection CNN locates faces. A face recognition CNN identifies or verifies the detected person.

##### Q82. What is convolution in CNN?

**Answer:** Convolution is an operation in which a small learnable matrix called a filter moves across an input image to extract patterns.

At each position:

1. Select the corresponding image region.
2. Multiply image pixels by the corresponding filter weights.
3. Add the resulting products.
4. Add the filter bias.
5. Store the result in the output feature map.

Deep learning libraries commonly implement this operation as cross-correlation, meaning the filter is applied without mathematical kernel flipping.[1]

##### Q83. What is a kernel or filter?

**Answer:** A kernel is a small matrix of weights used to extract specific patterns from an input.

Common kernel sizes:

- 1 × 1.
- 3 × 3.
- 5 × 5.
- 7 × 7.

Example of an illustrative vertical-edge filter:

\[
K=
\begin{bmatrix}
-1&0&1\\
-1&0&1\\
-1&0&1
\end{bmatrix}
\]

In a CNN, filter values are normally learned automatically through training.

##### Q84. What is a feature map?

**Answer:** A feature map is the output produced by applying a convolution filter across an input.

It indicates where a learned pattern produces a strong or weak response.

For example:

- One filter may respond strongly to vertical edges.
- Another may respond to horizontal edges.
- Another may respond to curved patterns.

A standard convolution layer using 32 filters produces 32 output feature maps.

##### Q85. What is the difference between a kernel and a feature map?

| Kernel | Feature map |
|---|---|
| Learnable weights | Output generated by those weights |
| Usually small matrix | Spatial array of responses |
| Updated during training | Changes according to the input |
| Extracts patterns | Indicates where patterns occur |

##### Q86. What is a receptive field?

**Answer:** The receptive field is the region of the original input that influences a particular neuron or feature-map position.

For stride 1:

| Consecutive 3 × 3 convolutions | Receptive field |
|---:|---:|
| 1 | 3 × 3 |
| 2 | 5 × 5 |
| 3 | 7 × 7 |
| 4 | 9 × 9 |

This assumes ordinary convolutions without intervening pooling or dilation.

Deeper layers can use information from larger portions of the image.

##### Q87. What is parameter sharing in CNN?

**Answer:** Parameter sharing means using the same filter weights at every spatial position in an image.

For example, a 3 × 3 grayscale filter contains nine weights.

The same nine weights are used throughout the image.

**Advantages:**

- Reduces trainable parameters.
- Reduces model storage requirements.
- Allows the same pattern to be detected at different positions.
- Improves learning efficiency.

##### Q88. What is translation equivariance?

**Answer:** Translation equivariance means that shifting an input pattern generally shifts its corresponding convolution response.

For example, if a vertical edge moves from the left side to the right side of an image, the edge feature map also shifts.

Pooling and aggregation can provide some tolerance to small shifts. CNNs do not automatically guarantee complete translation invariance.

---

### 10. Convolution Numerical Problems

##### Q89. Perform convolution on the following input using the given kernel.

Input:

\[
X=
\begin{bmatrix}
1&2&0\\
3&1&2\\
0&1&4
\end{bmatrix}
\]

Kernel:

\[
K=
\begin{bmatrix}
1&0\\
0&-1
\end{bmatrix}
\]

Stride = 1, Padding = 0, Bias = 0.

**Answer:**

Use the standard CNN filter convention without flipping.

**Step 1 — Top-left region**

\[
\begin{bmatrix}
1&2\\
3&1
\end{bmatrix}
\]

\[
(1)(1)+(2)(0)+(3)(0)+(1)(-1)
\]

\[
=1-1=0
\]

**Step 2 — Top-right region**

\[
\begin{bmatrix}
2&0\\
1&2
\end{bmatrix}
\]

\[
(2)(1)+(0)(0)+(1)(0)+(2)(-1)=0
\]

**Step 3 — Bottom-left region**

\[
\begin{bmatrix}
3&1\\
0&1
\end{bmatrix}
\]

\[
(3)(1)+(1)(0)+(0)(0)+(1)(-1)=2
\]

**Step 4 — Bottom-right region**

\[
\begin{bmatrix}
1&2\\
1&4
\end{bmatrix}
\]

\[
(1)(1)+(2)(0)+(1)(0)+(4)(-1)=-3
\]

Final feature map:

\[
\boxed{
\begin{bmatrix}
0&0\\
2&-3
\end{bmatrix}}
\]

##### Q90. Apply ReLU to the previous feature map.

**Answer:**

Input:

\[
\begin{bmatrix}
0&0\\
2&-3
\end{bmatrix}
\]

\[
ReLU(x)=\max(0,x)
\]

Output:

\[
\boxed{
\begin{bmatrix}
0&0\\
2&0
\end{bmatrix}}
\]

The negative response −3 becomes zero.

##### Q91. Write a Python program to perform convolution manually using NumPy.

**Answer:**

```python
import numpy as np

image = np.array([
    [1, 2, 0],
    [3, 1, 2],
    [0, 1, 4]
])

kernel = np.array([
    [1, 0],
    [0, -1]
])

h, w = image.shape
kh, kw = kernel.shape

output = np.zeros(
    (h - kh + 1, w - kw + 1),
    dtype=int
)

for i in range(h - kh + 1):

    for j in range(w - kw + 1):

        region = image[i:i+kh, j:j+kw]

        output[i, j] = np.sum(region * kernel)

print("Feature map:")
print(output)

print("After ReLU:")
print(np.maximum(0, output))
```

**Output:**

```text
Feature map:
[[ 0  0]
 [ 2 -3]]

After ReLU:
[[0 0]
 [2 0]]
```

**Important operations:**

- `image[i:i+kh, j:j+kw]` extracts the current region.
- `region * kernel` performs element-wise multiplication.
- `np.sum()` adds the products.

**Time complexity:**

\[
O(H_{out}W_{out}K_hK_w)
\]

**Output space complexity:**

\[
O(H_{out}W_{out})
\]

---

### 11. Stride, Padding and Output Dimensions

##### Q92. What is stride?

**Answer:** Stride is the number of positions by which a filter moves across an input.

| Stride | Behavior |
|---:|---|
| 1 | Moves one pixel |
| 2 | Moves two pixels |
| 3 | Moves three pixels |

Increasing stride generally:

- Reduces output dimensions.
- Reduces computation.
- Can discard spatial information.

##### Q93. What is padding?

**Answer:** Padding adds extra values around the boundaries of an image or feature map before convolution.

Zero padding is commonly used.

Original image:

\[
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
\]

After padding of 1:

\[
\begin{bmatrix}
0&0&0&0\\
0&1&2&0\\
0&3&4&0\\
0&0&0&0
\end{bmatrix}
\]

**Advantages:**

- Controls output dimensions.
- Allows filters to process boundary pixels more fully.
- Reduces excessive shrinking across layers.

##### Q94. What is the difference between valid and same padding?

| Valid padding | Same padding |
|---|---|
| No added padding | Adds suitable boundary padding |
| Output generally shrinks | Preserves spatial size for stride 1 |
| Filter must fit completely within input | Filter can cover padded boundaries |
| 5 × 5 input with 3 × 3 kernel gives 3 × 3 | Same input gives 5 × 5 at stride 1 |

For odd kernel sizes and stride 1:

\[
P=\frac{K-1}{2}
\]

For example:

- 3 × 3 kernel → Padding 1.
- 5 × 5 kernel → Padding 2.
- 7 × 7 kernel → Padding 3.

##### Q95. What is the formula for convolution output size?

**Answer:**

For ordinary convolution with dilation 1 and equal padding on both sides:

\[
\boxed{
Output=\left\lfloor
\frac{N-K+2P}{S}
\right\rfloor+1
}
\]

Where:

- \(N\) = Input size.
- \(K\) = Kernel size.
- \(P\) = Padding.
- \(S\) = Stride.

For rectangular images:

\[
H_{out}=
\left\lfloor\frac{H-K_h+2P_h}{S_h}\right\rfloor+1
\]

\[
W_{out}=
\left\lfloor\frac{W-K_w+2P_w}{S_w}\right\rfloor+1
\]

Output depth equals the number of filters.

##### Q96. Calculate output dimensions for a 5 × 5 image, 3 × 3 kernel, stride 1 and padding 0.

**Answer:**

\[
Output=\frac{5-3+2(0)}{1}+1
\]

\[
=2+1=3
\]

\[
\boxed{Output=3\times3}
\]

##### Q97. Calculate output dimensions for a 32 × 32 × 3 image using 16 filters of size 3 × 3, stride 1 and padding 1.

**Answer:**

\[
Output=\frac{32-3+2(1)}{1}+1
\]

\[
=31+1=32
\]

Number of filters = 16.

\[
\boxed{Output=32\times32\times16}
\]

##### Q98. Calculate output dimensions for a 64 × 64 image with a 5 × 5 filter, stride 2, padding 2 and 32 filters.

**Answer:**

\[
Output=
\left\lfloor\frac{64-5+4}{2}\right\rfloor+1
\]

\[
=\lfloor31.5\rfloor+1
\]

\[
=31+1=32
\]

\[
\boxed{Output=32\times32\times32}
\]

##### Q99. Calculate the output size for an input of 28 × 28 × 1 using 8 filters of size 5 × 5, stride 1 and no padding.

**Answer:**

\[
Output=\frac{28-5}{1}+1
\]

\[
=24
\]

\[
\boxed{Output=24\times24\times8}
\]

##### Q100. Does increasing the number of filters change the height and width of the output?

**Answer:** No. With other settings unchanged, the number of filters determines output depth.

| Filters | Output shape |
|---:|---|
| 8 | 32 × 32 × 8 |
| 16 | 32 × 32 × 16 |
| 32 | 32 × 32 × 32 |
| 64 | 32 × 32 × 64 |

Height and width depend on kernel size, stride, padding and dilation.

---

### 12. CNN Trainable Parameter Calculations

##### Q101. What is the formula for trainable parameters in a convolution layer?

**Answer:** For ordinary convolution with one bias per output filter:

\[
\boxed{
Parameters=(K_hK_wC_{in}+1)C_{out}
}
\]

Where:

- \(K_h\) = Kernel height.
- \(K_w\) = Kernel width.
- \(C_{in}\) = Number of input channels.
- \(C_{out}\) = Number of filters.

The additional 1 represents one bias per filter.

##### Q102. Calculate parameters for a convolution layer containing 32 filters of size 3 × 3 applied to an RGB image.

**Answer:**

Input channels = 3.

Weights per filter:

\[
3\times3\times3=27
\]

Including bias:

\[
27+1=28
\]

Total parameters:

\[
28\times32
\]

\[
\boxed{896}
\]

##### Q103. Calculate parameters for 64 filters of size 3 × 3 applied to 32 input channels.

**Answer:**

\[
Parameters=(3\times3\times32+1)\times64
\]

\[
=(288+1)\times64
\]

\[
=289\times64
\]

\[
\boxed{18496}
\]

##### Q104. Does changing image resolution change the number of convolution parameters?

**Answer:** No, provided kernel size, input channels and number of filters remain unchanged.

| Input image | Filters | Parameters |
|---|---|---:|
| 32 × 32 × 3 | 32 filters of 3 × 3 | 896 |
| 64 × 64 × 3 | 32 filters of 3 × 3 | 896 |
| 224 × 224 × 3 | 32 filters of 3 × 3 | 896 |

Larger images require more computation and activation memory because filters are applied at more positions.

##### Q105. Calculate both output size and trainable parameters for the following layer.

- Input = 64 × 64 × 3.
- Filters = 16.
- Kernel = 5 × 5.
- Stride = 1.
- Padding = 0.

**Answer:**

Output dimensions:

\[
\frac{64-5}{1}+1=60
\]

\[
\boxed{Output=60\times60\times16}
\]

Trainable parameters:

\[
(5\times5\times3+1)\times16
\]

\[
=(75+1)\times16
\]

\[
\boxed{Parameters=1216}
\]

**Important:** Output dimensions and trainable parameter count are different calculations.

---

### 13. Pooling, Flattening and Fully Connected Layers

##### Q106. What is pooling?

**Answer:** Pooling reduces the spatial dimensions of feature maps by summarizing small regions.

Common types:

- Max pooling.
- Average pooling.
- Global average pooling.

**Advantages:**

- Reduces computation.
- Reduces activation memory.
- Can improve tolerance to small translations.
- Reduces spatial dimensions of later layers.

**Disadvantage:** Some useful spatial information can be lost.

##### Q107. What is max pooling?

**Answer:** Max pooling selects the largest value from each pooling region.

Example:

\[
\begin{bmatrix}
1&3\\
5&6
\end{bmatrix}
\]

\[
Max=\boxed{6}
\]

It preserves the strongest response within the region.

##### Q108. What is average pooling?

**Answer:** Average pooling calculates the mean of all values in a pooling region.

\[
\begin{bmatrix}
1&3\\
5&6
\end{bmatrix}
\]

\[
Average=\frac{1+3+5+6}{4}
\]

\[
\boxed{3.75}
\]

##### Q109. Perform 2 × 2 max pooling with stride 2 on the following matrix.

\[
X=
\begin{bmatrix}
1&3&2&4\\
5&6&1&0\\
2&4&8&1\\
0&2&3&7
\end{bmatrix}
\]

**Answer:**

Region 1:

\[
\max(1,3,5,6)=6
\]

Region 2:

\[
\max(2,4,1,0)=4
\]

Region 3:

\[
\max(2,4,0,2)=4
\]

Region 4:

\[
\max(8,1,3,7)=8
\]

Final output:

\[
\boxed{
\begin{bmatrix}
6&4\\
4&8
\end{bmatrix}}
\]

##### Q110. Perform average pooling on the previous matrix.

**Answer:**

Region 1:

\[
\frac{1+3+5+6}{4}=3.75
\]

Region 2:

\[
\frac{2+4+1+0}{4}=1.75
\]

Region 3:

\[
\frac{2+4+0+2}{4}=2
\]

Region 4:

\[
\frac{8+1+3+7}{4}=4.75
\]

Final output:

\[
\boxed{
\begin{bmatrix}
3.75&1.75\\
2&4.75
\end{bmatrix}}
\]

##### Q111. Compare max pooling and average pooling.

| Max Pooling | Average Pooling |
|---|---|
| Selects maximum value | Calculates mean |
| Preserves strongest response | Preserves average response |
| Can emphasize distinctive features | Produces smoother representations |
| Common in feature extraction | Common in spatial aggregation |

##### Q112. Write a Python program to implement max and average pooling.

**Answer:**

```python
import numpy as np

X = np.array([
    [1, 3, 2, 4],
    [5, 6, 1, 0],
    [2, 4, 8, 1],
    [0, 2, 3, 7]
])

max_pool = np.zeros((2, 2))
avg_pool = np.zeros((2, 2))

for i in range(2):

    for j in range(2):

        region = X[
            i*2:i*2+2,
            j*2:j*2+2
        ]

        max_pool[i, j] = region.max()
        avg_pool[i, j] = region.mean()

print("Max pooling:")
print(max_pool)

print("Average pooling:")
print(avg_pool)
```

**Output:**

```text
Max pooling:
[[6. 4.]
 [4. 8.]]

Average pooling:
[[3.75 1.75]
 [2.   4.75]]
```

##### Q113. What is the output of 2 × 2 max pooling with stride 2 on a 32 × 32 × 64 feature map?

**Answer:**

\[
Output=\frac{32-2}{2}+1=16
\]

Pooling operates independently on each channel.

\[
\boxed{Output=16\times16\times64}
\]

Trainable parameters = 0.

##### Q114. What is flattening?

**Answer:** Flattening converts a multidimensional feature map into a one-dimensional feature vector for each observation.

Example:

\[
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
\]

After flattening:

\[
[1,2,3,4]
\]

For an input of shape:

\[
7\times7\times64
\]

Flattened size:

\[
7\times7\times64=\boxed{3136}
\]

Flattening contains no trainable parameters.

##### Q115. What is a fully connected layer in CNN?

**Answer:** A fully connected or Dense layer connects every input feature to every output neuron.

It combines extracted features to generate final predictions.

Example:

- Flattened features = 3,136.
- Output neurons = 10.

\[
Parameters=(3136+1)\times10
\]

\[
\boxed{31370}
\]

##### Q116. What is Global Average Pooling (GAP)?

**Answer:** Global Average Pooling calculates one average value for each complete feature map.

Input:

\[
7\times7\times64
\]

Output:

\[
1\times1\times64
\]

Equivalent feature vector length = 64.

**Advantages:**

- Reduces the number of features.
- Reduces parameters in the following classifier.
- Can reduce overfitting.
- Supports flexible spatial dimensions in suitable architectures.

##### Q117. Compare Flatten and Global Average Pooling.

Consider an input of 7 × 7 × 64 followed by ten output neurons.

| Property | Flatten | Global Average Pooling |
|---|---:|---:|
| Output features | 3,136 | 64 |
| Own trainable parameters | 0 | 0 |
| Following Dense parameters | 31,370 | 650 |
| Spatial detail retained | Higher | Lower |
| Classifier memory | Higher | Lower |

For GAP:

\[
(64+1)\times10=650
\]

---

### 14. Complete CNN Architecture Numerical

##### Q118. Calculate output dimensions and trainable parameters for every layer of the following CNN.

- Input image = 32 × 32 × 3.
- Conv1 = 32 filters, 3 × 3, stride 1, padding 1.
- MaxPool1 = 2 × 2, stride 2.
- Conv2 = 64 filters, 3 × 3, stride 1, padding 1.
- MaxPool2 = 2 × 2, stride 2.
- Flatten.
- Dense = 128 neurons.
- Output = 10 neurons.

**Answer:**

**Step 1 — Convolution 1**

\[
Output=\frac{32-3+2}{1}+1=32
\]

Output shape:

\[
32\times32\times32
\]

Parameters:

\[
(3\times3\times3+1)\times32=896
\]

**Step 2 — Max Pooling 1**

\[
Output=\frac{32-2}{2}+1=16
\]

Output shape:

\[
16\times16\times32
\]

Parameters = 0.

**Step 3 — Convolution 2**

Output shape:

\[
16\times16\times64
\]

Parameters:

\[
(3\times3\times32+1)\times64
\]

\[
=18496
\]

**Step 4 — Max Pooling 2**

Output shape:

\[
8\times8\times64
\]

Parameters = 0.

**Step 5 — Flatten**

\[
8\times8\times64=4096
\]

Parameters = 0.

**Step 6 — Dense layer**

\[
(4096+1)\times128
\]

\[
=524416
\]

**Step 7 — Output layer**

\[
(128+1)\times10=1290
\]

| Layer | Output shape | Parameters |
|---|---|---:|
| Input | 32 × 32 × 3 | 0 |
| Conv1 | 32 × 32 × 32 | 896 |
| ReLU | 32 × 32 × 32 | 0 |
| MaxPool1 | 16 × 16 × 32 | 0 |
| Conv2 | 16 × 16 × 64 | 18,496 |
| ReLU | 16 × 16 × 64 | 0 |
| MaxPool2 | 8 × 8 × 64 | 0 |
| Flatten | 4,096 | 0 |
| Dense | 128 | 524,416 |
| Output | 10 | 1,290 |

Total trainable parameters:

\[
896+18496+524416+1290
\]

\[
\boxed{545098}
\]

---

### 15. CNN Training and Backpropagation

##### Q119. How does a CNN learn its filters?

**Answer:**

1. Initialize filter weights.
2. Pass training images through convolution layers.
3. Generate feature maps.
4. Apply activation and pooling operations.
5. Generate class predictions.
6. Calculate prediction loss.
7. Backpropagate gradients through the network.
8. Update filter weights using an optimizer.
9. Repeat over multiple epochs.

The network automatically learns filter values that help reduce prediction loss.

##### Q120. How does backpropagation work in a convolution layer?

**Answer:** Backpropagation calculates how each filter weight affects the final loss.

Because the same filter is applied across multiple positions, the gradient for each shared weight combines contributions from all those positions.

For a simple convolution:

\[
Y_{ij}=\sum_{a,b}X_{i+a,j+b}K_{ab}
\]

The gradient for one kernel weight is:

\[
\frac{\partial L}{\partial K_{ab}}
=
\sum_{i,j}
\frac{\partial L}{\partial Y_{ij}}X_{i+a,j+b}
\]

The optimizer then updates the kernel weights.

##### Q121. How does backpropagation work through max pooling?

**Answer:** The gradient is passed to the input position that produced the maximum value.

Example:

Input:

\[
\begin{bmatrix}
1&3\\
5&6
\end{bmatrix}
\]

Max pooling output = 6.

Suppose the incoming gradient is 2.

Backward gradient:

\[
\boxed{
\begin{bmatrix}
0&0\\
0&2
\end{bmatrix}}
\]

The selected maximum receives the gradient.

##### Q122. How does backpropagation work through average pooling?

**Answer:** The incoming gradient is distributed equally among the contributing values.

For a 2 × 2 region with incoming gradient 2:

\[
\frac{2}{4}=0.5
\]

Backward gradient:

\[
\boxed{
\begin{bmatrix}
0.5&0.5\\
0.5&0.5
\end{bmatrix}}
\]

##### Q123. What is the difference between feature extraction and classification?

| Feature extraction | Classification |
|---|---|
| Identifies useful image patterns | Determines the output class |
| Uses convolution layers | Often uses a final Dense layer |
| Produces feature representations | Produces class scores |
| Learns edges, textures and shapes | Decides between target categories |

---

### 16. CNN Architectures and Transfer Learning

##### Q124. What is VGG?

**Answer:** VGG is a CNN architecture known for using repeated small 3 × 3 convolution filters.

Popular versions:

- VGG16.
- VGG19.

VGG16 contains 13 convolution layers and three fully connected layers with learned weights.

**Advantages:**

- Simple architecture.
- Easy to understand.
- Useful for studying hierarchical feature extraction.

**Disadvantages:**

- Large number of parameters.
- High memory requirements.
- Expensive for resource-constrained devices.

##### Q125. Why are multiple 3 × 3 convolutions often preferred over one large convolution?

**Answer:** Two consecutive 3 × 3 convolutions with stride 1 provide a 5 × 5 receptive field.

Assume identical input and output channel counts \(C\), ignoring biases.

One 5 × 5 convolution:

\[
25C^2
\]

Two 3 × 3 convolutions:

\[
9C^2+9C^2=18C^2
\]

Advantages:

- Fewer weights under these assumptions.
- Additional nonlinear activation.
- More flexible feature extraction.

##### Q126. What is ResNet?

**Answer:** ResNet stands for Residual Network.

It uses shortcut connections that allow information to bypass some layers.

\[
Y=F(X)+X
\]

```mermaid
flowchart LR
    A["Input X"] --> B["Convolution layers"]
    B --> C["F(X)"]
    A --> D["Addition"]
    C --> D
    D --> E["Output"]
```

**Advantages:**

- Improves gradient flow.
- Helps train deeper neural networks.
- Allows layers to learn residual corrections.

Common architectures include ResNet18, ResNet34, ResNet50 and ResNet101.

When input and output shapes differ, a projection can align their dimensions before addition.

##### Q127. What is MobileNet?

**Answer:** MobileNet is a family of lightweight CNN architectures designed for efficient computation on mobile and embedded devices.

The original MobileNet uses depthwise separable convolution to reduce computation and parameter count.

Applications include:

- Mobile image classification.
- Embedded computer vision.
- Edge-based object detection.
- Resource-constrained camera systems.

##### Q128. What is depthwise separable convolution?

**Answer:** Depthwise separable convolution divides standard convolution into two operations.

**1. Depthwise convolution**

Applies a spatial filter independently to each input channel.

**2. Pointwise convolution**

Uses 1 × 1 filters to combine information across channels.

##### Q129. Calculate the parameter savings of depthwise separable convolution.

Given:

- Kernel = 3 × 3.
- Input channels = 32.
- Output channels = 64.
- Ignore biases.
- Depth multiplier = 1.

**Answer:**

Standard convolution:

\[
3\times3\times32\times64
\]

\[
=18432
\]

Depthwise convolution:

\[
3\times3\times32=288
\]

Pointwise convolution:

\[
1\times1\times32\times64=2048
\]

Total:

\[
288+2048=2336
\]

Percentage reduction:

\[
\frac{18432-2336}{18432}\times100
\]

\[
\boxed{87.33\%\text{ fewer weights}}
\]

##### Q130. Compare VGG, ResNet and MobileNet.

| Property | VGG | ResNet | MobileNet |
|---|---|---|---|
| Main idea | Repeated 3 × 3 convolutions | Residual connections | Efficient convolutions |
| Model size | Generally large | Varies by version | Generally small |
| Computation | High | Moderate to high | Generally lower |
| Major advantage | Simple architecture | Deep network training | Edge efficiency |
| Suitable use | Learning and feature extraction | Strong general-purpose backbone | Embedded and mobile vision |

##### Q131. What is a 1 × 1 convolution?

**Answer:** A 1 × 1 convolution combines channel information at each spatial position.

It can:

- Reduce channel depth.
- Increase channel depth.
- Mix features across channels.
- Reduce computation in subsequent layers.

Example:

Input = 32 × 32 × 128.

Apply 32 filters of size 1 × 1.

Output:

\[
32\times32\times32
\]

Parameters:

\[
(1\times1\times128+1)\times32
\]

\[
\boxed{4128}
\]

##### Q132. What is transfer learning?

**Answer:** Transfer learning reuses knowledge learned by a model on one task to solve another related task.

Example:

1. Load a CNN pretrained on a large image dataset.
2. Remove its original classification head.
3. Add a new classification layer.
4. Freeze the pretrained feature extraction layers.
5. Train the new classifier using the target dataset.

**Advantages:**

- Requires less training data in many cases.
- Reduces training time.
- Provides useful initial feature representations.
- Can improve performance on smaller datasets.

##### Q133. What is fine-tuning?

**Answer:** Fine-tuning continues training selected layers of a pretrained model using a new dataset.

A typical procedure is:

1. Train a new classification head with the backbone frozen.
2. Unfreeze selected deeper layers.
3. Use a smaller learning rate.
4. Continue training.
5. Monitor validation performance.

##### Q134. Compare training from scratch, feature extraction and fine-tuning.

| Training from scratch | Feature extraction | Fine-tuning |
|---|---|---|
| Randomly initialized parameters | Pretrained backbone | Pretrained backbone |
| Train entire network | Freeze backbone | Train selected or all layers |
| Often requires more data | Often useful with limited data | Useful for adapting learned features |
| Higher training cost | Lower training cost | Intermediate to high cost |

##### Q135. What is image augmentation?

**Answer:** Image augmentation creates modified training examples using transformations that preserve the target label.

Common transformations include:

- Rotation.
- Horizontal flipping.
- Cropping.
- Zooming.
- Translation.
- Brightness adjustment.
- Contrast adjustment.
- Noise addition.

**Advantages:**

- Increases training diversity.
- Reduces overfitting.
- Improves robustness to realistic variations.

##### Q136. Which augmentation techniques are suitable for face recognition?

**Answer:**

- Small rotations.
- Moderate brightness changes.
- Contrast changes.
- Small translations.
- Controlled cropping.
- Mild blur.
- Horizontal flipping when appropriate.

Transformations should preserve facial identity.

For handwritten digit recognition, a large rotation can turn a 6 into a 9. Such augmentation may change the correct label.

##### Q137. Should we apply random augmentation to testing data?

**Answer:** For ordinary evaluation, random augmentation should be applied only to training data.

Validation and testing data should receive consistent required preprocessing.

Otherwise, evaluation results may vary depending on random transformations.

---

### 17. TensorFlow, Keras and PyTorch

##### Q138. What is TensorFlow?

**Answer:** TensorFlow is an open-source machine learning framework used to build, train and deploy machine learning models.

It supports:

- Tensor operations.
- Automatic differentiation.
- Neural network training.
- CPU and GPU computation.
- Model deployment.

##### Q139. What is Keras?

**Answer:** Keras is a high-level deep learning API that simplifies neural network development. It provides convenient layers and interfaces for training, evaluation and prediction. Keras can work with TensorFlow and other supported backends.[2]

Important operations include:

| Function | Purpose |
|---|---|
| `Sequential()` | Create a sequential model |
| `Dense()` | Fully connected layer |
| `Conv2D()` | Convolution layer |
| `MaxPooling2D()` | Max pooling |
| `compile()` | Configure loss and optimizer |
| `fit()` | Train |
| `evaluate()` | Evaluate |
| `predict()` | Generate predictions |

##### Q140. What is PyTorch?

**Answer:** PyTorch is a deep learning framework that provides tensor operations, automatic differentiation and neural network modules.

Important components include:

| Component | Purpose |
|---|---|
| `torch.Tensor` | Multidimensional numerical data |
| `torch.nn` | Neural network layers |
| `torch.optim` | Optimization algorithms |
| `DataLoader` | Batch processing |
| `loss.backward()` | Calculate gradients |
| `optimizer.step()` | Update parameters |
| `model.train()` | Enable training behavior |
| `model.eval()` | Enable evaluation behavior |
| `torch.no_grad()` | Disable gradient recording |

##### Q141. What is a tensor?

**Answer:** A tensor is a multidimensional numerical array.

| Dimensions | Name | Example |
|---:|---|---|
| 0D | Scalar | 5 |
| 1D | Vector | [1,2,3] |
| 2D | Matrix | Image in grayscale |
| 3D | Three-dimensional tensor | RGB image |
| 4D | Four-dimensional tensor | Batch of images |

##### Q142. What is the difference between image shapes in PyTorch and common Keras configurations?

| Framework | Common image layout |
|---|---|
| PyTorch | Batch, Channels, Height, Width |
| Keras | Batch, Height, Width, Channels |

For 32 RGB images of 64 × 64 pixels:

PyTorch:

```text
(32, 3, 64, 64)
```

Keras channels-last format:

```text
(32, 64, 64, 3)
```

##### Q143. Compare TensorFlow, Keras and PyTorch.

| TensorFlow | Keras | PyTorch |
|---|---|---|
| Machine learning framework | High-level deep learning API | Machine learning framework |
| Training and deployment ecosystem | Simplified model creation | Flexible model construction |
| Automatic differentiation | Uses supported backend | Autograd |
| Supports hardware acceleration | Depends on backend | Supports hardware acceleration |

---

### 18. Complete CNN Programming Implementation

##### Q144. Write a complete Python program to classify handwritten digits using CNN.

**Answer:**

The following implementation uses **PyTorch and the Scikit-learn Digits dataset**, which connects directly to your previous KNN practical.

**Verified runnable program:** [Phase6_Digits_CNN.py](files/Phase6_Digits_CNN.py)

This is a new learning implementation for interview preparation. It does not establish previous professional experience with PyTorch.

**Dataset details:**

| Property | Value |
|---|---:|
| Total images | 1,797 |
| Training images | 1,437 |
| Testing images | 360 |
| Image dimensions | 8 × 8 |
| Channels | 1 |
| Classes | 10 |
| Pixel range | 0–16 |
| Batch size | 32 |
| Epochs | 12 |

**Install dependencies:**

```bash
python -m pip install torch scikit-learn numpy matplotlib
```

**Complete assessment-friendly code:**

```python
import torch
from torch import nn

from torch.utils.data import DataLoader, TensorDataset

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.metrics import f1_score

# 1. Reproducibility

torch.manual_seed(42)
torch.set_num_threads(1)

# 2. Load dataset

digits = load_digits()

X = torch.tensor(
    digits.images,
    dtype=torch.float32
)

y = torch.tensor(
    digits.target,
    dtype=torch.long
)

# 3. Add channel and normalize

X = X.unsqueeze(1) / 16.0

# 4. Train-test split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y.numpy()
)

# 5. Create batches

dataset = TensorDataset(X_train, y_train)

loader = DataLoader(
    dataset,
    batch_size=32,
    shuffle=True
)

# 6. Create CNN

model = nn.Sequential(

    nn.Conv2d(
        in_channels=1,
        out_channels=8,
        kernel_size=3,
        padding=1
    ),

    nn.ReLU(),

    nn.MaxPool2d(2),

    nn.Flatten(),

    nn.Linear(128, 10)
)

# 7. Loss and optimizer

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.005
)

# 8. Train CNN

model.train()

for epoch in range(12):

    total_loss = 0.0

    for images, labels in loader:

        optimizer.zero_grad()

        outputs = model(images)

        loss = criterion(outputs, labels)

        loss.backward()

        optimizer.step()

        total_loss += loss.item() * len(labels)

    if epoch in (0, 5, 11):

        mean_loss = total_loss / len(X_train)

        print(
            f"Epoch {epoch + 1}: "
            f"{mean_loss:.4f}"
        )

# 9. Evaluate CNN

model.eval()

with torch.no_grad():

    outputs = model(X_test)

    predictions = outputs.argmax(dim=1)

accuracy = (
    predictions == y_test
).float().mean().item()

f1 = f1_score(
    y_test.numpy(),
    predictions.numpy(),
    average="macro"
)

print("Accuracy:", round(accuracy, 4))
print("Macro F1:", round(f1, 4))

# 10. Predict one image

print("Actual:", y_test[0].item())
print("Predicted:", predictions[0].item())
```

**Verified execution output:**

```text
Epoch 1: 1.9118
Epoch 6: 0.1735
Epoch 12: 0.0782

Accuracy: 0.9639
Macro F1: 0.9633

Actual: 5
Predicted: 5
```

| Evaluation | Result |
|---|---:|
| Correct predictions | 347 |
| Incorrect predictions | 13 |
| Accuracy | 96.39% |
| Macro F1-score | 96.33% |
| Trainable parameters | 1,370 |
| Batches per epoch | 45 |

The program was executed successfully on CPU. Results can vary slightly across framework versions and hardware.

##### Q145. Explain every important line of the CNN program.

**Answer:**

**1. Loading image data**

```python
digits = load_digits()
```

Loads built-in handwritten digit images.

```python
digits.images.shape
```

Shape:

```text
(1797, 8, 8)
```

**2. Converting images into tensors**

```python
X = torch.tensor(
    digits.images,
    dtype=torch.float32
)
```

Converts numerical images into floating-point tensors suitable for neural network calculations.

**3. Adding the channel dimension**

```python
X = X.unsqueeze(1)
```

Before:

```text
(1797, 8, 8)
```

After:

```text
(1797, 1, 8, 8)
```

The additional dimension represents one grayscale channel.

**4. Normalization**

```python
X = X / 16.0
```

Converts the known pixel range of 0–16 into 0–1.

**5. Creating batches**

```python
loader = DataLoader(
    dataset,
    batch_size=32,
    shuffle=True
)
```

Processes 32 training observations at a time.

**6. Convolution**

```python
nn.Conv2d(1, 8, 3, padding=1)
```

- Input channels = 1.
- Output filters = 8.
- Kernel size = 3 × 3.
- Stride = 1 by default.
- Padding = 1.

Output shape:

```text
(Batch, 8, 8, 8)
```

**7. ReLU**

```python
nn.ReLU()
```

Converts negative responses to zero.

**8. Pooling**

```python
nn.MaxPool2d(2)
```

Applies 2 × 2 max pooling with default stride 2.

Output:

```text
(Batch, 8, 4, 4)
```

**9. Flattening**

```python
nn.Flatten()
```

\[
8\times4\times4=128
\]

Output:

```text
(Batch, 128)
```

**10. Fully connected layer**

```python
nn.Linear(128, 10)
```

Converts 128 extracted features into ten class scores corresponding to digits 0–9.

##### Q146. What does the trained CNN actually extract from an image?

**Answer:** The following visualization was generated from the trained CNN's first test image and sixth learned filter.

![Actual CNN feature extraction on a handwritten digit](files/Phase6_CNN_Feature_Map.png)

[Phase6_CNN_Feature_Map.png](files/Phase6_CNN_Feature_Map.png)

**Observation:**

1. **Input:** Original grayscale image of digit 5.
2. **Convolution:** The learned filter produces positive and negative responses.
3. **ReLU:** Negative responses become zero.
4. **Max pooling:** The strongest response from each 2 × 2 region is retained.

The diagram shows one of the eight feature maps generated by the CNN.

Run the program with visualization enabled:

```bash
python Phase6_Digits_CNN.py --plot
```

##### Q147. Calculate the total parameters of the implemented CNN.

**Answer:**

**Convolution layer**

\[
(3\times3\times1+1)\times8
\]

\[
=80
\]

**ReLU**

Parameters = 0.

**Max pooling**

Parameters = 0.

**Flatten**

Parameters = 0.

**Fully connected layer**

\[
(128+1)\times10
\]

\[
=1290
\]

Total:

\[
80+1290=\boxed{1370}
\]

| Layer | Output per observation | Parameters |
|---|---|---:|
| Input | 1 × 8 × 8 | 0 |
| Conv2d | 8 × 8 × 8 | 80 |
| ReLU | 8 × 8 × 8 | 0 |
| MaxPool | 8 × 4 × 4 | 0 |
| Flatten | 128 | 0 |
| Linear | 10 | 1,290 |
| **Total** | | **1,370** |

##### Q148. Why did we use CrossEntropyLoss without adding a softmax layer?

**Answer:** PyTorch's `CrossEntropyLoss` expects raw, unnormalized class scores called logits. It handles the required log-softmax calculation internally for this classification task.[3]

Correct:

```python
outputs = model(images)
loss = criterion(outputs, labels)
```

For probability-based interpretation during inference:

```python
probabilities = torch.softmax(outputs, dim=1)
```

Applying softmax before `CrossEntropyLoss` changes the intended loss calculation and can harm training.

##### Q149. Explain the most important five statements in a PyTorch training loop.

**Answer:**

```python
optimizer.zero_grad()

outputs = model(images)

loss = criterion(outputs, labels)

loss.backward()

optimizer.step()
```

| Statement | Purpose |
|---|---|
| `optimizer.zero_grad()` | Clears previously accumulated gradients |
| `model(images)` | Performs forward propagation |
| `criterion()` | Calculates loss |
| `loss.backward()` | Calculates gradients |
| `optimizer.step()` | Updates trainable parameters |

##### Q150. Why do we use `optimizer.zero_grad()`?

**Answer:** PyTorch accumulates gradients by default.

Without clearing previous gradients, the current batch's gradients are added to earlier gradients.

For ordinary mini-batch training, gradients are cleared before each new gradient calculation.

Intentional gradient accumulation is a separate training technique.

##### Q151. Why do we use `model.eval()` and `torch.no_grad()`?

**Answer:**

| `model.eval()` | `torch.no_grad()` |
|---|---|
| Changes the behavior of training-sensitive layers | Disables gradient recording |
| Disables ordinary Dropout behavior | Reduces unnecessary memory usage |
| Uses stored BatchNorm statistics | Avoids building a gradient computation graph |

They serve different purposes and are commonly used together.

```python
model.eval()

with torch.no_grad():
    outputs = model(X_test)
```

##### Q152. Why do we use `argmax(dim=1)`?

**Answer:** The CNN produces ten class scores for each digit image.

`argmax(dim=1)` returns the index containing the highest score for each observation.

```python
import torch

scores = torch.tensor([
    [1.0, 5.0, 2.0],
    [4.0, 1.0, 3.0]
])

print(scores.argmax(dim=1))
```

**Output:**

```text
tensor([1, 0])
```

- First observation → Class 1.
- Second observation → Class 0.

##### Q153. Why did the KNN model achieve higher accuracy than the CNN in these experiments?

**Answer:**

| Model | Test accuracy | Correct predictions |
|---|---:|---:|
| KNN with K = 3 | 98.61% | 355/360 |
| Simple CNN | 96.39% | 347/360 |

Both experiments used the same dataset and stratified split settings.

Possible reasons include:

- Digits is a relatively small dataset.
- Images contain only 8 × 8 pixels.
- Similar handwritten digits can have useful pixel-space distances.
- The CNN contains only one convolution layer.
- Its architecture and training hyperparameters were selected for simplicity.

These results demonstrate that a more complex algorithm does not automatically achieve higher accuracy.

A fair model-selection experiment would compare suitably tuned models using validation data.

---

### 19. CNN Versus Classical Computer Vision

##### Q154. What is the difference between CNN and ANN?

| Fully connected ANN | CNN |
|---|---|
| Connects every input to every neuron in the next Dense layer | Uses local spatial connections |
| Usually flattens image inputs immediately | Preserves spatial structure through feature maps |
| Separate weights for individual connections | Shares convolution weights across positions |
| Can require many image-input parameters | Usually more parameter-efficient for images |
| Suitable for structured data | Suitable for spatial data |
| Limited built-in spatial assumptions | Exploits local spatial relationships |

##### Q155. What is the difference between OpenCV, Haar Cascade and Deep Learning?

**Answer:** This is an important interview distinction identified in your supplied Matrix preparation material.

| OpenCV | Haar Cascade | Deep Learning |
|---|---|---|
| Computer vision library | Classical object detection algorithm | Machine learning approach |
| Provides image and video processing tools | Uses Haar-like features and cascaded classifiers | Uses multilayer neural networks |
| Supports many algorithms | Commonly used for frontal face detection | Supports complex detection and recognition |
| Can run classical and deep models | Relatively lightweight | Computation depends on architecture |

**Interview-ready answer:**

“OpenCV is a computer vision library. Haar Cascade is a classical object detection method available through OpenCV. Deep learning is a broader machine learning approach that can use CNNs to learn visual features automatically. OpenCV can also be used to run deep learning models.”

##### Q156. What is the difference between Haar Cascade and CNN?

| Haar Cascade | CNN |
|---|---|
| Uses predefined Haar-like feature types | Learns convolution filters from data |
| Uses boosted cascade classifiers | Uses neural network layers |
| Often effective for constrained frontal faces | Can learn more varied appearances |
| Lightweight implementation | Computation varies by architecture |
| More sensitive to pose and illumination changes | Can be more robust with suitable training |
| Relatively low deployment requirements | May require optimized inference |

##### Q157. Which is better for face detection, Haar Cascade or CNN?

**Answer:**

“For face detection under varied lighting, angles and backgrounds, I would generally prefer a suitable CNN-based detector because it can learn more complex facial patterns. Haar Cascade remains useful when the environment is controlled, the system has limited resources or a simple offline implementation is sufficient. I would compare both approaches using detection accuracy, missed faces, false detections and inference time on the target device.”

##### Q158. If deep learning approaches are more accurate, why is Haar Cascade still used?

**Answer:**

- Simple implementation.
- Pretrained classifiers are readily available.
- Can run on CPUs.
- Low memory requirements in many basic applications.
- Suitable for controlled environments.
- Useful for educational projects and prototypes.
- May satisfy application requirements without a complex deployment setup.

##### Q159. What can be detected using Haar Cascade?

**Answer:** With suitable trained cascade classifiers, it can detect:

- Frontal faces.
- Profile faces.
- Eyes.
- Smiles.
- Upper bodies.
- Full bodies.
- Vehicles.
- Other objects represented by appropriate trained classifiers.

A face cascade detects a face region. Identity recognition requires an additional recognition algorithm.

##### Q160. What is the difference between Haar Cascade, LBPH and CNN?

| Haar Cascade | LBPH | CNN |
|---|---|---|
| Commonly used for face detection | Commonly used for face recognition | Can perform detection or recognition |
| Haar-like rectangular features | Local Binary Pattern Histograms | Learned convolution features |
| Produces bounding boxes | Produces identity and distance | Can produce boxes, classes or embeddings |
| Classical computer vision | Classical feature-based recognition | Deep learning |

##### Q161. Did your Advanced Face Recognition System use CNN?

**Answer:**

“Based on my project's implementation, the detection and recognition pipeline uses OpenCV's Haar Cascade and LBPH algorithms.

Haar Cascade detects facial regions in grayscale images. The detected face is preprocessed and passed to the LBPH recognizer, which predicts an identity and returns a distance. The application then applies its recognition threshold to decide whether to accept the identity.

CNN-based detection and facial embeddings are possible improvements that I could evaluate separately.”

Your actual source code contains:

```python
cv2.CascadeClassifier(...)
```

```python
FACE_CASCADE.detectMultiScale(...)
```

```python
cv2.face.LBPHFaceRecognizer_create()
```

```python
predicted_id, distance = model.predict(...)
```

The CNN exercise in this phase is separate from that existing implementation.

##### Q162. Is the confidence value in your LBPH project equivalent to a CNN probability?

**Answer:** No.

Your project's recognition endpoint converts the LBPH distance using:

```python
confidence = max(
    0,
    int(100 * (1 - float(distance) / 300))
)
```

Suppose LBPH distance = 60.

\[
Confidence=100\left(1-\frac{60}{300}\right)
\]

\[
=100(0.8)=80
\]

\[
\boxed{Confidence=80}
\]

This is a manually defined similarity-style score.

It should not be interpreted as a statistically calibrated 80% probability that the identity is correct.

---

### 20. Matrix Comsec-Oriented CNN Interview Questions

These are supplementary interview topics based on your preparation material and Matrix's documented video surveillance applications. The official assessment guide explicitly includes neural network fundamentals and activation functions. The historical interview reports could not be independently reopened, so their questions are treated as practice topics.

Matrix's product catalogue describes SATATYA video surveillance, SAMAS, vehicle detection, tripwire and intrusion analytics.[4]

##### Q163. How can CNN be used in a CCTV surveillance system?

**Answer:**

1. Capture video frames from a camera.
2. Resize and normalize each frame.
3. Pass frames through a trained object detection model.
4. Detect people, vehicles or other relevant objects.
5. Track objects across consecutive frames.
6. Apply application-specific rules.
7. Generate alerts when predefined conditions are satisfied.

Applications include:

- Unauthorized entry detection.
- Person counting.
- Vehicle detection.
- Restricted-area monitoring.
- Loitering detection.

##### Q164. What is the difference between image classification, object detection and image segmentation?

| Image classification | Object detection | Image segmentation |
|---|---|---|
| Identifies what is present | Identifies what and where | Identifies relevant pixels |
| Produces class labels | Produces bounding boxes and labels | Produces pixel-level masks |
| Example — Person | Example — Three detected people | Example — Exact person regions |

For CCTV intrusion monitoring, object detection provides useful spatial information for determining whether a person enters a restricted region.

##### Q165. Can a simple CNN classifier directly perform object detection?

**Answer:** An ordinary image classifier produces class scores for the supplied image.

Object detection additionally requires localization.

A CNN-based detection architecture can include:

- Feature extraction backbone.
- Bounding-box prediction.
- Object classification.
- Confidence scores.
- Duplicate detection handling where applicable.

Examples of detection architectures include YOLO, SSD and Faster R-CNN.

##### Q166. How would you implement tripwire detection using computer vision?

**Answer:**

1. Define a virtual line in the camera image.
2. Detect people or vehicles.
3. Assign tracking IDs.
4. Store their previous and current positions.
5. Determine whether a tracked object crosses the line.
6. Check the permitted direction.
7. Generate an event for the crossing.

CNN-based detection identifies the objects. Tracking and geometric logic determine whether a crossing occurred.

##### Q167. How would you implement loitering detection?

**Answer:**

1. Define a monitored region.
2. Detect people entering the region.
3. Track each detected person.
4. Record their entry time.
5. Calculate how long they remain inside.
6. Generate an alert if the configured duration is exceeded.

Important challenges include occlusion, temporary detection failures and tracking-ID changes.

##### Q168. How can CNN be used for Automatic Number Plate Recognition?

**Answer:**

A typical ANPR pipeline includes:

1. Detect vehicles.
2. Locate number plates.
3. Crop the plate region.
4. Correct orientation and perspective.
5. Improve image quality where needed.
6. Recognize characters using OCR.
7. Validate the recognized number format.
8. Store the number and timestamp.

CNNs can contribute to plate detection and character recognition.

##### Q169. What is Edge AI?

**Answer:** Edge AI means executing AI models close to the source of data, such as a camera, local server or embedded device.

**Advantages:**

- Lower network dependency.
- Reduced transmission bandwidth.
- Faster local responses.
- Potential privacy benefits.
- Continued local processing during connectivity interruptions.

**Limitations:**

- Limited memory.
- Limited processing power.
- Power and thermal constraints.
- Model optimization requirements.

##### Q170. Which CNN architecture would you select for a resource-constrained security camera?

**Answer:**

“I would begin by evaluating a lightweight architecture such as MobileNet or an efficient object detection model with a lightweight backbone. I would benchmark its detection accuracy, inference latency, memory usage and power consumption on the target hardware. The final selection would depend on whether it meets the required detection quality and frame-processing rate.”

##### Q171. How can we optimize a CNN for real-time applications?

**Answer:**

| Technique | Purpose |
|---|---|
| Lightweight architecture | Reduce computation |
| Quantization | Use lower-precision numerical representations |
| Pruning | Remove less useful model components |
| Knowledge distillation | Train a smaller model using a larger teacher |
| Input resizing | Reduce processed pixels |
| Hardware acceleration | Improve inference speed |
| Frame sampling | Reduce unnecessary processing |
| Object tracking | Reuse temporal information between detections |

Each optimization should be evaluated against accuracy and latency requirements.

##### Q172. A CNN requires 50 milliseconds to process one frame. What is its approximate FPS?

**Answer:**

\[
FPS=\frac{1000}{Time\ in\ milliseconds}
\]

\[
FPS=\frac{1000}{50}
\]

\[
\boxed{FPS=20}
\]

This assumes sequential inference and excludes additional video decoding, preprocessing and postprocessing time.

##### Q173. A camera requires 25 FPS. What is the maximum average processing time per frame?

**Answer:**

\[
Time=\frac{1000}{FPS}
\]

\[
=\frac{1000}{25}
\]

\[
\boxed{40\ milliseconds}
\]

For sequential processing, the complete processing pipeline should average 40 milliseconds or less per frame.

---

### 21. CNN Debugging and Output-Prediction Questions

##### Q174. Why does a CNN produce an input channel mismatch error?

**Incorrect code:**

```python
import torch
from torch import nn

model = nn.Conv2d(3, 8, 3)

X = torch.randn(32, 1, 28, 28)

output = model(X)
```

**Error:**

```text
RuntimeError: Expected input to have 3 channels,
but got 1 channel instead
```

**Cause:** The convolution layer expects RGB images, but the supplied images are grayscale.

**Correct code:**

```python
import torch
from torch import nn

model = nn.Conv2d(1, 8, 3)

X = torch.randn(32, 1, 28, 28)

output = model(X)

print(output.shape)
```

**Output:**

```text
torch.Size([32, 8, 26, 26])
```

##### Q175. Why does a CNN produce a matrix multiplication shape error?

**Incorrect code:**

```python
model = nn.Sequential(
    nn.Conv2d(1, 8, 3, padding=1),
    nn.MaxPool2d(2),
    nn.Flatten(),
    nn.Linear(64, 10)
)
```

For an 8 × 8 grayscale input:

\[
8\times8\times8
\]

After pooling:

\[
8\times4\times4=128
\]

The Dense layer expects 64 features, but it receives 128.

**Correct code:**

```python
import torch
from torch import nn

model = nn.Sequential(
    nn.Conv2d(1, 8, 3, padding=1),
    nn.MaxPool2d(2),
    nn.Flatten(),
    nn.Linear(128, 10)
)

X = torch.zeros(32, 1, 8, 8)

print(model(X).shape)
```

**Output:**

```text
torch.Size([32, 10])
```

##### Q176. Predict the output.

```python
import numpy as np

x = np.array([-5, -1, 0, 2, 7])

print(np.maximum(0, x))
```

**Answer:**

```text
[0 0 0 2 7]
```

ReLU replaces negative inputs with zero.

##### Q177. Predict the output.

```python
import numpy as np

x = np.array([0.0])

print(1 / (1 + np.exp(-x)))
```

**Answer:**

```text
[0.5]
```

\[
\sigma(0)=\frac{1}{1+1}=0.5
\]

##### Q178. Predict the output.

```python
import torch
from torch import nn

X = torch.randn(16, 3, 32, 32)

layer = nn.Conv2d(
    3, 16,
    kernel_size=3,
    stride=1,
    padding=1
)

print(layer(X).shape)
```

**Answer:**

```text
torch.Size([16, 16, 32, 32])
```

- Batch size = 16.
- Output filters = 16.
- Spatial dimensions remain 32 × 32.

##### Q179. Predict the output.

```python
import torch
from torch import nn

X = torch.randn(8, 16, 28, 28)

pool = nn.MaxPool2d(2)

print(pool(X).shape)
```

**Answer:**

```text
torch.Size([8, 16, 14, 14])
```

Pooling halves the height and width while preserving batch size and channel count.

##### Q180. Predict the output.

```python
import torch
from torch import nn

X = torch.randn(32, 8, 4, 4)

flatten = nn.Flatten()

print(flatten(X).shape)
```

**Answer:**

```text
torch.Size([32, 128])
```

\[
8\times4\times4=128
\]

##### Q181. Predict the output.

```python
from torch import nn

layer = nn.Linear(10, 5)

total = sum(
    p.numel()
    for p in layer.parameters()
)

print(total)
```

**Answer:**

```text
55
```

Weights:

\[
10\times5=50
\]

Biases:

\[
5
\]

Total:

\[
\boxed{55}
\]

---

### 22. High-Priority Technical MCQs

##### Q182. Which activation function produces output between 0 and 1?

A. ReLU 
B. Sigmoid 
C. Tanh 
D. Linear

**Correct answer: B. Sigmoid**

Sigmoid maps finite real inputs into the interval (0,1).

##### Q183. What is the value of sigmoid at zero?

A. 0 
B. 1 
C. 0.5 
D. −1

**Correct answer: C. 0.5**

\[
\sigma(0)=\frac{1}{1+e^0}=0.5
\]

##### Q184. Which activation function is zero-centered and has an output range between −1 and 1?

A. Tanh 
B. ReLU 
C. Sigmoid 
D. Softmax

**Correct answer: A. Tanh**

Tanh produces both positive and negative outputs.

##### Q185. Which activation function is commonly used for mutually exclusive multiclass classification probabilities?

A. Step 
B. ReLU 
C. Softmax 
D. Linear

**Correct answer: C. Softmax**

It converts class scores into a probability distribution whose values sum to one.

##### Q186. Which algorithm calculates gradients through a neural network?

A. K-Means 
B. Backpropagation 
C. PCA 
D. Max pooling

**Correct answer: B. Backpropagation**

Backpropagation uses the chain rule to calculate gradients.

##### Q187. Which problem cannot be solved by a single classical perceptron?

A. AND 
B. OR 
C. NAND 
D. XOR

**Correct answer: D. XOR**

XOR is not linearly separable.

##### Q188. Which technique randomly disables neuron activations during training?

A. Padding 
B. Dropout 
C. Flattening 
D. Convolution

**Correct answer: B. Dropout**

Dropout helps reduce overfitting.

##### Q189. Which optimizer uses moving averages of gradients and squared gradients?

A. KNN 
B. Plain Gradient Descent 
C. Adam 
D. PCA

**Correct answer: C. Adam**

Adam performs adaptive moment estimation.

##### Q190. Which technique helps control exploding gradients?

A. Increasing learning rate 
B. Gradient clipping 
C. Increasing image resolution 
D. Removing all biases

**Correct answer: B. Gradient clipping**

It limits excessive gradient magnitude.

##### Q191. Which CNN operation extracts local spatial features?

A. Convolution 
B. Flattening 
C. Softmax 
D. Dropout

**Correct answer: A. Convolution**

Convolution applies learnable filters across local image regions.

##### Q192. How many trainable parameters are present in a standard max pooling layer?

A. 1 
B. 2 
C. 4 
D. 0

**Correct answer: D. 0**

Max pooling selects existing values without learning weights.

##### Q193. What is the output of a 3 × 3 convolution on a 7 × 7 input with stride 1 and padding 0?

A. 7 × 7 
B. 5 × 5 
C. 4 × 4 
D. 3 × 3

**Correct answer: B. 5 × 5**

\[
\frac{7-3}{1}+1=5
\]

##### Q194. A convolution layer contains ten filters of size 3 × 3. The input has three channels. How many trainable parameters are present, including biases?

A. 90 
B. 270 
C. 280 
D. 300

**Correct answer: C. 280**

\[
(3\times3\times3+1)\times10=280
\]

##### Q195. What determines the number of output feature maps in an ordinary convolution layer?

A. Input image height 
B. Number of filters 
C. Stride 
D. Padding

**Correct answer: B. Number of filters**

Each output filter produces one feature map.

##### Q196. Which operation converts feature maps into a one-dimensional vector per observation?

A. Pooling 
B. Convolution 
C. Flattening 
D. Normalization

**Correct answer: C. Flattening**

Flattening rearranges multidimensional features into a vector.

##### Q197. Which architecture introduced residual shortcut connections as its central design?

A. VGG 
B. ResNet 
C. Basic MLP 
D. LeNet

**Correct answer: B. ResNet**

Residual connections provide additional paths for information and gradients.

##### Q198. Which architecture is particularly associated with depthwise separable convolutions and mobile deployment?

A. VGG16 
B. MobileNet 
C. Basic RNN 
D. LSTM

**Correct answer: B. MobileNet**

Depthwise separable convolutions reduce computation.

##### Q199. Which layer generally has the highest parameter count in a traditional CNN containing large flattened feature maps?

A. ReLU 
B. Max Pooling 
C. Fully connected layer 
D. Dropout

**Correct answer: C. Fully connected layer**

Every input feature connects to every output neuron in that layer.

##### Q200. Which statement about CNN is correct?

A. Every filter is manually designed. 
B. CNNs cannot process grayscale images. 
C. CNN filters share weights across spatial positions. 
D. Pooling always increases image dimensions.

**Correct answer: C. CNN filters share weights across spatial positions.**

Parameter sharing makes CNNs efficient for spatial feature extraction.

---

### 23. Important Direct Technical Interview Answers

##### Q201. What is CNN and how does it work?

**Answer:**

“A Convolutional Neural Network is a deep learning architecture mainly used for image processing. It applies learnable filters over an image to extract features such as edges, textures and shapes. ReLU introduces nonlinearity, and pooling reduces spatial dimensions. Deeper layers combine simpler features into more complex representations. Finally, a classification layer generates predictions. During training, backpropagation calculates gradients and an optimizer updates the filter weights.”

##### Q202. Explain convolution in simple words.

**Answer:**

“Convolution means moving a small filter across an image. At every position, we multiply the filter values with the corresponding image pixels and add the results. This produces a feature map showing where a particular pattern is present. During CNN training, the network automatically learns useful filter values.”

##### Q203. Why do we use ReLU after convolution?

**Answer:**

“Convolution is an affine operation when a bias is included. ReLU introduces nonlinearity so that multiple layers can learn complex image patterns. It also keeps positive gradients simple and helps reduce the vanishing gradient problem associated with saturating activation functions.”

##### Q204. Why do we use pooling after convolution?

**Answer:**

“Pooling reduces the height and width of feature maps while retaining important information. This reduces computation and activation memory. Max pooling is useful when we want to retain the strongest feature response from a small region.”

##### Q205. How would you improve your existing face recognition project using Deep Learning?

**Answer:**

“I would first establish the performance of the existing Haar Cascade and LBPH pipeline using an independent evaluation dataset.

Then I would evaluate a pretrained deep learning face detector and a face embedding model. The detector would locate faces, and the embedding model would convert each aligned face into a numerical feature vector.

During registration, I would store suitable reference embeddings. During recognition, I would compare the incoming embedding against registered embeddings using a similarity measure such as cosine similarity.

I would select the acceptance threshold using validation data and compare the new implementation with the existing system using false acceptance rate, false rejection rate, recognition performance, inference latency and memory consumption.”

##### Q206. What is the most important difference between a traditional image processing algorithm and a CNN?

**Answer:**

“In traditional image processing, we commonly define the feature extraction operations ourselves, such as edge filters, Haar-like features or Local Binary Patterns. In a CNN, the network learns useful filters directly from training examples. This allows CNNs to learn more complex visual representations, although training and deployment can require additional data and computational resources.”

##### Q207. How would you explain the entire neural network training process in an interview?

**Answer:**

“First, I prepare the training data and initialize the model's weights and biases. During forward propagation, the network processes inputs through its layers and generates predictions. A loss function measures the prediction error. Backpropagation uses the chain rule to calculate gradients for each trainable parameter. An optimizer such as SGD or Adam updates the parameters to reduce loss. This process repeats across batches and epochs. I monitor validation performance to control overfitting and finally evaluate the selected model using independent test data.”

**Sources:**

1. [Conv2d](https://docs.pytorch.org/docs/2.16/generated/torch.nn.Conv2d.html?utm_source=chatgpt.com) (PyTorch 2.16 documentation)
2. [Getting started with Keras](https://keras.io/getting_started/?utm_source=chatgpt.com) (keras.io)
3. [CrossEntropyLoss](https://docs.pytorch.org/docs/2.16/generated/torch.nn.CrossEntropyLoss.html?utm_source=chatgpt.com) (PyTorch 2.16 documentation)
4. [MATRIX SATATYA: THREE DIMENSIONAL SECURITY](https://www.matrixcomsec.com/wp-content/uploads/2024/03/Matrix-IPVS-Product-Catalog.pdf?utm_source=chatgpt.com#page=12) (matrixcomsec.com)
5. [Keras: The high-level API for TensorFlow  |  TensorFlow Core](https://www.tensorflow.org/guide/keras?utm_source=chatgpt.com) (tensorflow.org)

---

## #13 · User · 12/21/2026, 6:19:06 PM

Start Next Phase

---

## #14 · ChatGPT · 12/21/2026, 6:22:40 PM · gpt-6.3-astra-wm

### Phase 7 — General Aptitude and Solved Assessment

### 1. Percentages

##### Q1. What is percentage?

**Answer:** Percentage represents a quantity as a fraction of 100.

\[
Percentage=\frac{Obtained\ Value}{Total\ Value}\times100
\]

Example:

A student scores 360 out of 450.

\[
Percentage=\frac{360}{450}\times100
\]

\[
\boxed{80\%}
\]

##### Q2. What are the important fraction-to-percentage conversions?

| Fraction | Percentage |
|---|---:|
| 1/2 | 50% |
| 1/3 | 33.33% |
| 2/3 | 66.67% |
| 1/4 | 25% |
| 3/4 | 75% |
| 1/5 | 20% |
| 2/5 | 40% |
| 3/5 | 60% |
| 4/5 | 80% |
| 1/6 | 16.67% |
| 1/7 | 14.29% |
| 1/8 | 12.5% |
| 3/8 | 37.5% |
| 5/8 | 62.5% |
| 7/8 | 87.5% |
| 1/9 | 11.11% |
| 1/10 | 10% |
| 1/11 | 9.09% |
| 1/12 | 8.33% |
| 1/16 | 6.25% |
| 1/20 | 5% |
| 1/25 | 4% |
| 1/40 | 2.5% |
| 1/50 | 2% |

##### Q3. Find 12.5% of 640.

**Answer:**

Shortcut:

\[
12.5\%=\frac18
\]

\[
640\times\frac18=\boxed{80}
\]

##### Q4. Find 35% of 240 without a calculator.

**Answer:**

Break 35% into 30% and 5%.

\[
10\%\text{ of }240=24
\]

\[
30\%=72
\]

\[
5\%=12
\]

\[
35\%=72+12=\boxed{84}
\]

##### Q5. What is the percentage interchange shortcut?

**Answer:**

\[
\boxed{x\%\text{ of }y=y\%\text{ of }x}
\]

Example:

Find 48% of 25.

\[
48\%\text{ of }25=25\%\text{ of }48
\]

\[
=\frac{48}{4}=\boxed{12}
\]

##### Q6. A salary increases from ₹20,000 to ₹25,000. Calculate the percentage increase.

**Answer:**

\[
Percentage\ Increase=
\frac{New-Original}{Original}\times100
\]

\[
=\frac{25000-20000}{20000}\times100
\]

\[
=\frac{5000}{20000}\times100
\]

\[
\boxed{25\%}
\]

##### Q7. A product's price decreases from ₹800 to ₹600. Calculate the percentage decrease.

**Answer:**

\[
Percentage\ Decrease=
\frac{Original-New}{Original}\times100
\]

\[
=\frac{800-600}{800}\times100
\]

\[
\boxed{25\%}
\]

##### Q8. A price increases by 20% and then decreases by 20%. Find the net change.

**Answer:**

Successive percentage formula:

\[
Net\ Change=a+b+\frac{ab}{100}
\]

Use negative values for decreases.

\[
=20-20+\frac{20(-20)}{100}
\]

\[
=-4\%
\]

**Answer: 4% decrease.**

Shortcut for equal increase and decrease:

\[
\boxed{Net\ Decrease=\frac{x^2}{100}\%}
\]

##### Q9. A number increases by 20% and then by 10%. Find the total percentage increase.

**Answer:**

\[
20+10+\frac{20\times10}{100}
\]

\[
=30+2
\]

\[
\boxed{32\%}
\]

##### Q10. A is 25% more than B. By what percentage is B less than A?

**Answer:**

Assume:

\[
B=100,\quad A=125
\]

Difference = 25.

\[
\frac{25}{125}\times100=\boxed{20\%}
\]

Shortcut:

\[
\boxed{\frac{x}{100+x}\times100}
\]

##### Q11. A number is reduced by 20% and becomes 400. Find the original number.

**Answer:**

Remaining percentage:

\[
100-20=80\%
\]

\[
Original=\frac{400\times100}{80}
\]

\[
\boxed{500}
\]

##### Q12. A model's accuracy increases from 80% to 90%. Calculate the percentage improvement.

**Answer:**

Absolute improvement:

\[
90-80=10\text{ percentage points}
\]

Relative improvement:

\[
\frac{90-80}{80}\times100
\]

\[
\boxed{12.5\%}
\]

The error rate decreased from 20% to 10%, representing a 50% relative error reduction.

---

### 2. Ratios and Proportions

##### Q13. What is a ratio?

**Answer:** A ratio compares two quantities through division.

\[
a:b=\frac{a}{b}
\]

Example:

\[
24:36
\]

Divide both numbers by their HCF, 12.

\[
\boxed{2:3}
\]

##### Q14. What is a proportion?

**Answer:** A proportion states that two ratios are equal.

\[
a:b=c:d
\]

Therefore:

\[
\boxed{ad=bc}
\]

Example:

\[
3:5=12:x
\]

\[
3x=5\times12
\]

\[
\boxed{x=20}
\]

##### Q15. Divide ₹1,200 in the ratio 2:3:5.

**Answer:**

Total parts:

\[
2+3+5=10
\]

One part:

\[
1200/10=120
\]

Individual shares:

- First = \(2\times120=₹240\).
- Second = \(3\times120=₹360\).
- Third = \(5\times120=₹600\).

\[
\boxed{₹240,\ ₹360,\ ₹600}
\]

##### Q16. If A:B = 2:3 and B:C = 4:5, find A:B:C.

**Answer:**

Make the common value B equal in both ratios.

LCM of 3 and 4 = 12.

Multiply the first ratio by 4:

\[
A:B=8:12
\]

Multiply the second ratio by 3:

\[
B:C=12:15
\]

Therefore:

\[
\boxed{A:B:C=8:12:15}
\]

##### Q17. Two numbers are in the ratio 5:3 and their difference is 40. Find the numbers.

**Answer:**

Difference in parts:

\[
5-3=2
\]

One part:

\[
40/2=20
\]

Numbers:

\[
5\times20=100
\]

\[
3\times20=60
\]

\[
\boxed{100,\ 60}
\]

##### Q18. The ratio of boys to girls is 3:2. What percentage of the students are girls?

**Answer:**

Total parts = 5.

\[
Girls\ Percentage=\frac25\times100
\]

\[
\boxed{40\%}
\]

##### Q19. What is the difference between direct and inverse proportion?

| Direct proportion | Inverse proportion |
|---|---|
| Increasing one quantity increases the other | Increasing one quantity decreases the other |
| \(x/y=k\) | \(xy=k\) |
| Number of items and total cost | Workers and time for fixed work |

##### Q20. Eight workers complete a task in 15 days. How many days will 12 equally efficient workers require?

**Answer:**

Workers and days are inversely proportional.

\[
W_1D_1=W_2D_2
\]

\[
8\times15=12\times D_2
\]

\[
D_2=\frac{120}{12}
\]

\[
\boxed{10\ days}
\]

---

### 3. Averages

##### Q21. What is the formula for average?

**Answer:**

\[
\boxed{Average=\frac{Sum\ of\ observations}{Number\ of\ observations}}
\]

Other useful forms:

\[
Sum=Average\times Count
\]

\[
Count=\frac{Sum}{Average}
\]

##### Q22. Find the average of 12, 18, 20, 25 and 30.

**Answer:**

\[
Average=\frac{12+18+20+25+30}{5}
\]

\[
=\frac{105}{5}
\]

\[
\boxed{21}
\]

##### Q23. The average of six numbers is 25. Five numbers are 20, 22, 24, 26 and 28. Find the sixth number.

**Answer:**

Total sum:

\[
6\times25=150
\]

Known sum:

\[
20+22+24+26+28=120
\]

Missing number:

\[
150-120=\boxed{30}
\]

##### Q24. The average of 10 students is 60. Another student scoring 82 joins. Find the new average.

**Answer:**

Original total:

\[
10\times60=600
\]

New total:

\[
600+82=682
\]

New average:

\[
\frac{682}{11}=\boxed{62}
\]

Shortcut:

\[
New\ Average=Old\ Average+
\frac{New\ Value-Old\ Average}{New\ Count}
\]

##### Q25. The average of 20 students is 50. A score of 40 is replaced with 80. Find the new average.

**Answer:**

Increase in total:

\[
80-40=40
\]

Increase in average:

\[
40/20=2
\]

\[
\boxed{New\ Average=52}
\]

##### Q26. Find the combined average of two groups.

- Group A contains 30 students with an average of 60.
- Group B contains 20 students with an average of 80.

**Answer:**

Weighted average:

\[
Combined\ Average=
\frac{n_1a_1+n_2a_2}{n_1+n_2}
\]

\[
=\frac{30(60)+20(80)}{50}
\]

\[
=\frac{1800+1600}{50}
\]

\[
\boxed{68}
\]

##### Q27. What is the shortcut for finding the average of consecutive numbers?

**Answer:** For equally spaced numbers:

\[
\boxed{Average=\frac{First+Last}{2}}
\]

Example:

Find the average of integers from 1 to 99.

\[
\frac{1+99}{2}=\boxed{50}
\]

##### Q28. The average of five consecutive odd numbers is 25. Find the numbers.

**Answer:**

For an odd number of equally spaced observations, the average is the middle observation.

Middle number = 25.

\[
\boxed{21,\ 23,\ 25,\ 27,\ 29}
\]

---

### 4. Number Series

##### Q29. How should we identify a number series pattern quickly?

**Answer:** Check the following patterns in order.

1. Addition or subtraction.
2. Multiplication or division.
3. Increasing or decreasing differences.
4. Squares and cubes.
5. Alternating sequences.
6. Multiplication followed by addition or subtraction.
7. Prime numbers.
8. Fibonacci-type patterns.
9. Factorials.

##### Q30. Find the next number in 5, 10, 15, 20, 25,?

**Answer:**

Difference = +5.

\[
25+5=\boxed{30}
\]

##### Q31. Find the next number in 3, 9, 27, 81,?

**Answer:**

Each number is multiplied by 3.

\[
81\times3=\boxed{243}
\]

##### Q32. Find the next number in 2, 6, 12, 20, 30,?

**Answer:**

Differences:

\[
+4,\ +6,\ +8,\ +10
\]

Next difference = +12.

\[
30+12=\boxed{42}
\]

Alternative pattern:

\[
1\times2,\ 2\times3,\ 3\times4,\ldots
\]

##### Q33. Find the next number in 1, 4, 9, 16, 25,?

**Answer:**

Pattern:

\[
1^2,\ 2^2,\ 3^2,\ 4^2,\ 5^2
\]

Next:

\[
6^2=\boxed{36}
\]

##### Q34. Find the next number in 8, 27, 64, 125,?

**Answer:**

Pattern:

\[
2^3,\ 3^3,\ 4^3,\ 5^3
\]

\[
6^3=\boxed{216}
\]

##### Q35. Find the next number in 2, 5, 10, 17, 26,?

**Answer:**

Pattern:

\[
1^2+1,\ 2^2+1,\ 3^2+1,\ 4^2+1,\ 5^2+1
\]

\[
6^2+1=\boxed{37}
\]

##### Q36. Find the next number in 2, 5, 11, 23, 47,?

**Answer:**

Pattern:

\[
Previous\times2+1
\]

\[
47\times2+1=\boxed{95}
\]

##### Q37. Find the next number in 3, 6, 18, 72, 360,?

**Answer:**

Pattern:

\[
\times2,\ \times3,\ \times4,\ \times5
\]

Next:

\[
360\times6=\boxed{2160}
\]

##### Q38. Find the next number in 1, 1, 2, 3, 5, 8, 13,?

**Answer:**

Each number is the sum of the previous two numbers.

\[
8+13=\boxed{21}
\]

This is the Fibonacci sequence.

##### Q39. Find the next number in 2, 3, 5, 7, 11, 13,?

**Answer:** These are consecutive prime numbers.

\[
\boxed{17}
\]

##### Q40. Find the next number in 2, 10, 4, 20, 6, 30,?

**Answer:**

Separate odd and even positions.

- Odd positions — 2, 4, 6, 8.
- Even positions — 10, 20, 30.

\[
\boxed{8}
\]

##### Q41. Find the next number in 100, 96, 87, 71, 46,?

**Answer:**

Differences:

\[
-4,-9,-16,-25
\]

These are consecutive squares.

Next difference:

\[
-36
\]

\[
46-36=\boxed{10}
\]

##### Q42. Find the next number in 1, 2, 6, 24, 120,?

**Answer:**

Pattern:

\[
1!,2!,3!,4!,5!
\]

\[
6!=\boxed{720}
\]

##### Q43. Find the incorrect number in 2, 6, 12, 20, 31, 42.

**Answer:**

Expected pattern:

\[
n(n+1)
\]

Correct series:

\[
2,6,12,20,30,42
\]

\[
\boxed{31\text{ is incorrect. It should be }30}
\]

---

### 5. Letter Series

##### Q44. What are the alphabetical positions of English letters?

**Answer:**

| Letter | Position | Letter | Position |
|---|---:|---|---:|
| A | 1 | N | 14 |
| B | 2 | O | 15 |
| C | 3 | P | 16 |
| D | 4 | Q | 17 |
| E | 5 | R | 18 |
| F | 6 | S | 19 |
| G | 7 | T | 20 |
| H | 8 | U | 21 |
| I | 9 | V | 22 |
| J | 10 | W | 23 |
| K | 11 | X | 24 |
| L | 12 | Y | 25 |
| M | 13 | Z | 26 |

Useful positions to memorize:

- E = 5.
- J = 10.
- O = 15.
- T = 20.
- Y = 25.

Reverse alphabetical position:

\[
\boxed{27-Original\ Position}
\]

##### Q45. Find the next letter in A, C, E, G,?

**Answer:**

Positions:

\[
1,3,5,7
\]

Next position = 9.

\[
\boxed{I}
\]

##### Q46. Find the next letter in A, C, F, J, O,?

**Answer:**

Positions:

\[
1,3,6,10,15
\]

Differences:

\[
+2,+3,+4,+5
\]

Next difference = +6.

\[
15+6=21
\]

\[
\boxed{U}
\]

##### Q47. Find the next letter in Z, X, V, T,?

**Answer:**

Move backward by two letters.

\[
26,24,22,20,18
\]

\[
\boxed{R}
\]

##### Q48. Complete the series AZ, BY, CX, DW,?

**Answer:**

First letters:

\[
A,B,C,D,E
\]

Second letters:

\[
Z,Y,X,W,V
\]

\[
\boxed{EV}
\]

##### Q49. Find the next term in A1, C3, E5, G7,?

**Answer:**

Letters increase by two positions.

Numbers increase by two.

\[
\boxed{I9}
\]

##### Q50. Complete the series B, E, J, Q,?

**Answer:**

Positions:

\[
2,5,10,17
\]

Differences:

\[
+3,+5,+7
\]

Next difference = +9.

\[
17+9=26
\]

\[
\boxed{Z}
\]

---

### 6. Coding and Decoding

##### Q51. If CAT is coded as DBU, how is DOG coded?

**Answer:**

Each letter moves forward one position.

- D → E.
- O → P.
- G → H.

\[
\boxed{EPH}
\]

##### Q52. If CAT is coded as ECV, how is DOG coded?

**Answer:**

Each letter moves forward two positions.

- D → F.
- O → Q.
- G → I.

\[
\boxed{FQI}
\]

##### Q53. If a word is coded using reverse alphabetical positions, how is CODE encoded?

**Answer:**

Opposite alphabet pairs:

| Original | Opposite |
|---|---|
| C | X |
| O | L |
| D | W |
| E | V |

\[
\boxed{XLWV}
\]

Shortcut:

\[
Opposite\ Position=27-Position
\]

##### Q54. If CAT = 24 and DOG = 26, find the code for BAT.

**Answer:**

Add alphabetical positions.

\[
CAT=3+1+20=24
\]

\[
DOG=4+15+7=26
\]

\[
BAT=2+1+20
\]

\[
\boxed{23}
\]

##### Q55. If COMPUTER is coded as RETUPMOC, how is MATRIX coded?

**Answer:** Reverse the word.

\[
MATRIX\rightarrow\boxed{XIRTAM}
\]

##### Q56. If ABC is coded as BDF, how is CAT coded using the same pattern?

**Answer:**

The first letter increases by 1, second by 2 and third by 3.

- C + 1 = D.
- A + 2 = C.
- T + 3 = W.

\[
\boxed{DCW}
\]

##### Q57. In a certain language, the following statements are given.

- `red blue green` = `ka ma pa`
- `blue yellow` = `ma ta`
- `green white` = `pa sa`

Find the code for red.

**Answer:**

Common word between first and second statements = blue.

Common code = ma.

Therefore:

- Blue = ma.
- Green = pa.
- Yellow = ta.
- White = sa.

Remaining code for red:

\[
\boxed{ka}
\]

---

### 7. Blood Relations

##### Q58. What are the important blood relations to remember?

| Relationship | Meaning |
|---|---|
| Father's father | Paternal grandfather |
| Mother's father | Maternal grandfather |
| Father's brother | Paternal uncle |
| Mother's brother | Maternal uncle |
| Father's sister | Paternal aunt |
| Mother's sister | Maternal aunt |
| Brother's son | Nephew |
| Sister's daughter | Niece |
| Uncle's child | Cousin |
| Husband's father | Father-in-law |
| Wife's brother | Brother-in-law |
| Daughter's son | Grandson |

**Shortcut:** Start from the person mentioned at the end of the relationship statement and move backward one relationship at a time.

##### Q59. A is the father of B. B is the mother of C. How is A related to C?

**Answer:**

- B is C's mother.
- A is B's father.

Therefore, A is C's mother's father.

\[
\boxed{Maternal\ Grandfather}
\]

##### Q60. Pointing to a boy, Riya says, “He is the son of my mother's only daughter.” How is the boy related to Riya?

**Answer:**

Riya is female.

Her mother's only daughter = Riya.

The boy is Riya's son.

\[
\boxed{Son}
\]

##### Q61. Pointing to a girl, Rahul says, “She is the daughter of my father's only son.” How is the girl related to Rahul?

**Answer:**

Rahul is male.

Rahul's father's only son = Rahul.

Therefore:

\[
\boxed{Daughter}
\]

##### Q62. A is the brother of B. B is the sister of C. How is C related to A?

**Answer:**

C is A's sibling.

The gender of C is unknown.

\[
\boxed{Brother\ or\ Sister}
\]

The exact gender-specific relationship cannot be determined.

##### Q63. A is the sister of B. B is the father of C. How is A related to C?

**Answer:**

A is the sister of C's father.

\[
\boxed{Paternal\ Aunt}
\]

##### Q64. If A + B means A is the mother of B and A × B means A is the brother of B, what is the relationship between P and R in P × Q + R?

**Answer:**

- P × Q → P is Q's brother.
- Q + R → Q is R's mother.

Therefore, P is the brother of R's mother.

\[
\boxed{Maternal\ Uncle}
\]

---

### 8. Direction-Based Questions

##### Q65. What are the important direction rules?

**Answer:**

| Current direction | Left turn | Right turn |
|---|---|---|
| North | West | East |
| East | North | South |
| South | East | West |
| West | South | North |

Coordinate shortcut:

- North → \(+y\).
- South → \(-y\).
- East → \(+x\).
- West → \(-x\).

Shortest distance:

\[
\boxed{Distance=\sqrt{x^2+y^2}}
\]

##### Q66. A person walks 3 km east and 4 km north. Find the shortest distance from the starting point.

**Answer:**

\[
Distance=\sqrt{3^2+4^2}
\]

\[
=\sqrt{9+16}
\]

\[
=\sqrt{25}
\]

\[
\boxed{5\text{ km Northeast}}
\]

##### Q67. A person walks 10 m north, 6 m east and 10 m south. Where is the person now?

**Answer:**

North and south movements cancel.

Remaining movement = 6 m east.

\[
\boxed{6\text{ m East}}
\]

##### Q68. A person faces north, turns right, then right again, then left. Which direction is the person facing?

**Answer:**

- North → Right → East.
- East → Right → South.
- South → Left → East.

\[
\boxed{East}
\]

##### Q69. A man walks 8 km north and 6 km west. Find the distance and direction from the starting point.

**Answer:**

\[
Distance=\sqrt{8^2+6^2}
\]

\[
=\sqrt{64+36}
\]

\[
=\sqrt{100}
\]

\[
\boxed{10\text{ km Northwest}}
\]

##### Q70. A person walks 12 m east, 5 m north, 4 m west and 11 m south. Find the shortest distance from the starting point.

**Answer:**

Net east movement:

\[
12-4=8
\]

Net south movement:

\[
11-5=6
\]

Distance:

\[
\sqrt{8^2+6^2}=10
\]

\[
\boxed{10\text{ m Southeast}}
\]

##### Q71. Which Pythagorean triplets should be memorized?

| First side | Second side | Hypotenuse |
|---:|---:|---:|
| 3 | 4 | 5 |
| 5 | 12 | 13 |
| 6 | 8 | 10 |
| 7 | 24 | 25 |
| 8 | 15 | 17 |
| 9 | 12 | 15 |
| 12 | 16 | 20 |
| 20 | 21 | 29 |

These are useful for solving direction and distance questions without a calculator.

---

### 9. Logical Reasoning

#### Syllogism

##### Q72. What is syllogism?

**Answer:** Syllogism involves determining whether a conclusion logically follows from given statements.

| Statement | Meaning |
|---|---|
| All A are B | Every A belongs to B |
| No A is B | A and B have no common elements |
| Some A are B | At least one element belongs to both |
| Some A are not B | At least one A lies outside B |

Use only the information provided.

##### Q73. Statements — All dogs are animals. All animals are living beings. Conclusion — All dogs are living beings. Does it follow?

**Answer:** Yes.

Every dog is an animal, and every animal is a living being.

Therefore:

\[
\boxed{Conclusion\ follows}
\]

##### Q74. Statements — All engineers are graduates. Some graduates are teachers. Conclusion — Some engineers are teachers. Does it follow?

**Answer:** No.

The graduates who are teachers may belong to a different group from engineers.

\[
\boxed{Conclusion\ does\ not\ necessarily\ follow}
\]

##### Q75. Statements — Some students are programmers. All programmers are logical thinkers. Conclusion — Some students are logical thinkers.

**Answer:** The conclusion follows.

The students who are programmers must also be logical thinkers.

##### Q76. Statements — No cats are dogs. All dogs are animals. Conclusion — No cats are animals.

**Answer:** The conclusion does not follow.

Cats can belong to the animal category without belonging to the dog category.

---

#### Ranking and Ordering

##### Q77. A student ranks 12th from the top and 18th from the bottom. Find the total number of students.

**Answer:**

\[
Total=Top\ Rank+Bottom\ Rank-1
\]

\[
=12+18-1
\]

\[
\boxed{29}
\]

##### Q78. In a class of 50 students, Chirag ranks 17th from the top. Find his rank from the bottom.

**Answer:**

\[
Bottom\ Rank=Total-Top\ Rank+1
\]

\[
=50-17+1
\]

\[
\boxed{34th}
\]

##### Q79. A is taller than B. B is taller than C. D is taller than A. Who is the tallest?

**Answer:**

\[
D>A>B>C
\]

\[
\boxed{D}
\]

##### Q80. A ranks 8th and B ranks 19th from the top. How many students are between them?

**Answer:**

\[
Between=19-8-1
\]

\[
\boxed{10}
\]

---

#### Odd One Out and Analogy

##### Q81. Find the odd one out — 2, 3, 5, 7, 9, 11.

**Answer:** 9.

All other numbers are prime.

##### Q82. Find the odd one out — 16, 25, 36, 49, 63, 81.

**Answer:** 63.

All other numbers are perfect squares.

##### Q83. Complete the analogy — Doctor: Hospital:: Teacher: ?

**Answer:** School.

The relationship is profession and workplace.

##### Q84. Complete the analogy — 4: 16:: 7: ?

**Answer:**

\[
4^2=16
\]

\[
7^2=\boxed{49}
\]

---

### 10. Analytical Problem-Solving

##### Q85. In a class of 60 students, 35 know Python, 30 know Java and 15 know both. How many know neither?

**Answer:**

Use the inclusion-exclusion formula.

\[
n(A\cup B)=n(A)+n(B)-n(A\cap B)
\]

\[
=35+30-15
\]

\[
=50
\]

Neither:

\[
60-50=\boxed{10}
\]

##### Q86. Using the previous question, how many students know only Python?

**Answer:**

\[
Only\ Python=Python-Both
\]

\[
35-15=\boxed{20}
\]

Similarly, only Java:

\[
30-15=\boxed{15}
\]

##### Q87. Four people A, B, C and D sit in a row facing north. A sits immediately left of B, C sits immediately right of B, and D sits immediately left of A. Find the arrangement.

**Answer:**

- A is immediately left of B → A, B.
- C is immediately right of B → A, B, C.
- D is immediately left of A → D, A, B, C.

\[
\boxed{D,\ A,\ B,\ C}
\]

##### Q88. The sum of two numbers is 50 and their difference is 10. Find both numbers.

**Answer:**

Shortcut:

\[
Larger=\frac{Sum+Difference}{2}
\]

\[
=\frac{50+10}{2}=30
\]

\[
Smaller=\frac{Sum-Difference}{2}
\]

\[
=\frac{50-10}{2}=20
\]

\[
\boxed{30,\ 20}
\]

##### Q89. A father is three times as old as his son. Their total age is 48. Find their ages.

**Answer:**

Let son's age = \(x\).

Father's age = \(3x\).

\[
x+3x=48
\]

\[
4x=48
\]

\[
x=12
\]

\[
\boxed{Son=12,\ Father=36}
\]

##### Q90. Five machines produce five items in five minutes. How long will 100 identical machines take to produce 100 items?

**Answer:**

Each machine produces one item in five minutes.

Therefore, 100 machines produce 100 items simultaneously in:

\[
\boxed{5\ minutes}
\]

---

### 11. Additional Useful Aptitude Topics

#### Probability

##### Q91. What is the basic probability formula?

**Answer:** When outcomes are equally likely:

\[
P(E)=\frac{Favourable\ Outcomes}{Total\ Outcomes}
\]

Important formulas:

\[
P(\text{Not A})=1-P(A)
\]

\[
P(A\cup B)=P(A)+P(B)-P(A\cap B)
\]

For independent events:

\[
P(A\cap B)=P(A)P(B)
\]

##### Q92. What is the probability of getting an even number when rolling a fair die?

**Answer:**

Possible outcomes:

\[
\{1,2,3,4,5,6\}
\]

Favourable outcomes:

\[
\{2,4,6\}
\]

\[
P=\frac36=\boxed{\frac12}
\]

##### Q93. Two fair coins are tossed. Find the probability of getting exactly one head.

**Answer:**

Sample space:

\[
\{HH,HT,TH,TT\}
\]

Favourable outcomes:

\[
HT,TH
\]

\[
P=\frac24=\boxed{\frac12}
\]

##### Q94. Two fair coins are tossed. Find the probability of getting at least one head.

**Answer:**

Use the complement shortcut.

\[
P(\text{At least one head})=1-P(\text{No heads})
\]

\[
=1-\frac14
\]

\[
\boxed{\frac34}
\]

##### Q95. A bag contains five red balls and three blue balls. Two balls are selected without replacement. Find the probability that both are red.

**Answer:**

First red ball:

\[
P_1=\frac58
\]

Second red ball:

\[
P_2=\frac47
\]

\[
P=\frac58\times\frac47
\]

\[
=\frac{20}{56}
\]

\[
\boxed{\frac5{14}}
\]

---

#### Profit, Loss and Discount

##### Q96. What are the important profit and loss formulas?

**Answer:**

| Quantity | Formula |
|---|---|
| Profit | SP − CP |
| Loss | CP − SP |
| Profit percentage | \(\frac{Profit}{CP}\times100\) |
| Loss percentage | \(\frac{Loss}{CP}\times100\) |
| Selling price with profit | \(CP(1+P/100)\) |
| Selling price with loss | \(CP(1-L/100)\) |
| Discount | MP − SP |
| Discount percentage | \(\frac{Discount}{MP}\times100\) |

CP = Cost price, SP = Selling price, MP = Marked price.

##### Q97. A product is purchased for ₹500 and sold for ₹600. Find the profit percentage.

**Answer:**

\[
Profit=600-500=100
\]

\[
Profit\%=\frac{100}{500}\times100
\]

\[
\boxed{20\%}
\]

##### Q98. A product is sold for ₹720 at a loss of 10%. Find the cost price.

**Answer:**

\[
CP=\frac{SP\times100}{100-Loss\%}
\]

\[
=\frac{720\times100}{90}
\]

\[
\boxed{₹800}
\]

##### Q99. A product has successive discounts of 20% and 10%. Find the effective discount.

**Answer:**

\[
Discount=a+b-\frac{ab}{100}
\]

\[
=20+10-\frac{20\times10}{100}
\]

\[
=30-2
\]

\[
\boxed{28\%}
\]

---

#### Time and Work

##### Q100. What are the basic time and work formulas?

**Answer:**

If A completes work in \(x\) days:

\[
A's\ one\ day\ work=\frac1x
\]

If B completes work in \(y\) days:

\[
B's\ one\ day\ work=\frac1y
\]

Combined completion time:

\[
\boxed{\frac{xy}{x+y}}
\]

##### Q101. A completes a task in 10 days and B completes it in 15 days. How long will they take together?

**Answer:**

\[
Time=\frac{10\times15}{10+15}
\]

\[
=\frac{150}{25}
\]

\[
\boxed{6\ days}
\]

##### Q102. A can complete a task in 12 days and B in 18 days. Find their combined completion time using the LCM method.

**Answer:**

LCM of 12 and 18 = 36.

Assume total work = 36 units.

- A's efficiency = \(36/12=3\) units per day.
- B's efficiency = \(36/18=2\) units per day.

Combined efficiency:

\[
3+2=5
\]

Time:

\[
36/5=\boxed{7.2\ days}
\]

---

#### Speed, Distance and Time

##### Q103. What are the important speed-distance-time formulas?

**Answer:**

\[
Speed=\frac{Distance}{Time}
\]

\[
Distance=Speed\times Time
\]

\[
Time=\frac{Distance}{Speed}
\]

Unit conversion:

\[
km/h\rightarrow m/s:\quad\times\frac5{18}
\]

\[
m/s\rightarrow km/h:\quad\times\frac{18}{5}
\]

Average speed for equal distances:

\[
\boxed{\frac{2xy}{x+y}}
\]

##### Q104. Convert 72 km/h into m/s.

**Answer:**

\[
72\times\frac5{18}
\]

\[
=4\times5
\]

\[
\boxed{20\ m/s}
\]

##### Q105. A person travels 120 km in three hours. Find the speed.

**Answer:**

\[
Speed=\frac{120}{3}
\]

\[
\boxed{40\ km/h}
\]

##### Q106. A person travels equal distances at 30 km/h and 60 km/h. Find the average speed.

**Answer:**

\[
Average\ Speed=\frac{2xy}{x+y}
\]

\[
=\frac{2(30)(60)}{30+60}
\]

\[
=\frac{3600}{90}
\]

\[
\boxed{40\ km/h}
\]

##### Q107. A train 200 m long travels at 72 km/h. How long does it take to cross a pole?

**Answer:**

Convert speed:

\[
72\times\frac5{18}=20\ m/s
\]

Time:

\[
\frac{200}{20}=\boxed{10\ seconds}
\]

---

### 12. Matrix Comsec AI/ML — Complete Solved Assessment

**Representative practice assessment based on your official preparation guidelines. This is an original practice paper, not a verified previous Matrix Comsec examination.**

**Duration: 90 minutes**

| Section | Questions | Suggested time |
|---|---:|---:|
| A — General Aptitude | 15 | 20 minutes |
| B — Technical MCQs and ML Numericals | 24 | 30 minutes |
| C — Programming | 6 | 40 minutes |
| **Total** | **45** | **90 minutes** |

The question counts and time allocation are practice choices. Programming receives greater emphasis consistently with the placement notification.

**Complete solved Jupyter notebook:** [Phase7_Solved_Assessment.ipynb](files/Phase7_Solved_Assessment.ipynb)

The notebook contains all 45 questions, answers, explanations and six programming solutions. All six code examples were executed using Python, and their outputs are saved in the notebook. The environment prevented launching a live Jupyter kernel, so the cells were executed directly and the notebook structure was validated separately.

---

### Section A — General Aptitude

**15 Questions | 20 Minutes**

##### A1. A detection rate increases from 80% to 92%. What is the relative percentage increase?

A. 12% 
B. 15% 
C. 20% 
D. 92%

**Correct answer: B. 15%**

\[
\frac{92-80}{80}\times100
\]

\[
=\frac{12}{80}\times100=\boxed{15\%}
\]

##### A2. After a 20% discount, a camera costs ₹2,400. Find its marked price.

A. ₹2,880 
B. ₹2,920 
C. ₹3,000 
D. ₹3,200

**Correct answer: C. ₹3,000**

\[
MP=\frac{2400\times100}{80}
\]

\[
\boxed{₹3000}
\]

##### A3. A:B = 2:3 and B:C = 4:5. If their total is 350, find C.

A. 80 
B. 120 
C. 140 
D. 150

**Correct answer: D. 150**

Combined ratio:

\[
A:B:C=8:12:15
\]

Total parts:

\[
8+12+15=35
\]

\[
C=\frac{15}{35}\times350=\boxed{150}
\]

##### A4. The average of eight scores is 72. One score was entered as 54 instead of 78. Find the corrected average.

A. 75 
B. 74 
C. 76 
D. 78

**Correct answer: A. 75**

\[
Corrected\ Average=72+\frac{78-54}{8}
\]

\[
=72+3=\boxed{75}
\]

##### A5. Twenty students have an average score of 60, and thirty students have an average score of 80. Find their combined average.

A. 68 
B. 70 
C. 72 
D. 74

**Correct answer: C. 72**

\[
\frac{20(60)+30(80)}{50}
\]

\[
=\frac{3600}{50}=\boxed{72}
\]

##### A6. Find the next number in 3, 8, 18, 38, 78,?

A. 156 
B. 158 
C. 160 
D. 162

**Correct answer: B. 158**

Pattern:

\[
Previous\times2+2
\]

\[
78\times2+2=\boxed{158}
\]

##### A7. Find the next number in 2, 9, 4, 18, 8, 36,?

A. 16 
B. 18 
C. 54 
D. 72

**Correct answer: A. 16**

- Odd positions — 2, 4, 8, 16.
- Even positions — 9, 18, 36.

##### A8. Complete the series AZ, CX, EV, GT,?

A. IR 
B. IS 
C. HR 
D. JR

**Correct answer: A. IR**

- First letter increases by two positions.
- Second letter decreases by two positions.

G → I and T → R.

##### A9. If CLOUD is encoded as ENQWF using a uniform alphabet shift, how is DATA encoded?

A. EBUB 
B. FCWC 
C. FCVC 
D. FCVD

**Correct answer: C. FCVC**

Every letter moves two positions forward.

- D → F.
- A → C.
- T → V.
- A → C.

##### A10. A coding method reverses a word and then shifts each letter forward by one. Which original word produced UBQ?

A. BAT 
B. PAT 
C. TAP 
D. RAT

**Correct answer: B. PAT**

Reverse the operations.

Subtract one position from each letter:

\[
UBQ\rightarrow TAP
\]

Reverse the word:

\[
TAP\rightarrow\boxed{PAT}
\]

##### A11. Nisha says that a girl is the daughter of the only son of Nisha's mother. How is the girl related to Nisha?

A. Sister 
B. Daughter 
C. Cousin 
D. Niece

**Correct answer: D. Niece**

Nisha's mother's only son is her brother.

Her brother's daughter is her niece.

##### A12. A person walks 8 m north, turns right and walks 6 m, then turns right and walks 16 m. Find the shortest distance and direction from the starting point.

A. 10 m Northeast 
B. 14 m Southeast 
C. 10 m Southeast 
D. 8 m South

**Correct answer: C. 10 m Southeast**

Net movement:

- East = 6 m.
- South = 16 − 8 = 8 m.

\[
Distance=\sqrt{6^2+8^2}=\boxed{10}
\]

##### A13. Statements — All cameras are devices. Some devices are wireless. Which conclusion must follow?

A. All cameras are wireless. 
B. Some cameras are wireless. 
C. No camera is wireless. 
D. None of the above.

**Correct answer: D. None of the above.**

The wireless devices may include all, some or none of the cameras. The statements do not establish which case applies.

##### A14. P finishes before Q. R finishes after Q. S finishes before P. Who finishes second if everyone finishes at different times?

A. P 
B. Q 
C. R 
D. S

**Correct answer: A. P**

Order:

\[
S\rightarrow P\rightarrow Q\rightarrow R
\]

##### A15. Out of 60 students, 35 know Python, 28 know SQL and 12 know both. How many know neither?

A. 7 
B. 9 
C. 11 
D. 13

**Correct answer: B. 9**

\[
At\ least\ one=35+28-12=51
\]

\[
Neither=60-51=\boxed9
\]

---

### Section B — AI/ML Technical Assessment

**24 Questions | 30 Minutes**

#### Python MCQs

##### B1. What is the output?

```python
print(-7 // 3)
```

A. −2 
B. −3 
C. 2 
D. 3

**Correct answer: B. −3**

Python floor division rounds toward negative infinity.

\[
-7/3=-2.3333
\]

\[
\lfloor-2.3333\rfloor=-3
\]

##### B2. Predict the output.

```python
print(list(range(2, 10, 3)))
```

A. `[2, 5, 8]` 
B. `[2, 5, 8, 10]` 
C. `[3, 6, 9]` 
D. `[2, 3, 4]`

**Correct answer: A. `[2, 5, 8]`**

- Start = 2.
- Stop = 10, excluded.
- Step = 3.

##### B3. Which object can be used as a dictionary key?

A. `[1, 2]` 
B. `{1, 2}` 
C. `(1, 2)` 
D. `{"x": 1}`

**Correct answer: C. `(1, 2)`**

Dictionary keys must be hashable. A tuple containing integers is hashable.

##### B4. Predict the output.

```python
a = [1, 2]

b = a

b.append(3)

print(a)
```

A. `[1, 2]` 
B. `[1, 2, 3]` 
C. `[3]` 
D. Error

**Correct answer: B. `[1, 2, 3]`**

Both variables refer to the same list.

To create a separate shallow copy:

```python
b = a.copy()
```

---

#### NumPy MCQs

##### B5. What is the resulting shape?

```python
import numpy as np

x = np.arange(24).reshape(2, 3, -1)

print(x.shape)
```

A. `(2, 3, 3)` 
B. `(2, 3, 6)` 
C. `(2, 3, 4)` 
D. Error

**Correct answer: C. `(2, 3, 4)`**

\[
2\times3\times x=24
\]

\[
x=24/6=4
\]

##### B6. Predict the output.

```python
import numpy as np

x = np.array([
    [1, 2],
    [3, 4]
])

print(x.sum(axis=0).tolist())
```

A. `[3, 7]` 
B. `[4, 6]` 
C. `[1, 4]` 
D. `10`

**Correct answer: B. `[4, 6]`**

`axis=0` calculates column-wise sums for a two-dimensional array.

\[
[1+3,\ 2+4]=[4,6]
\]

##### B7. A NumPy array has shape `(4, 3)`. What is the resulting shape after adding an array of shape `(3,)`?

A. `(4, 3)` 
B. `(3, 4)` 
C. `(4,)` 
D. Error

**Correct answer: A. `(4, 3)`**

Broadcasting applies the three values across all four rows.

---

#### Pandas MCQs

##### B8. A DataFrame has index labels 10, 20 and 30. Which statement selects the second row by position?

A. `df.loc[1]` 
B. `df.iloc[20]` 
C. `df.iloc[1]` 
D. `df[1]`

**Correct answer: C. `df.iloc[1]`**

`iloc` uses zero-based integer positions.

The equivalent label-based selection is:

```python
df.loc[20]
```

##### B9. Which expression counts missing values in every column?

A. `df.isna().sum()` 
B. `df.count()` 
C. `df.dropna()` 
D. `df.fillna(0)`

**Correct answer: A. `df.isna().sum()`**

`isna()` produces a boolean mask, and `sum()` counts the True values.

##### B10. Which expression calculates the average salary for each department?

A. `df["salary"].mean()` 
B. `df.groupby("dept")["salary"].sum()` 
C. `df["dept"].count()` 
D. `df.groupby("dept")["salary"].mean()`

**Correct answer: D.**

```python
df.groupby("dept")["salary"].mean()
```

`groupby()` separates the departments, and `mean()` calculates their individual averages.

---

#### AI/ML MCQs

##### B11. Which machine learning approach trains an agent using rewards received from actions?

A. Supervised Learning 
B. Reinforcement Learning 
C. Unsupervised Learning 
D. Dimensionality Reduction

**Correct answer: B. Reinforcement Learning**

An agent interacts with an environment and learns a policy using received rewards.

##### B12. Which algorithm directly predicts a continuous target using a linear relationship?

A. K-Means 
B. Logistic Regression 
C. Linear Regression 
D. KNN Classifier

**Correct answer: C. Linear Regression**

Ordinary Linear Regression fits a linear predictor by minimizing squared residuals.

##### B13. Which algorithm is suitable for estimating whether a transaction belongs to class 0 or class 1?

A. Logistic Regression 
B. PCA 
C. K-Means 
D. Linear interpolation

**Correct answer: A. Logistic Regression**

Binary Logistic Regression uses a sigmoid function to estimate a class probability.

##### B14. Which classifier is generally least affected by changing a feature's unit from metres to centimetres?

A. Euclidean KNN 
B. RBF SVM 
C. Nearest Centroid 
D. Standard Decision Tree

**Correct answer: D. Standard Decision Tree**

Positive unit conversion preserves feature ordering, allowing equivalent threshold splits.

##### B15. What does the standard K-Means objective minimize?

A. Number of classes 
B. Within-cluster sum of squared distances 
C. Classification error 
D. Cross-entropy

**Correct answer: B. Within-cluster sum of squared distances**

\[
WCSS=\sum_{i=1}^{K}\sum_{x\in C_i}\|x-\mu_i\|^2
\]

K-Means attempts to keep observations close to their corresponding centroids.

##### B16. A model has 99% training accuracy and 71% validation accuracy. What is the most likely issue under comparable splits?

A. Overfitting 
B. Underfitting 
C. Perfect generalization 
D. Insufficient epochs necessarily

**Correct answer: A. Overfitting**

The large difference between training and validation performance suggests poor generalization.

##### B17. Which encoding technique is usually suitable for an unordered city feature in a linear model?

A. Alphabetical ranking 
B. Remove every observation 
C. One-Hot Encoding 
D. Replace cities with row IDs

**Correct answer: C. One-Hot Encoding**

Cities generally have no inherent numerical order. One-hot encoding provides separate indicator columns.

##### B18. What does `stratify=y` do in `train_test_split()`?

A. Scales input features 
B. Approximately preserves class proportions 
C. Removes outliers 
D. Makes all classes equally frequent

**Correct answer: B. Approximately preserves class proportions**

If the original class distribution is 80:20, stratification attempts to retain that distribution in both subsets.

##### B19. Which preprocessing sequence prevents standardization leakage?

A. Fit the scaler on the complete dataset. 
B. Fit separate scalers independently on training and testing data. 
C. Fit the scaler only on testing data. 
D. Fit the scaler on training data and transform both datasets using it.

**Correct answer: D.**

```python
X_train = scaler.fit_transform(X_train)

X_test = scaler.transform(X_test)
```

Only training observations determine the scaling statistics.

##### B20. Which activation function converts negative inputs to zero and preserves positive inputs?

A. Sigmoid 
B. Tanh 
C. ReLU 
D. Softmax

**Correct answer: C. ReLU**

\[
ReLU(x)=\max(0,x)
\]

For inputs `[-4, 0, 3]`, the output is `[0, 0, 3]`.

---

#### Machine Learning Numerical Questions

##### B21. Given the following confusion matrix, calculate accuracy, precision, recall and F1-score for class 1.

| Actual / Predicted | 0 | 1 |
|---|---:|---:|
| 0 | 84 | 6 |
| 1 | 2 | 8 |

**Answer:**

- TN = 84.
- FP = 6.
- FN = 2.
- TP = 8.

Total observations = 100.

**Accuracy**

\[
=\frac{TP+TN}{Total}
\]

\[
=\frac{8+84}{100}
\]

\[
\boxed{92\%}
\]

**Precision**

\[
=\frac{TP}{TP+FP}
\]

\[
=\frac8{8+6}
\]

\[
\boxed{57.14\%}
\]

**Recall**

\[
=\frac{TP}{TP+FN}
\]

\[
=\frac8{8+2}
\]

\[
\boxed{80\%}
\]

**F1-score**

\[
=\frac{2TP}{2TP+FP+FN}
\]

\[
=\frac{16}{16+6+2}
\]

\[
=\frac{16}{24}
\]

\[
\boxed{66.67\%}
\]

**Interpretation:** Although accuracy is 92%, the model generates six false alerts among fourteen positive predictions.

##### B22. Apply KNN with K = 3 to classify the new observation (2,2).

| Observation | Coordinates | Class |
|---|---|---|
| P1 | (2,1) | A |
| P2 | (4,2) | B |
| P3 | (4,3) | B |
| P4 | (5,6) | A |

**Answer:**

Euclidean distance:

\[
d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}
\]

Distance from P1:

\[
\sqrt{(2-2)^2+(1-2)^2}=1
\]

Distance from P2:

\[
\sqrt{(4-2)^2+(2-2)^2}=2
\]

Distance from P3:

\[
\sqrt{(4-2)^2+(3-2)^2}=\sqrt5
\]

Distance from P4:

\[
\sqrt{(5-2)^2+(6-2)^2}=5
\]

| Observation | Distance | Class |
|---|---:|---|
| P1 | 1 | A |
| P2 | 2 | B |
| P3 | √5 | B |
| P4 | 5 | A |

Three nearest neighbors:

- A = 1 vote.
- B = 2 votes.

\[
\boxed{Predicted\ Class=B}
\]

**Shortcut:** Compare squared distances \(1,4,5,25\). Square roots are unnecessary when only the ordering is required.

##### B23. Calculate MAE and MSE for the following predictions.

| Actual | Predicted |
|---:|---:|
| 3 | 2 |
| 5 | 6 |
| 9 | 7 |

**Answer:**

| Actual | Predicted | Error | Absolute error | Squared error |
|---:|---:|---:|---:|---:|
| 3 | 2 | 1 | 1 | 1 |
| 5 | 6 | -1 | 1 | 1 |
| 9 | 7 | 2 | 2 | 4 |

MAE:

\[
MAE=\frac{1+1+2}{3}
\]

\[
\boxed{MAE=1.3333}
\]

MSE:

\[
MSE=\frac{1+1+4}{3}
\]

\[
\boxed{MSE=2}
\]

##### B24. A neuron has inputs [2,3], weights [0.5,−1] and bias 1. Calculate the weighted sum and ReLU output. Also calculate the trainable parameters of a fully connected 2 → 3 → 1 network.

**Answer:**

**Weighted sum**

\[
z=w_1x_1+w_2x_2+b
\]

\[
=(0.5)(2)+(-1)(3)+1
\]

\[
=1-3+1=-1
\]

**ReLU output**

\[
ReLU(-1)=\max(0,-1)
\]

\[
\boxed{Output=0}
\]

**Trainable parameters**

Input to hidden layer:

\[
(2+1)\times3=9
\]

Hidden to output layer:

\[
(3+1)\times1=4
\]

Total:

\[
\boxed{13\ parameters}
\]

---

### Section C — Programming Assessment

**6 Questions | 40 Minutes**

| Question | Topic | Suggested time |
|---|---|---:|
| C1 | NumPy output prediction | 3 minutes |
| C2 | Pandas debugging | 4 minutes |
| C3 | Python problem-solving | 5 minutes |
| C4 | ML evaluation from scratch | 7 minutes |
| C5 | Data preprocessing | 9 minutes |
| C6 | End-to-end ML implementation | 12 minutes |

---

#### C1. NumPy Output Prediction

##### Predict the output of the following program.

```python
import numpy as np

x = np.arange(1, 13).reshape(3, 4)

part = x[:, 1:3]

part[0, 0] = 20

print(x[0])

print(part.sum(axis=0))

print(x[x % 3 == 0])
```

**Answer:**

```text
[ 1 20  3  4]
[36 21]
[ 3  6  9 12]
```

**Step-by-step explanation:**

Initially:

```text
[[ 1  2  3  4]
 [ 5  6  7  8]
 [ 9 10 11 12]]
```

The following statement selects the second and third columns.

```python
part = x[:, 1:3]
```

Result:

```text
[[ 2  3]
 [ 6  7]
 [10 11]]
```

Basic NumPy slicing creates a view.

Therefore:

```python
part[0, 0] = 20
```

Also modifies the original array.

Updated array:

```text
[[ 1 20  3  4]
 [ 5  6  7  8]
 [ 9 10 11 12]]
```

Column sums:

\[
20+6+10=36
\]

\[
3+7+11=21
\]

Boolean filtering selects multiples of three.

```text
[3, 6, 9, 12]
```

To prevent modification of the original array:

```python
part = x[:, 1:3].copy()
```

---

#### C2. Pandas Debugging

##### Identify and correct the error in the following program. Return IDs of active records having a score of at least 70.

```python
import pandas as pd

df = pd.DataFrame({
    "id": [101, 102, 103, 104],
    "score": [70, 85, 90, 60],
    "active": [True, False, True, True]
})

mask = (df["score"] >= 70) and df["active"]

print(df.loc[mask, "id"])
```

**Answer:**

**Error:**

```text
ValueError: The truth value of a Series is ambiguous
```

**Cause:** Python's `and` operator expects a single truth value. Pandas conditions return a Series containing multiple boolean values.

Use element-wise logical operators.

| Python operator | Pandas element-wise operator |
|---|---|
| `and` | `&` |
| `or` | `\|` |
| `not` | `~` |

**Correct program:**

```python
import pandas as pd

df = pd.DataFrame({
    "id": [101, 102, 103, 104],
    "score": [70, 85, 90, 60],
    "active": [True, False, True, True]
})

mask = (df["score"] >= 70) & df["active"]

print(df.loc[mask, "id"].tolist())
```

**Output:**

```text
[101, 103]
```

**Explanation:**

| ID | Score ≥ 70 | Active | Selected |
|---:|---|---|---|
| 101 | True | True | Yes |
| 102 | True | False | No |
| 103 | True | True | Yes |
| 104 | False | True | No |

**Time complexity:** \(O(n)\).

**Auxiliary space complexity:** \(O(n)\) for the boolean mask.

---

#### C3. Python Programming — Second-Largest Number

##### Write a Python program to find the second-largest distinct number without sorting the list.

**Problem statement:**

Given a list of integers, find the second-largest distinct element.

Requirements:

- Handle duplicate values.
- Handle negative numbers.
- Avoid sorting.
- Return `None` if fewer than two distinct values exist.

**Sample input:**

```text
[12, 35, 1, 35, 10, 34]
```

**Expected output:**

```text
34
```

**Approach:**

Maintain two variables:

- `first` stores the largest distinct value.
- `second` stores the second-largest distinct value.

Traverse the list once.

**Complete code:**

```python
def second_largest(values):

    first = second = None

    for x in values:

        if first is None or x > first:

            second = first
            first = x

        elif x != first and (
            second is None or x > second
        ):

            second = x

    return second


print(second_largest([12, 35, 1, 35, 10, 34]))

print(second_largest([-8, -2, -5, -2]))

print(second_largest([7, 7]))
```

**Output:**

```text
34
-5
None
```

**Dry run:**

| Current element | First | Second |
|---:|---:|---:|
| 12 | 12 | None |
| 35 | 35 | 12 |
| 1 | 35 | 12 |
| 35 | 35 | 12 |
| 10 | 35 | 12 |
| 34 | 35 | 34 |

Final answer:

\[
\boxed{34}
\]

**Time complexity:** \(O(n)\).

**Auxiliary space complexity:** \(O(1)\).

##### What is the shorter implementation if sorting is allowed?

```python
def second_largest(values):

    unique = sorted(set(values))

    return unique[-2] if len(unique) >= 2 else None


print(second_largest([12, 35, 1, 35, 10, 34]))
```

**Output:**

```text
34
```

**Time complexity:** \(O(n\log n)\) in the usual worst case for sorting distinct values.

**Auxiliary space complexity:** \(O(n)\).

---

#### C4. Machine Learning Metrics Without Scikit-learn

##### Write a Python program to calculate confusion matrix, accuracy, precision, recall and F1-score without using Scikit-learn.

**Input:**

```python
actual = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0]

pred =   [1, 0, 1, 0, 0, 0, 1, 0, 1, 0]
```

**Approach:**

1. Initialize TP, TN, FP and FN.
2. Compare corresponding actual and predicted values.
3. Update the appropriate counter.
4. Calculate metrics using their formulas.
5. Handle zero denominators.

**Complete code:**

```python
def metrics(actual, pred):

    if len(actual) != len(pred) or not actual:
        raise ValueError(
            "Use nonempty lists of equal length"
        )

    tn = fp = fn = tp = 0

    for a, p in zip(actual, pred):

        if a not in (0, 1) or p not in (0, 1):
            raise ValueError("Use binary labels")

        if a == 1 and p == 1:
            tp += 1

        elif a == 0 and p == 0:
            tn += 1

        elif p == 1:
            fp += 1

        else:
            fn += 1

    accuracy = (tp + tn) / len(actual)

    precision = tp / (tp + fp) if tp + fp else 0

    recall = tp / (tp + fn) if tp + fn else 0

    d = 2 * tp + fp + fn

    f1 = 2 * tp / d if d else 0

    cm = [[tn, fp], [fn, tp]]

    return cm, accuracy, precision, recall, f1


actual = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0]

pred = [1, 0, 1, 0, 0, 0, 1, 0, 1, 0]

cm, acc, pre, rec, f1 = metrics(actual, pred)

print(cm)

print(f"{acc:.2f} {pre:.2f} {rec:.2f} {f1:.4f}")
```

**Output:**

```text
[[4, 1], [2, 3]]
0.70 0.75 0.60 0.6667
```

**Manual verification:**

| Observation | Actual | Predicted | Result |
|---:|---:|---:|---|
| 1 | 1 | 1 | TP |
| 2 | 0 | 0 | TN |
| 3 | 1 | 1 | TP |
| 4 | 1 | 0 | FN |
| 5 | 0 | 0 | TN |
| 6 | 1 | 0 | FN |
| 7 | 0 | 1 | FP |
| 8 | 0 | 0 | TN |
| 9 | 1 | 1 | TP |
| 10 | 0 | 0 | TN |

Therefore:

- TP = 3.
- TN = 4.
- FP = 1.
- FN = 2.

Accuracy:

\[
\frac{3+4}{10}=0.70
\]

Precision:

\[
\frac{3}{3+1}=0.75
\]

Recall:

\[
\frac{3}{3+2}=0.60
\]

F1-score:

\[
\frac{2(3)}{2(3)+1+2}
\]

\[
=\frac69=0.6667
\]

**Time complexity:** \(O(n)\).

**Auxiliary space complexity:** \(O(1)\).

##### How can the same problem be solved using Scikit-learn?

```python
from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

actual = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0]

pred = [1, 0, 1, 0, 0, 0, 1, 0, 1, 0]

print(confusion_matrix(actual, pred))

print("Accuracy:", accuracy_score(actual, pred))

print("Precision:", precision_score(
    actual, pred, zero_division=0
))

print("Recall:", recall_score(
    actual, pred, zero_division=0
))

print("F1:", round(f1_score(
    actual, pred, zero_division=0
), 4))
```

**Output:**

```text
[[4 1]
 [2 3]]

Accuracy: 0.7
Precision: 0.75
Recall: 0.6
F1: 0.6667
```

---

#### C5. Data Preprocessing Using Pandas

##### Given a dataset of camera records, perform data cleaning, missing-value handling, filtering and grouping.

**Input dataset:**

| ID | Zone | Score |
|---:|---|---:|
| 1 | `" A "` | 80 |
| 2 | `"b"` | Missing |
| 3 | `"a"` | 90 |
| 4 | Missing | 60 |
| 5 | `"B"` | 100 |
| 5 | `"B"` | 100 |
| 6 | `"A"` | 70 |

**Requirements:**

1. Remove duplicate records.
2. Remove unnecessary spaces from zone names.
3. Convert zone names to uppercase.
4. Replace missing zones with the mode.
5. Replace missing scores with the median.
6. Display records having scores greater than or equal to 80.
7. Calculate the average score for each zone using all cleaned records.

**Answer:**

```python
import pandas as pd

df = pd.DataFrame({

    "id": [1, 2, 3, 4, 5, 5, 6],

    "zone": [
        " A ", "b", "a",
        None, "B", "B", "A"
    ],

    "score": [
        80, None, 90,
        60, 100, 100, 70
    ]
})

# 1. Remove duplicates

df = df.drop_duplicates().copy()

# 2. Clean categorical data

df["zone"] = (
    df["zone"]
    .str.strip()
    .str.upper()
)

# 3. Replace missing categories

df["zone"] = df["zone"].fillna(
    df["zone"].mode().iloc[0]
)

# 4. Replace missing numerical values

df["score"] = df["score"].fillna(
    df["score"].median()
)

# 5. Filter records

selected = df.loc[
    df["score"] >= 80,
    ["id", "zone", "score"]
]

print(selected.to_string(index=False))

# 6. Calculate group averages

result = df.groupby("zone")["score"].mean()

print(result.to_dict())
```

**Output:**

```text
 id zone  score
  1    A   80.0
  2    B   80.0
  3    A   90.0
  5    B  100.0

{'A': 75.0, 'B': 90.0}
```

**Step-by-step explanation:**

**Step 1 — Remove duplicate observations**

```python
df.drop_duplicates()
```

The repeated record with ID 5 is removed.

Remaining observations = 6.

**Step 2 — Standardize category names**

```python
.str.strip().str.upper()
```

| Original | Cleaned |
|---|---|
| `" A "` | `"A"` |
| `"a"` | `"A"` |
| `"b"` | `"B"` |

**Step 3 — Calculate the mode**

Available zone values:

```text
A, B, A, B, A
```

- A occurs three times.
- B occurs twice.

\[
Mode=A
\]

**Step 4 — Calculate the median**

Available scores in sorted order:

```text
60, 70, 80, 90, 100
```

\[
Median=80
\]

**Step 5 — Final cleaned dataset**

| ID | Zone | Score |
|---:|---|---:|
| 1 | A | 80 |
| 2 | B | 80 |
| 3 | A | 90 |
| 4 | A | 60 |
| 5 | B | 100 |
| 6 | A | 70 |

**Step 6 — Calculate zone averages**

Zone A:

\[
\frac{80+90+60+70}{4}
\]

\[
=\frac{300}{4}=\boxed{75}
\]

Zone B:

\[
\frac{80+100}{2}=\boxed{90}
\]

This program performs descriptive data cleaning. When preparing data for predictive modeling, calculate imputation statistics using only the training data.

---

#### C6. Complete End-to-End Machine Learning Program

##### Build a KNN classification model using the Wine dataset and evaluate its performance.

**Requirements:**

1. Load the Wine dataset.
2. Separate features and target.
3. Split the dataset into 80% training and 20% testing.
4. Preserve class proportions.
5. Standardize the features.
6. Train KNN with K = 5.
7. Predict testing labels.
8. Calculate accuracy.
9. Calculate macro F1-score.
10. Display the confusion matrix.
11. Predict the first testing observation.
12. Prevent preprocessing data leakage.

**Answer:**

##### Complete working code

```python
from sklearn.datasets import load_wine

from sklearn.model_selection import train_test_split

from sklearn.preprocessing import StandardScaler

from sklearn.neighbors import KNeighborsClassifier

from sklearn.pipeline import make_pipeline

from sklearn.metrics import (
    accuracy_score,
    f1_score,
    confusion_matrix
)

# 1. Load dataset

X, y = load_wine(return_X_y=True)

# 2. Split dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 3. Create preprocessing and classification pipeline

model = make_pipeline(
    StandardScaler(),
    KNeighborsClassifier(n_neighbors=5)
)

# 4. Train the model

model.fit(X_train, y_train)

# 5. Predict testing data

pred = model.predict(X_test)

# 6. Display dataset dimensions

print(X_train.shape, X_test.shape)

# 7. Confusion matrix

print(confusion_matrix(y_test, pred))

# 8. Accuracy

accuracy = accuracy_score(y_test, pred)

print("Accuracy", round(accuracy, 4))

# 9. Macro F1-score

f1 = f1_score(
    y_test,
    pred,
    average="macro"
)

print("Macro F1", round(f1, 4))

# 10. Predict first observation

print("First prediction", model.predict(X_test[:1]))
```

**Verified output:**

```text
(142, 13) (36, 13)

[[12  0  0]
 [ 0 13  1]
 [ 0  0 10]]

Accuracy 0.9722
Macro F1 0.9718
First prediction [0]
```

##### How does this program work?

**Step 1 — Load dataset**

```python
X, y = load_wine(return_X_y=True)
```

| Property | Value |
|---|---:|
| Total observations | 178 |
| Input features | 13 |
| Classes | 3 |
| Training observations | 142 |
| Testing observations | 36 |

**Step 2 — Split dataset**

```python
train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
```

- `test_size=0.2` reserves approximately 20% for testing.
- `random_state=42` makes splitting reproducible.
- `stratify=y` preserves approximate class proportions.

**Step 3 — Feature scaling**

```python
StandardScaler()
```

Standardization formula:

\[
z=\frac{x-\mu}{\sigma}
\]

KNN uses distance calculations. Features with significantly larger numerical values can dominate distances unless appropriate scaling is applied.

**Step 4 — Train KNN**

```python
KNeighborsClassifier(n_neighbors=5)
```

For every testing observation:

1. Calculate distances from training observations.
2. Select the five nearest neighbors.
3. Count their class labels.
4. Predict the majority class.

**Step 5 — Evaluate confusion matrix**

| Actual / Predicted | Class 0 | Class 1 | Class 2 |
|---|---:|---:|---:|
| Class 0 | 12 | 0 | 0 |
| Class 1 | 0 | 13 | 1 |
| Class 2 | 0 | 0 | 10 |

Correct predictions:

\[
12+13+10=35
\]

Incorrect predictions:

\[
36-35=1
\]

Accuracy:

\[
Accuracy=\frac{35}{36}\times100
\]

\[
\boxed{97.22\%}
\]

**Step 6 — Calculate macro F1-score**

Class 0:

\[
F1_0=\frac{2(12)}{24+0+0}=1
\]

Class 1:

\[
F1_1=\frac{2(13)}{26+0+1}
\]

\[
=\frac{26}{27}=0.9630
\]

Class 2:

\[
F1_2=\frac{2(10)}{20+1+0}
\]

\[
=\frac{20}{21}=0.9524
\]

Macro F1:

\[
=\frac{1+0.9630+0.9524}{3}
\]

\[
\boxed{Macro\ F1=0.9718}
\]

##### What is the shortest correct implementation of this program suitable for a written assessment?

```python
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, f1_score

X, y = load_wine(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = KNeighborsClassifier(n_neighbors=5)

model.fit(X_train, y_train)

pred = model.predict(X_test)

print(round(accuracy_score(y_test, pred), 4))

print(round(
    f1_score(y_test, pred, average="macro"), 4
))
```

**Output:**

```text
0.9722
0.9718
```

**Complexity for brute-force KNN:**

- Training data storage — \(O(nd)\).
- Distance calculation per prediction — \(O(nd)\).
- Distance calculations for \(m\) testing observations — \(O(mnd)\).

Here, \(n\) represents training observations, \(m\) represents testing observations and \(d\) represents the number of input features.

---

## #15 · User · 12/21/2026, 6:29:36 PM

Start Next Phase

---

## #16 · ChatGPT · 12/21/2026, 6:32:31 PM · gpt-6.3-astra-wm

### Phase 8 — Computer Vision, OpenCV and Matrix-Specific AI Applications

#### 1. Computer Vision Fundamentals

##### Q1. What is Computer Vision?

**Answer:** Computer Vision is a branch of Artificial Intelligence that enables computers to extract meaningful information from images and videos.

It allows machines to identify objects, recognize people, understand activities and make decisions using visual information.

**Applications:**

- Face detection and recognition.
- Object detection.
- Vehicle detection.
- Number plate recognition.
- Medical image analysis.
- Automated attendance.
- CCTV surveillance.
- Intrusion detection.
- Industrial defect detection.

##### Q2. What is image processing?

**Answer:** Image processing involves performing mathematical operations on an image to enhance, transform or extract useful information from it.

Examples include:

- Converting a color image to grayscale.
- Removing noise.
- Increasing contrast.
- Resizing an image.
- Detecting edges.
- Applying filters.

##### Q3. What is the difference between Computer Vision and Image Processing?

| Image Processing | Computer Vision |
|---|---|
| Processes and modifies images | Understands image content |
| Focuses on pixel-level operations | Focuses on meaningful interpretation |
| Output is often another image | Output may be labels, coordinates or decisions |
| Example — Noise removal | Example — Person detection |
| Example — Grayscale conversion | Example — Face recognition |

**Interview-ready answer:**

“Image processing improves or transforms an image, whereas computer vision extracts meaningful information from it. For example, converting a face image to grayscale is image processing, and identifying the person is computer vision.”

##### Q4. What is the general workflow of a Computer Vision system?

**Answer:**

```mermaid
flowchart TD
    A["Image or video acquisition"] --> B["Preprocessing"]
    B --> C["Feature extraction"]
    C --> D["Detection or recognition"]
    D --> E["Postprocessing"]
    E --> F["Decision or application output"]
```

| Stage | Purpose |
|---|---|
| Acquisition | Capture images from cameras or files |
| Preprocessing | Resize, normalize and reduce noise |
| Feature extraction | Identify useful patterns |
| Detection | Locate objects |
| Recognition | Determine identity or category |
| Postprocessing | Remove duplicates and apply thresholds |
| Decision | Generate output, attendance or alerts |

---

### 2. Digital Image Fundamentals

##### Q5. What is a digital image?

**Answer:** A digital image is a two-dimensional arrangement of pixels represented using numerical values.

A grayscale image can be represented as a matrix.

\[
I=
\begin{bmatrix}
0&50&100\\
120&150&180\\
200&230&255
\end{bmatrix}
\]

Each number represents the intensity of a pixel.

##### Q6. What is a pixel?

**Answer:** A pixel is the smallest addressable picture element in a digital image.

In an 8-bit grayscale image:

- 0 represents black.
- 255 represents white.
- Intermediate values represent shades of gray.

| Pixel value | Appearance |
|---:|---|
| 0 | Black |
| 50 | Dark gray |
| 128 | Medium gray |
| 200 | Light gray |
| 255 | White |

##### Q7. What is image resolution?

**Answer:** Image resolution represents the number of pixels in an image.

\[
Resolution=Width\times Height
\]

| Resolution | Total pixels | Approximate megapixels |
|---|---:|---:|
| 640 × 480 | 307,200 | 0.31 MP |
| 1280 × 720 | 921,600 | 0.92 MP |
| 1920 × 1080 | 2,073,600 | 2.07 MP |
| 3840 × 2160 | 8,294,400 | 8.29 MP |

Higher resolution can preserve more visual detail, but requires additional processing, memory and bandwidth.

##### Q8. What are image channels?

**Answer:** Channels represent different components of pixel information.

| Image type | Channels | NumPy shape |
|---|---:|---|
| Grayscale | 1 | `(H, W)` |
| RGB | 3 | `(H, W, 3)` |
| BGR | 3 | `(H, W, 3)` |
| RGBA | 4 | `(H, W, 4)` |
| HSV | 3 | `(H, W, 3)` |

The fourth channel in RGBA represents transparency.

##### Q9. What is the difference between RGB and BGR?

| RGB | BGR |
|---|---|
| Red, Green, Blue | Blue, Green, Red |
| Common in Matplotlib and PIL | Default color order in OpenCV |
| Red = `(255,0,0)` | Red = `(0,0,255)` |
| Blue = `(0,0,255)` | Blue = `(255,0,0)` |

**Important:** OpenCV normally reads color images in BGR format.

##### Q10. What is a grayscale image?

**Answer:** A grayscale image contains intensity information instead of separate red, green and blue channels.

A common grayscale conversion formula is:

\[
Gray=0.299R+0.587G+0.114B
\]

**Advantages:**

- Lower memory requirement.
- Reduced computation.
- Simpler feature extraction.
- Useful for intensity-based algorithms such as Haar Cascade and LBPH.

##### Q11. Calculate the grayscale value of a pure red pixel.

Given:

\[
R=255,\quad G=0,\quad B=0
\]

**Answer:**

\[
Gray=0.299(255)+0.587(0)+0.114(0)
\]

\[
=76.245
\]

\[
\boxed{Gray\approx76}
\]

##### Q12. What is the HSV color space?

**Answer:** HSV stands for Hue, Saturation and Value.

| Component | Meaning |
|---|---|
| Hue | Type of color |
| Saturation | Purity or intensity of color |
| Value | Brightness |

For standard 8-bit OpenCV HSV images:

- Hue = 0–179.
- Saturation = 0–255.
- Value = 0–255.

HSV is useful for color-based object detection because brightness and color information are represented separately.

##### Q13. Compare RGB, grayscale and HSV.

| Property | RGB | Grayscale | HSV |
|---|---|---|---|
| Channels | 3 | 1 | 3 |
| Information | Color components | Intensity | Hue, saturation and brightness |
| Memory | Higher | Lower | Higher |
| Useful for | General color processing | Haar, LBPH, edges | Color segmentation |

##### Q14. What is bit depth?

**Answer:** Bit depth determines the number of possible values available for a pixel component.

\[
Possible\ Values=2^b
\]

| Bit depth | Possible values |
|---:|---:|
| 1-bit | 2 |
| 4-bit | 16 |
| 8-bit | 256 |
| 10-bit | 1,024 |
| 16-bit | 65,536 |

An 8-bit RGB image uses 24 bits per pixel.

\[
2^{24}=16,777,216
\]

It can represent approximately 16.7 million colors.

##### Q15. Calculate the uncompressed memory required for a 1920 × 1080 RGB image.

**Answer:**

Formula:

\[
Memory=Width\times Height\times Channels\times Bytes
\]

For an 8-bit RGB image:

\[
1920\times1080\times3\times1
\]

\[
=6,220,800\ bytes
\]

\[
\boxed{6.22\ MB\approx5.93\ MiB}
\]

For grayscale:

\[
1920\times1080\times1=2,073,600\ bytes
\]

\[
\boxed{2.07\ MB}
\]

Converting a three-channel image to one channel reduces raw pixel storage by approximately 66.67%.

---

### 3. Image Representation Using NumPy

##### Q16. How is an image represented in Python?

**Answer:** OpenCV represents images using NumPy arrays.

A grayscale image is normally a two-dimensional array, while a color image is normally a three-dimensional array.

```python
import numpy as np

image = np.array([
    [0, 100, 255],
    [50, 150, 200],
    [20, 120, 220]
], dtype=np.uint8)

print(image)
print(image.shape)
print(image.dtype)
print(image.size)
```

**Output:**

```text
[[  0 100 255]
 [ 50 150 200]
 [ 20 120 220]]

(3, 3)
uint8
9
```

##### Q17. What are `shape`, `size`, `ndim` and `dtype`?

| Attribute | Purpose |
|---|---|
| `image.shape` | Image dimensions |
| `image.size` | Total number of array elements |
| `image.ndim` | Number of array dimensions |
| `image.dtype` | Data type of pixel elements |
| `image.nbytes` | Memory occupied by array data |

##### Q18. Predict the output.

```python
import numpy as np

image = np.zeros(
    (480, 640, 3),
    dtype=np.uint8
)

print(image.shape)
print(image.ndim)
print(image.size)
print(image.nbytes)
```

**Answer:**

```text
(480, 640, 3)
3
921600
921600
```

\[
480\times640\times3=921600
\]

Each `uint8` element occupies one byte.

##### Q19. Why is `uint8` commonly used for images?

**Answer:**

- It represents integers from 0 to 255.
- It requires one byte per element.
- It efficiently represents standard 8-bit images.
- It is supported by many OpenCV operations.

##### Q20. How can we create black, white and red images using NumPy?

**Answer:**

```python
import numpy as np

black = np.zeros(
    (200, 300, 3),
    dtype=np.uint8
)

white = np.full(
    (200, 300, 3),
    255,
    dtype=np.uint8
)

red = np.zeros(
    (200, 300, 3),
    dtype=np.uint8
)

red[:, :] = [0, 0, 255]

print(black[0, 0])
print(white[0, 0])
print(red[0, 0])
```

**Output:**

```text
[0 0 0]
[255 255 255]
[  0   0 255]
```

The red image uses OpenCV's BGR convention.

##### Q21. How do you access and modify individual pixels?

**Answer:**

```python
import numpy as np

image = np.zeros(
    (100, 100, 3),
    dtype=np.uint8
)

image[20, 30] = [0, 255, 0]

print(image[20, 30])
```

**Output:**

```text
[  0 255   0]
```

**Important coordinate rule:**

```python
image[y, x]
```

- First index = Row or Y-coordinate.
- Second index = Column or X-coordinate.

##### Q22. What is the difference between NumPy addition and OpenCV addition for uint8 images?

**Answer:**

```python
import cv2
import numpy as np

a = np.array([[250]], dtype=np.uint8)
b = np.array([[10]], dtype=np.uint8)

print(a + b)
print(cv2.add(a, b))
```

**Output:**

```text
[[4]]
[[255]]
```

- NumPy `uint8` array addition wraps around after 255.
- OpenCV's addition saturates at 255 for this data type.

\[
260\bmod256=4
\]

---

### 4. OpenCV Fundamentals

##### Q23. What is OpenCV?

**Answer:** OpenCV stands for Open Source Computer Vision Library.

It provides algorithms and functions for:

- Image processing.
- Video processing.
- Object detection.
- Face detection.
- Face recognition.
- Feature extraction.
- Camera calibration.
- Object tracking.
- Deep learning inference.

Python import:

```python
import cv2
```

##### Q24. How do you install OpenCV for this phase?

**Answer:**

For the complete practice implementation, including LBPH:

```bash
python -m pip install opencv-contrib-python numpy matplotlib scikit-image
```

`opencv-contrib-python` includes additional modules such as `cv2.face`.

Avoid installing multiple OpenCV wheel variants in the same Python environment because they share the `cv2` namespace.

##### Q25. Where can I find the complete working OpenCV implementation for this phase?

**Answer:**

**[Phase8_OpenCV.py](files/Phase8_OpenCV.py)**

It contains working examples of:

- Image reading and saving.
- Image preprocessing.
- Gaussian and median filtering.
- Histogram equalization.
- Thresholding.
- Erosion and dilation.
- Canny edge detection.
- Contours and bounding boxes.
- Image transformations.
- Image encoding and decoding.
- Haar Cascade face detection.
- Manual LBP calculation.
- LBPH training and prediction using synthetic textures.
- Video capture and optional webcam preview.

Run the complete program:

```bash
python Phase8_OpenCV.py
```

Display preprocessing visualizations:

```bash
python Phase8_OpenCV.py --plot
```

Save sample outputs into a new folder:

```bash
python Phase8_OpenCV.py --out cv_results
```

Open the webcam preview:

```bash
python Phase8_OpenCV.py --webcam
```

The image-processing examples, sample face detection, LBPH operations and video capture loop were executed successfully. The video loop was tested using a generated 12-frame video because the execution environment had no physical webcam. Live camera and desktop display behavior remain unverified.

##### Q26. What is `cv2.imread()`?

**Answer:** `cv2.imread()` reads an image from a file and returns a NumPy array.

```python
image = cv2.imread("image.jpg")
```

Syntax:

```python
cv2.imread(filename, flags)
```

| Flag | Value | Purpose |
|---|---:|---|
| `cv2.IMREAD_COLOR` | 1 | Read color image |
| `cv2.IMREAD_GRAYSCALE` | 0 | Read grayscale image |
| `cv2.IMREAD_UNCHANGED` | -1 | Preserve original channels and depth where supported |

If an image cannot be loaded, the Python function normally returns `None`.

##### Q27. What is `cv2.imshow()`?

**Answer:** `cv2.imshow()` displays an image in a desktop window.

```python
cv2.imshow("Image", image)

cv2.waitKey(0)

cv2.destroyAllWindows()
```

- `"Image"` represents the window name.
- `waitKey(0)` waits indefinitely for a keyboard event.
- `destroyAllWindows()` closes OpenCV windows.

A supported graphical environment is required.

##### Q28. What is `cv2.imwrite()`?

**Answer:** `cv2.imwrite()` saves an image to a file.

```python
success = cv2.imwrite("output.png", image)
```

It returns a boolean indicating whether writing succeeded.

The file extension determines the encoding format.

##### Q29. Write a Python program to read, display and save an image.

**Answer:**

```python
import cv2
import numpy as np

image = np.zeros(
    (200, 300, 3),
    dtype=np.uint8
)

image[:, :] = [0, 255, 0]

cv2.imwrite("input.png", image)

img = cv2.imread("input.png")

if img is None:
    raise FileNotFoundError("Image not found")

print("Shape:", img.shape)
print("Data type:", img.dtype)

cv2.imshow("Input Image", img)

cv2.imwrite("output.png", img)

cv2.waitKey(0)
cv2.destroyAllWindows()
```

**Expected output:**

```text
Shape: (200, 300, 3)
Data type: uint8
```

A green image is displayed and saved.

---

### 5. Image Transformations

##### Q30. What is image resizing?

**Answer:** Resizing changes the width and height of an image.

```python
resized = cv2.resize(image, (300, 200))
```

**Important difference:**

| Operation | Dimension order |
|---|---|
| NumPy `shape` | Height, Width |
| OpenCV `resize()` | Width, Height |

Therefore:

```python
cv2.resize(image, (300, 200))
```

Produces a color image with shape:

```text
(200, 300, 3)
```

##### Q31. What is interpolation in image resizing?

**Answer:** Interpolation determines how new pixel values are calculated during resizing.

| Method | Purpose |
|---|---|
| `INTER_NEAREST` | Fast resizing and categorical masks |
| `INTER_LINEAR` | General-purpose resizing |
| `INTER_CUBIC` | Higher-quality enlargement in many cases |
| `INTER_AREA` | Common choice for shrinking |
| `INTER_LANCZOS4` | High-quality resampling with higher computation |

Example:

```python
small = cv2.resize(
    image,
    (100, 100),
    interpolation=cv2.INTER_AREA
)
```

##### Q32. What is image cropping?

**Answer:** Cropping extracts a specific region from an image.

```python
cropped = image[y1:y2, x1:x2]
```

Example:

```python
cropped = image[50:150, 100:300]
```

Output height:

\[
150-50=100
\]

Output width:

\[
300-100=200
\]

Output shape for a color image:

```text
(100, 200, 3)
```

##### Q33. What is ROI?

**Answer:** ROI stands for Region of Interest.

It is a selected part of an image that requires further processing.

Example from face recognition:

```python
face = gray[y:y+h, x:x+w]
```

Only the detected facial region is extracted.

**Advantages:**

- Reduces unnecessary computation.
- Removes irrelevant background.
- Focuses processing on important regions.

##### Q34. How do you rotate an image in OpenCV?

**Answer:**

```python
rotated = cv2.rotate(
    image,
    cv2.ROTATE_90_CLOCKWISE
)
```

Available predefined rotations:

```python
cv2.ROTATE_90_CLOCKWISE
cv2.ROTATE_90_COUNTERCLOCKWISE
cv2.ROTATE_180
```

For arbitrary angles, use:

```python
matrix = cv2.getRotationMatrix2D(
    center,
    angle,
    scale
)

rotated = cv2.warpAffine(
    image,
    matrix,
    (width, height)
)
```

##### Q35. Write a complete program for cropping, resizing and rotation.

**Answer:**

```python
import cv2
import numpy as np

image = np.zeros(
    (160, 240, 3),
    dtype=np.uint8
)

image[30:90, 50:120] = [0, 255, 0]

crop = image[20:100, 30:150]

small = cv2.resize(
    crop,
    (60, 40),
    interpolation=cv2.INTER_AREA
)

rotated = cv2.rotate(
    small,
    cv2.ROTATE_90_CLOCKWISE
)

print("Original:", image.shape)
print("Cropped:", crop.shape)
print("Resized:", small.shape)
print("Rotated:", rotated.shape)
```

**Output:**

```text
Original: (160, 240, 3)
Cropped: (80, 120, 3)
Resized: (40, 60, 3)
Rotated: (60, 40, 3)
```

A 90-degree rotation exchanges image height and width.

##### Q36. What is `cv2.cvtColor()`?

**Answer:** It converts an image from one color space to another.

| Conversion | OpenCV code |
|---|---|
| BGR to grayscale | `cv2.COLOR_BGR2GRAY` |
| BGR to RGB | `cv2.COLOR_BGR2RGB` |
| BGR to HSV | `cv2.COLOR_BGR2HSV` |
| RGB to grayscale | `cv2.COLOR_RGB2GRAY` |
| Grayscale to BGR | `cv2.COLOR_GRAY2BGR` |
| HSV to BGR | `cv2.COLOR_HSV2BGR` |

Example:

```python
import cv2
import numpy as np

image = np.array(
    [[[0, 0, 255]]],
    dtype=np.uint8
)

gray = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2GRAY
)

print(gray)
```

**Output:**

```text
[[76]]
```

##### Q37. What is image normalization?

**Answer:** Image normalization converts pixel values into a suitable numerical range.

For an 8-bit image:

\[
Normalized\ Pixel=\frac{Pixel}{255}
\]

```python
import numpy as np

image = np.array(
    [0, 51, 128, 255],
    dtype=np.uint8
)

normalized = image.astype(np.float32) / 255.0

print(normalized.round(3))
```

**Output:**

```text
[0.    0.2   0.502 1.   ]
```

**Advantages:**

- Reduces numerical magnitude.
- Helps neural network optimization.
- Provides consistent input ranges.

Pretrained deep learning models may require additional model-specific normalization.

##### Q38. Is grayscale conversion the same as normalization?

**Answer:** No.

| Grayscale conversion | Normalization |
|---|---|
| Changes color representation | Changes numerical range |
| Usually reduces three channels to one | Usually preserves channel count |
| Example — BGR to gray | Example — 0–255 to 0–1 |

---

### 6. Image Histograms and Histogram Equalization

##### Q39. What is an image histogram?

**Answer:** An image histogram represents the frequency distribution of pixel intensity values.

For an 8-bit grayscale image:

- X-axis represents intensity values from 0 to 255.
- Y-axis represents the number of pixels having each intensity.

##### Q40. Calculate the histogram of the following image.

\[
I=
\begin{bmatrix}
0&0&1&1\\
1&2&3&3
\end{bmatrix}
\]

**Answer:**

| Intensity | Frequency |
|---:|---:|
| 0 | 2 |
| 1 | 3 |
| 2 | 1 |
| 3 | 2 |

Histogram:

\[
\boxed{[2,3,1,2]}
\]

Python implementation:

```python
import numpy as np

image = np.array([
    [0, 0, 1, 1],
    [1, 2, 3, 3]
])

histogram = np.bincount(image.ravel())

print(histogram)
```

**Output:**

```text
[2 3 1 2]
```

##### Q41. How can a histogram identify a dark or bright image?

| Histogram distribution | Interpretation |
|---|---|
| Concentrated toward left | Mostly dark pixels |
| Concentrated toward right | Mostly bright pixels |
| Concentrated in narrow range | Low global contrast |
| Spread across a wide range | Wider intensity variation |

##### Q42. What is histogram equalization?

**Answer:** Histogram equalization is a contrast enhancement technique that redistributes intensity values using their cumulative distribution.

OpenCV function:

```python
equalized = cv2.equalizeHist(gray)
```

It expects an 8-bit single-channel image.

**Working:**

1. Calculate the histogram.
2. Calculate cumulative frequencies.
3. Map existing intensities to new intensity values.
4. Produce a contrast-enhanced image.

**Advantages:**

- Improves visibility in some low-contrast images.
- Can reduce the effect of uneven intensity distributions.
- Useful in some classical face recognition pipelines.

**Disadvantages:**

- Can amplify noise.
- Can over-enhance some regions.
- Cannot recover visual details lost through severe underexposure.

##### Q43. What is CLAHE?

**Answer:** CLAHE stands for Contrast Limited Adaptive Histogram Equalization.

It divides the image into smaller regions and performs contrast-limited equalization locally.

```python
clahe = cv2.createCLAHE(
    clipLimit=2.0,
    tileGridSize=(8, 8)
)

result = clahe.apply(gray)
```

| Histogram Equalization | CLAHE |
|---|---|
| Processes complete image globally | Processes smaller image regions |
| Can strongly amplify noise | Limits excessive contrast amplification |
| Simpler implementation | Better control over local contrast |
| Useful for global contrast problems | Useful for uneven illumination |

##### Q44. Why is histogram equalization used in your face recognition project?

**Answer:**

“The project processes detected facial regions in grayscale and applies histogram equalization to improve intensity contrast. LBPH uses local intensity comparisons, so preprocessing can help reduce the influence of some lighting variations. However, equalization alone cannot solve severe shadows, poor image quality or large changes in face orientation.”

---

### 7. Thresholding and Image Filtering

##### Q45. What is image thresholding?

**Answer:** Thresholding separates pixels according to an intensity threshold.

For binary thresholding:

\[
Output(x)=
\begin{cases}
255 & x>T\\
0 & x\leq T
\end{cases}
\]

Applications include:

- Foreground extraction.
- Document processing.
- Object segmentation.
- Number plate preprocessing.

##### Q46. Explain `cv2.threshold()`.

**Answer:**

```python
ret, binary = cv2.threshold(
    gray,
    127,
    255,
    cv2.THRESH_BINARY
)
```

| Parameter | Meaning |
|---|---|
| `gray` | Input grayscale image |
| `127` | Threshold value |
| `255` | Maximum output value |
| `THRESH_BINARY` | Thresholding method |
| `ret` | Threshold value used |
| `binary` | Resulting image |

##### Q47. Predict the output of the following thresholding operation.

```python
import cv2
import numpy as np

image = np.array(
    [[50, 127, 128, 200]],
    dtype=np.uint8
)

ret, result = cv2.threshold(
    image,
    127,
    255,
    cv2.THRESH_BINARY
)

print(ret)
print(result)
```

**Answer:**

```text
127.0
[[  0   0 255 255]]
```

The binary threshold uses a strict greater-than comparison. A pixel equal to 127 becomes zero.

##### Q48. What are the types of thresholding in OpenCV?

| Method | Working |
|---|---|
| `THRESH_BINARY` | Above threshold becomes maximum, others zero |
| `THRESH_BINARY_INV` | Above threshold becomes zero, others maximum |
| `THRESH_TRUNC` | Values above threshold are limited to threshold |
| `THRESH_TOZERO` | Values at or below threshold become zero |
| `THRESH_TOZERO_INV` | Values above threshold become zero |

##### Q49. What is adaptive thresholding?

**Answer:** Adaptive thresholding calculates different threshold values for different local regions.

It is useful when an image contains uneven lighting.

```python
binary = cv2.adaptiveThreshold(
    gray,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    11,
    2
)
```

- `11` represents the local neighborhood size.
- `2` is subtracted from the locally calculated threshold.
- Block size must be odd and greater than 1.

##### Q50. What is Otsu's thresholding?

**Answer:** Otsu's method automatically selects a global threshold by maximizing the separation between two intensity classes, equivalently minimizing their weighted within-class variance.

```python
ret, binary = cv2.threshold(
    gray,
    0,
    255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)
```

It works particularly well when foreground and background produce distinguishable intensity groups.

##### Q51. Compare global, adaptive and Otsu thresholding.

| Global | Adaptive | Otsu |
|---|---|---|
| Manually selected threshold | Locally calculated thresholds | Automatically selected global threshold |
| Uniform lighting | Uneven lighting | Distinct intensity groups |
| Simple | More computation | Histogram-based |

---

#### Image Filtering

##### Q52. What is image noise?

**Answer:** Image noise is unwanted variation in pixel values that reduces image quality.

| Noise type | Appearance |
|---|---|
| Gaussian noise | Random intensity fluctuations |
| Salt-and-pepper noise | Random black and white pixels |
| Speckle noise | Granular multiplicative disturbance |
| Shot noise | Fluctuations related to captured light |

##### Q53. What is an averaging filter?

**Answer:** An averaging filter replaces a pixel using the mean of its neighboring pixels.

Example kernel:

\[
K=\frac19
\begin{bmatrix}
1&1&1\\
1&1&1\\
1&1&1
\end{bmatrix}
\]

OpenCV:

```python
blurred = cv2.blur(image, (3, 3))
```

**Advantage:** Simple and useful for basic smoothing.

**Disadvantage:** Can blur important edges.

##### Q54. Calculate the output of an averaging filter for the following region.

\[
\begin{bmatrix}
10&20&30\\
40&50&60\\
70&80&90
\end{bmatrix}
\]

**Answer:**

\[
Sum=450
\]

\[
Average=\frac{450}{9}
\]

\[
\boxed{50}
\]

##### Q55. What is Gaussian Blur?

**Answer:** Gaussian Blur is a smoothing technique that gives greater weight to pixels near the center of the filter.

Example Gaussian kernel:

\[
K=\frac1{16}
\begin{bmatrix}
1&2&1\\
2&4&2\\
1&2&1
\end{bmatrix}
\]

OpenCV:

```python
blurred = cv2.GaussianBlur(
    image,
    (5, 5),
    0
)
```

- `(5,5)` represents kernel size.
- `0` allows OpenCV to derive the horizontal standard deviation from the kernel size.

**Applications:**

- Reducing Gaussian-like noise.
- Smoothing images before edge detection.
- Reducing small intensity variations.

##### Q56. What is median filtering?

**Answer:** Median filtering replaces a pixel with the median value of its neighborhood.

```python
filtered = cv2.medianBlur(image, 3)
```

It is particularly useful for salt-and-pepper noise.

##### Q57. Calculate the median filter output for the following region.

\[
\begin{bmatrix}
10&10&10\\
10&255&10\\
10&10&10
\end{bmatrix}
\]

**Answer:**

Sorted values:

\[
10,10,10,10,10,10,10,10,255
\]

Middle value:

\[
\boxed{10}
\]

The noisy center pixel of 255 becomes 10.

An averaging filter would produce:

\[
\frac{8(10)+255}{9}=37.22
\]

Median filtering removes this isolated disturbance more effectively.

##### Q58. Compare averaging, Gaussian and median filters.

| Feature | Averaging | Gaussian | Median |
|---|---|---|---|
| Operation | Mean | Weighted mean | Median |
| Linear operation | Yes | Yes | No |
| Suitable noise | Basic random noise | Gaussian-like noise | Salt-and-pepper noise |
| Edge preservation | Relatively low | Moderate | Often better |
| OpenCV | `blur()` | `GaussianBlur()` | `medianBlur()` |

---

### 8. Edge Detection

##### Q59. What is an edge in an image?

**Answer:** An edge is a location where pixel intensity changes significantly.

Edges often represent:

- Object boundaries.
- Shape changes.
- Texture boundaries.
- Changes in illumination.

##### Q60. What is Sobel edge detection?

**Answer:** Sobel is a gradient-based edge detection technique that estimates intensity changes in horizontal and vertical directions.

X-direction kernel:

\[
G_x=
\begin{bmatrix}
-1&0&1\\
-2&0&2\\
-1&0&1
\end{bmatrix}
\]

Y-direction kernel:

\[
G_y=
\begin{bmatrix}
-1&-2&-1\\
0&0&0\\
1&2&1
\end{bmatrix}
\]

Gradient magnitude:

\[
G=\sqrt{G_x^2+G_y^2}
\]

OpenCV:

```python
gx = cv2.Sobel(
    gray, cv2.CV_64F, 1, 0, ksize=3
)

gy = cv2.Sobel(
    gray, cv2.CV_64F, 0, 1, ksize=3
)
```

- X derivative detects intensity changes across columns.
- Y derivative detects intensity changes across rows.

##### Q61. Calculate gradient magnitude if \(G_x=3\) and \(G_y=4\).

**Answer:**

\[
G=\sqrt{3^2+4^2}
\]

\[
=\sqrt{25}
\]

\[
\boxed5
\]

##### Q62. What is Canny edge detection?

**Answer:** Canny is a multistage edge detection algorithm designed to produce thin and connected edges while reducing noise-related detections.

**Working steps:**

1. Gaussian smoothing reduces noise.
2. Gradient calculation identifies intensity changes.
3. Non-maximum suppression thins edges.
4. Double thresholding separates strong, weak and discarded responses.
5. Hysteresis retains appropriate weak edges connected to strong edges.

```python
blur = cv2.GaussianBlur(gray, (5, 5), 0)

edges = cv2.Canny(blur, 50, 150)
```

- 50 represents the lower threshold.
- 150 represents the upper threshold.

Explicit smoothing before calling `Canny()` is a common preprocessing choice.[1]

##### Q63. Why does Canny use two thresholds?

**Answer:**

Suppose:

- Lower threshold = 50.
- Upper threshold = 150.

| Gradient strength | Classification |
|---:|---|
| 180 | Strong edge |
| 90 | Weak edge candidate |
| 20 | Discarded |

Weak edge candidates are retained when appropriately connected to strong edges.

This process is called **edge tracking by hysteresis**.

##### Q64. Compare Sobel and Canny edge detection.

| Sobel | Canny |
|---|---|
| Calculates image gradients | Multistage edge detector |
| Simpler | More computationally involved |
| Can produce thick responses | Produces thin edges |
| More sensitive to noise without preprocessing | Includes noise and weak-edge handling |
| Useful for gradient information | Useful for boundary extraction |

---

### 9. Morphological Operations

##### Q65. What are morphological operations?

**Answer:** Morphological operations modify image structures according to a small neighborhood called a structuring element or kernel.

They are commonly applied to binary images.

Important operations:

- Erosion.
- Dilation.
- Opening.
- Closing.

##### Q66. What is erosion?

**Answer:** Erosion shrinks white foreground regions in a binary image.

A foreground pixel remains white when the required neighboring positions under the structuring element are also white.

```python
kernel = np.ones((3, 3), np.uint8)

eroded = cv2.erode(
    binary,
    kernel,
    iterations=1
)
```

**Applications:**

- Remove small white noise.
- Separate objects connected by thin bridges.
- Reduce foreground thickness.

##### Q67. What is dilation?

**Answer:** Dilation expands white foreground regions.

A pixel becomes white when at least one relevant foreground pixel is present in its neighborhood.

```python
dilated = cv2.dilate(
    binary,
    kernel,
    iterations=1
)
```

**Applications:**

- Connect nearby foreground regions.
- Reduce small gaps.
- Increase foreground thickness.

##### Q68. What is opening?

**Answer:** Opening performs erosion followed by dilation.

\[
Opening=Dilation(Erosion(Image))
\]

```python
opening = cv2.morphologyEx(
    binary,
    cv2.MORPH_OPEN,
    kernel
)
```

It removes small white foreground disturbances while preserving larger structures reasonably well.

##### Q69. What is closing?

**Answer:** Closing performs dilation followed by erosion.

\[
Closing=Erosion(Dilation(Image))
\]

```python
closing = cv2.morphologyEx(
    binary,
    cv2.MORPH_CLOSE,
    kernel
)
```

It fills small holes and connects narrow gaps in white foreground regions.

##### Q70. Compare morphological operations.

| Operation | Main effect | Application |
|---|---|---|
| Erosion | Shrinks white regions | Remove small white noise |
| Dilation | Expands white regions | Connect nearby objects |
| Opening | Erosion followed by dilation | Remove foreground noise |
| Closing | Dilation followed by erosion | Fill small holes |

##### Q71. How do different image-processing operations visually affect an image?

**Answer:** The following visualization was generated using the verified OpenCV implementation and a synthetic image containing two objects, uneven illumination and noise.

![OpenCV preprocessing, thresholding, erosion, dilation, edge detection and bounding boxes](files/Phase8_OpenCV_Steps.png)

[Phase8_OpenCV_Steps.png](files/Phase8_OpenCV_Steps.png)

Observe the following changes:

- **Median filter:** Removes isolated bright noise.
- **Histogram equalization:** Redistributes intensity contrast.
- **Binary thresholding:** Separates objects from the background.
- **Erosion:** Shrinks white objects and enlarges the black hole.
- **Dilation:** Enlarges white objects and reduces the black hole.
- **Canny:** Detects boundaries.
- **Bounding boxes:** Localize the two objects.

---

### 10. Contours and Bounding Boxes

##### Q72. What is a contour?

**Answer:** A contour is a curve formed by connecting boundary points of an image region.

Applications:

- Object counting.
- Shape detection.
- Area calculation.
- Boundary extraction.
- Object localization.

##### Q73. Explain `cv2.findContours()`.

**Answer:**

```python
contours, hierarchy = cv2.findContours(
    binary,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)
```

| Parameter | Purpose |
|---|---|
| `binary` | Input binary image |
| `RETR_EXTERNAL` | Retrieve outermost contours |
| `RETR_TREE` | Retrieve contours with full hierarchy |
| `CHAIN_APPROX_SIMPLE` | Compress straight contour segments |
| `CHAIN_APPROX_NONE` | Retain all boundary points |

Return values:

- `contours` contains detected contour coordinates.
- `hierarchy` describes relationships between contours in the selected retrieval mode.

##### Q74. What is a bounding box?

**Answer:** A bounding box is a rectangle surrounding a detected object.

Common representation:

\[
(x,y,w,h)
\]

Where:

- \(x\) = Left coordinate.
- \(y\) = Top coordinate.
- \(w\) = Width.
- \(h\) = Height.

OpenCV:

```python
x, y, w, h = cv2.boundingRect(contour)
```

##### Q75. Explain `cv2.rectangle()`.

**Answer:**

```python
cv2.rectangle(
    image,
    (x, y),
    (x+w-1, y+h-1),
    (0, 255, 0),
    2
)
```

| Parameter | Purpose |
|---|---|
| `image` | Image to modify |
| `(x,y)` | First corner |
| `(x+w-1,y+h-1)` | Opposite pixel corner |
| `(0,255,0)` | Green BGR color |
| `2` | Border thickness |

A thickness of `-1` creates a filled rectangle.

##### Q76. Explain `cv2.putText()`.

**Answer:**

```python
cv2.putText(
    image,
    "Person",
    (x, y-10),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.7,
    (0, 255, 0),
    2
)
```

| Parameter | Meaning |
|---|---|
| `"Person"` | Text to display |
| `(x,y-10)` | Text origin |
| `FONT_HERSHEY_SIMPLEX` | Font |
| `0.7` | Font scale |
| `(0,255,0)` | Text color |
| `2` | Stroke thickness |

##### Q77. Write a complete OpenCV program to preprocess an image and detect rectangular objects.

**Answer:**

```python
import cv2
import numpy as np

# Create grayscale image

image = np.zeros(
    (100, 160),
    dtype=np.uint8
)

image[20:70, 30:100] = 200

# Reduce noise

blur = cv2.GaussianBlur(
    image,
    (5, 5),
    0
)

# Binary threshold

_, mask = cv2.threshold(
    blur,
    127,
    255,
    cv2.THRESH_BINARY
)

# Detect edges

edges = cv2.Canny(blur, 50, 120)

# Detect contours

contours, _ = cv2.findContours(
    mask,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

result = cv2.cvtColor(
    image,
    cv2.COLOR_GRAY2BGR
)

# Draw bounding boxes

for contour in contours:

    x, y, w, h = cv2.boundingRect(contour)

    print(x, y, w, h)

    cv2.rectangle(
        result,
        (x, y),
        (x+w-1, y+h-1),
        (0, 255, 0),
        2
    )

print("Objects:", len(contours))

cv2.imwrite("detected.png", result)
```

**Output:**

```text
30 20 70 50
Objects: 1
```

**Explanation:**

- The object starts at \(x=30,y=20\).
- Width = \(100-30=70\).
- Height = \(70-20=50\).
- One external contour is detected.

For fixed-size filters, the main image-processing operations generally require \(O(HW)\) time.

---

### 11. Image Encoding and Decoding

##### Q78. What is image encoding?

**Answer:** Image encoding converts an image array into a specified image-file representation such as JPEG or PNG.

```python
success, encoded = cv2.imencode(
    ".jpg",
    image
)
```

Return values:

- `success` indicates whether encoding succeeded.
- `encoded` contains the encoded image bytes in a NumPy buffer.

##### Q79. What is image decoding?

**Answer:** Image decoding converts encoded image bytes into a pixel array.

```python
image = cv2.imdecode(
    buffer,
    cv2.IMREAD_COLOR
)
```

It is particularly useful when receiving uploaded images through an API.

##### Q80. What is the difference between `imread()` and `imdecode()`?

| `cv2.imread()` | `cv2.imdecode()` |
|---|---|
| Reads an image from a file path | Reads an image from an encoded memory buffer |
| Used for local images | Used for uploaded or transmitted images |
| Input is a filename | Input is encoded image data |
| Returns NumPy array | Returns NumPy array |

##### Q81. What is the difference between `imwrite()` and `imencode()`?

| `cv2.imwrite()` | `cv2.imencode()` |
|---|---|
| Writes an image to disk | Encodes an image in memory |
| Returns success status | Returns status and encoded buffer |
| Useful for file storage | Useful for APIs and transmission |

##### Q82. What is Base64 encoding?

**Answer:** Base64 converts binary data into a text representation using a set of 64 characters.

It is useful when image data must be transmitted inside JSON.

Important points:

- Base64 is reversible encoding.
- It provides no confidentiality.
- It increases data size by approximately 33%.
- It does not independently compress an image.

##### Q83. Write a Python program to encode an image into Base64 and decode it back.

**Answer:**

```python
import cv2
import numpy as np
import base64

image = np.zeros(
    (100, 100, 3),
    dtype=np.uint8
)

image[:, :] = [0, 255, 0]

# Encode image into PNG

success, buffer = cv2.imencode(
    ".png",
    image
)

if not success:
    raise ValueError("Encoding failed")

# Convert bytes into Base64 text

text = base64.b64encode(
    buffer
).decode("ascii")

# Decode Base64

raw = base64.b64decode(text)

# Convert bytes to NumPy buffer

array = np.frombuffer(
    raw,
    dtype=np.uint8
)

# Decode image

decoded = cv2.imdecode(
    array,
    cv2.IMREAD_COLOR
)

print(decoded.shape)
print(np.array_equal(image, decoded))
```

**Output:**

```text
(100, 100, 3)
True
```

PNG is lossless, so the decoded pixel values match the original image.

##### Q84. Why is `np.frombuffer()` used before `cv2.imdecode()`?

**Answer:** Base64 decoding returns raw encoded bytes.

`np.frombuffer()` interprets those bytes as a one-dimensional NumPy array without manually copying every individual byte.

```python
array = np.frombuffer(raw, dtype=np.uint8)
```

`cv2.imdecode()` then interprets the encoded image format and reconstructs its pixel array.

This pattern is present in your face recognition project's Python service.

---

### 12. Webcam and Video Processing

##### Q85. What is a video?

**Answer:** A video is a sequence of image frames displayed or captured over time.

For example, a video recorded at 30 FPS contains 30 frames per second.

\[
Total\ Frames=FPS\times Duration
\]

A 10-second video at 30 FPS contains:

\[
30\times10=\boxed{300\ frames}
\]

##### Q86. What is `cv2.VideoCapture()`?

**Answer:** `VideoCapture()` opens a video source.

```python
cap = cv2.VideoCapture(0)
```

| Input | Meaning |
|---|---|
| `0` | Default camera |
| `1` | Another available camera |
| `"video.mp4"` | Video file |
| Authorized stream URL | Network video source |

Important methods:

| Method | Purpose |
|---|---|
| `isOpened()` | Check whether source opened |
| `read()` | Read the next frame |
| `get()` | Retrieve video properties |
| `set()` | Request property changes |
| `release()` | Release the capture resource |

##### Q87. What does `ret, frame = cap.read()` return?

**Answer:**

```python
ret, frame = cap.read()
```

- `ret` is a boolean indicating whether reading succeeded.
- `frame` contains the captured image when reading succeeds.

Always check:

```python
if not ret:
    break
```

##### Q88. Write a Python program to capture webcam video and convert it into grayscale.

**Answer:**

```python
import cv2

cap = cv2.VideoCapture(0)

try:

    if not cap.isOpened():
        raise RuntimeError("Cannot open camera")

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        cv2.imshow("Camera", gray)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:

    cap.release()
    cv2.destroyAllWindows()
```

**Expected output:** A live grayscale camera preview. Press `q` to close it.

**Explanation:**

- `VideoCapture(0)` opens the default webcam.
- `read()` captures each frame.
- `cvtColor()` converts it into grayscale.
- `imshow()` displays it.
- `waitKey(1)` processes keyboard and window events.
- `release()` frees the camera.

##### Q89. Why do we use `cv2.waitKey(1) & 0xFF == ord("q")`?

**Answer:**

```python
cv2.waitKey(1)
```

Processes window events and waits briefly for a keyboard event.

```python
& 0xFF
```

Retains the lower eight bits of the returned key code.

```python
ord("q")
```

Returns the integer character code of `q`, which is 113.

The complete condition checks whether the user pressed `q`.

##### Q90. What is the difference between `waitKey(0)` and `waitKey(1)`?

| `waitKey(0)` | `waitKey(1)` |
|---|---|
| Waits indefinitely for a key | Requests a brief wait |
| Common for static images | Common for video processing |
| Stops progression until input | Allows continuous frame processing |

---

### 13. Haar Cascade Face Detection

##### Q91. What is Haar Cascade?

**Answer:** Haar Cascade is a classical machine learning-based object detection technique that uses Haar-like features and a sequence of trained classifiers to identify objects in images.

It is associated with the Viola-Jones object detection framework.

Common applications:

- Frontal face detection.
- Eye detection.
- Smile detection.
- Profile face detection.
- Other objects when suitable trained classifiers are available.

##### Q92. What is the Viola-Jones algorithm?

**Answer:** Viola-Jones is an object detection framework designed for efficient detection using simple image features.

It has four important concepts:

1. Haar-like features.
2. Integral images.
3. AdaBoost.
4. Cascade classifiers.

The original framework combines efficient rectangle-feature computation, feature selection through boosting and staged rejection of unlikely object regions.[2]

##### Q93. Explain the complete working of Haar Cascade.

**Answer:**

```mermaid
flowchart TD
    A["Input image"] --> B["Grayscale image"]
    B --> C["Integral image"]
    C --> D["Sliding windows at multiple scales"]
    D --> E{"Stage 1"}
    E -->|Fail| R["Reject window"]
    E -->|Pass| F{"Stage 2"}
    F -->|Fail| R
    F -->|Pass| G{"Remaining stages"}
    G -->|Fail| R
    G -->|Pass| H["Candidate face"]
    H --> I["Group overlapping detections"]
    I --> J["Final bounding boxes"]
```

**Working:**

1. Convert image into grayscale.
2. Calculate an integral image.
3. Examine image regions at different scales.
4. Evaluate trained Haar-like features.
5. Reject unlikely face regions early.
6. Pass promising regions through additional stages.
7. Group overlapping detections.
8. Return final face coordinates.

##### Q94. What are Haar-like features?

**Answer:** Haar-like features measure differences between rectangular regions of an image.

They can capture intensity patterns associated with facial structures.

For example:

- Eye regions are often darker than surrounding cheeks.
- The nose bridge may be brighter than adjacent regions.
- Different facial regions create characteristic intensity differences.

Common feature types:

| Feature | Purpose |
|---|---|
| Two-rectangle feature | Detect intensity transitions |
| Three-rectangle feature | Detect line-like patterns |
| Four-rectangle feature | Detect diagonal or checkerboard patterns |

##### Q95. How is a Haar-like feature calculated?

**Answer:**

A simple rectangle feature calculates:

\[
Feature=Sum(White\ Region)-Sum(Black\ Region)
\]

Suppose:

White region:

\[
\begin{bmatrix}
100&120\\
110&130
\end{bmatrix}
\]

Black region:

\[
\begin{bmatrix}
30&40\\
20&50
\end{bmatrix}
\]

White sum:

\[
100+120+110+130=460
\]

Black sum:

\[
30+40+20+50=140
\]

Feature value:

\[
460-140=\boxed{320}
\]

The feature response is evaluated using a learned decision rule.

##### Q96. What is an integral image?

**Answer:** An integral image stores cumulative pixel sums from the top-left corner to each location.

It allows rectangular sums to be calculated efficiently.

\[
II(x,y)=\sum_{i\leq x,j\leq y}I(i,j)
\]

##### Q97. Calculate the integral image of the following matrix.

\[
I=
\begin{bmatrix}
1&2&3\\
4&5&6\\
7&8&9
\end{bmatrix}
\]

**Answer:**

First row:

\[
1,\quad1+2=3,\quad1+2+3=6
\]

Second row:

\[
1+4=5
\]

\[
1+2+4+5=12
\]

\[
1+2+3+4+5+6=21
\]

Third row:

\[
1+4+7=12
\]

\[
1+2+4+5+7+8=27
\]

\[
1+2+\cdots+9=45
\]

Final integral image:

\[
\boxed{
\begin{bmatrix}
1&3&6\\
5&12&21\\
12&27&45
\end{bmatrix}}
\]

##### Q98. Write Python code to calculate an integral image.

**Answer:**

```python
import cv2
import numpy as np

image = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
], dtype=np.uint8)

integral = cv2.integral(image)

print(integral)
```

**Output:**

```text
[[ 0  0  0  0]
 [ 0  1  3  6]
 [ 0  5 12 21]
 [ 0 12 27 45]]
```

OpenCV adds an initial zero row and column to simplify boundary calculations.

##### Q99. How does an integral image reduce computation?

**Answer:** Without an integral image, calculating a rectangular sum may require visiting every pixel in that rectangle.

With an integral image, only four cumulative values are required.

\[
Sum=D-B-C+A
\]

Calculate the sum of:

\[
\begin{bmatrix}
5&6\\
8&9
\end{bmatrix}
\]

Using cumulative values:

\[
45-6-12+1=\boxed{28}
\]

Direct verification:

\[
5+6+8+9=28
\]

| Operation | Complexity |
|---|---|
| Build integral image | \(O(HW)\) |
| Rectangle sum after construction | \(O(1)\) |
| Direct sum of an \(h\times w\) region | \(O(hw)\) |

##### Q100. What is AdaBoost?

**Answer:** AdaBoost stands for Adaptive Boosting.

It combines multiple weak classifiers to create a stronger classifier.

**Working:**

1. Assign initial weights to training examples.
2. Train a weak classifier.
3. Identify incorrectly classified examples.
4. Increase their relative importance.
5. Train another weak classifier.
6. Repeat and combine the classifiers using weighted decisions.

In Viola-Jones, boosting also helps select informative Haar-like features from a large candidate collection.

##### Q101. What is a weak classifier?

**Answer:** A weak classifier is a simple classifier that performs better than random guessing under the relevant training distribution.

Example:

A simple intensity-difference threshold may distinguish some face regions from background regions.

Individually, it may have limited reliability. Combining many useful weak classifiers can create a more accurate decision.

##### Q102. What is a cascade classifier?

**Answer:** A cascade classifier contains multiple classification stages arranged sequentially.

- Early stages quickly reject obvious negative regions.
- Later stages perform more detailed evaluation.
- A candidate must pass every stage to be accepted.

##### Q103. Why is Haar Cascade computationally efficient?

**Answer:**

Three important reasons are:

1. Integral images calculate rectangular sums efficiently.
2. AdaBoost selects useful features.
3. Cascade stages reject most background regions early.

Example:

Suppose there are 10,000 candidate windows.

- Stage 1 rejects 8,000.
- Stage 2 rejects 1,500.
- Stage 3 evaluates only 500 remaining windows.

The expensive later-stage calculations are avoided for most windows.

##### Q104. What is sliding-window detection?

**Answer:** Sliding-window detection moves a fixed-size detection region across an image.

At each position, the classifier determines whether the target object is present.

For an input of width \(W\), height \(H\), window size \(w\times h\) and stride \(S\):

\[
N_x=\left\lfloor\frac{W-w}{S}\right\rfloor+1
\]

\[
N_y=\left\lfloor\frac{H-h}{S}\right\rfloor+1
\]

Total candidate windows:

\[
N_xN_y
\]

##### Q105. Why is multi-scale detection required?

**Answer:** Faces can appear at different sizes depending on their distance from the camera and image resolution.

A detector designed for one window size cannot directly handle every possible apparent object size.

Multi-scale detection examines multiple image scales to detect both smaller and larger faces.

---

### 14. Haar Cascade OpenCV Implementation

##### Q106. What is `cv2.CascadeClassifier()`?

**Answer:** It loads a pretrained cascade classifier, commonly stored as an XML file.

```python
import cv2

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

print(face_cascade.empty())
```

**Expected output:**

```text
False
```

`False` means the classifier loaded successfully.

##### Q107. What does the Haar Cascade XML file contain?

**Answer:** It contains trained detection information such as:

- Selected features.
- Feature positions and dimensions.
- Weak classifier thresholds.
- Stage thresholds.
- Cascade structure.
- Classifier parameters.

The XML file provides the previously learned detection model.

##### Q108. What is `detectMultiScale()`?

**Answer:** It detects objects at multiple scales and returns their bounding rectangles.

```python
faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=6,
    minSize=(80, 80)
)
```

Each returned detection contains:

```python
(x, y, width, height)
```

##### Q109. Explain `scaleFactor`, `minNeighbors` and `minSize`.

| Parameter | Purpose | Example |
|---|---|---|
| `scaleFactor` | Controls scale reduction between detection levels | 1.1 |
| `minNeighbors` | Controls required neighboring detection support | 6 |
| `minSize` | Minimum acceptable object dimensions | (80,80) |
| `maxSize` | Maximum acceptable object dimensions | (400,400) |

These parameters control the scale search, candidate grouping and object-size limits.[3]

##### Q110. What happens when `scaleFactor` increases?

**Answer:**

| Smaller scaleFactor | Larger scaleFactor |
|---|---|
| More scale levels | Fewer scale levels |
| Higher computation | Lower computation |
| Finer object-size search | Coarser object-size search |
| Can detect more intermediate sizes | May miss some object sizes |

Example:

For an initial width of 1,100 pixels:

With `scaleFactor=1.1`:

\[
1100/1.1=1000
\]

With `scaleFactor=1.25`:

\[
1100/1.25=880
\]

##### Q111. What happens when `minNeighbors` increases?

**Answer:**

- Requires stronger support from nearby candidate detections.
- Generally reduces false positives.
- Can increase missed detections.
- Makes the detection acceptance condition stricter.

`minNeighbors` is related to overlapping candidate rectangles. It does not represent the number of nearest neighbors in KNN classification.

##### Q112. What happens if `minSize=(100,100)`?

**Answer:** Detected object regions smaller than the configured minimum size are excluded.

**Advantages:**

- Avoids processing certain small candidates.
- Can reduce small false detections.

**Disadvantage:** It can miss distant faces occupying fewer than 100 × 100 pixels.

##### Q113. Write a complete Python program for face detection using Haar Cascade.

**Answer:**

This program uses a built-in sample photograph from Scikit-image.

```python
import cv2
from skimage import data

# Load sample image

image = cv2.cvtColor(
    data.astronaut(),
    cv2.COLOR_RGB2BGR
)

# Load pretrained classifier

cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

if cascade.empty():
    raise RuntimeError("Classifier not loaded")

# Convert to grayscale

gray = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2GRAY
)

# Detect faces

faces = cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=6,
    minSize=(80, 80)
)

# Draw bounding boxes

for x, y, w, h in faces:

    cv2.rectangle(
        image,
        (x, y),
        (x+w-1, y+h-1),
        (0, 255, 0),
        2
    )

    cv2.putText(
        image,
        "Face",
        (x, y-7),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 0),
        2
    )

    print(x, y, w, h)

print("Faces detected:", len(faces))

cv2.imwrite("face_detection.png", image)
```

**Verified output in the practice environment:**

```text
174 64 99 99
Faces detected: 1
```

Interpretation:

- X-coordinate = 174.
- Y-coordinate = 64.
- Width = 99.
- Height = 99.

The exact bounding rectangle can vary across OpenCV versions.

##### Q114. Write a program for real-time webcam face detection.

**Answer:**

```python
import cv2

cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

if cascade.empty():
    raise RuntimeError("Cascade loading failed")

cap = cv2.VideoCapture(0)

try:

    if not cap.isOpened():
        raise RuntimeError("Camera unavailable")

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        faces = cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=6,
            minSize=(80, 80)
        )

        for x, y, w, h in faces:

            cv2.rectangle(
                frame,
                (x, y),
                (x+w-1, y+h-1),
                (0, 255, 0),
                2
            )

        cv2.imshow("Face Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:

    cap.release()
    cv2.destroyAllWindows()
```

**Expected output:** A camera preview containing green rectangles around detected frontal faces.

##### Q115. What are the advantages and limitations of Haar Cascade?

| Advantages | Limitations |
|---|---|
| Lightweight implementation | Sensitive to face orientation |
| CPU-friendly in many applications | Sensitive to lighting variations |
| Pretrained classifiers available | Can generate false positives |
| Simple OpenCV integration | Can miss small or partially covered faces |
| Useful in controlled environments | Limited robustness in complex scenes |

---

### 15. Local Binary Patterns — LBP

##### Q116. What is LBP?

**Answer:** LBP stands for Local Binary Pattern.

It is a texture description technique that compares a center pixel with surrounding pixels and converts the comparisons into a binary pattern.

Applications:

- Face recognition.
- Texture classification.
- Surface inspection.
- Image feature extraction.

##### Q117. How does the LBP algorithm work?

**Answer:**

1. Select a center pixel.
2. Identify its neighboring pixels.
3. Compare each neighbor with the center.
4. Assign 1 if the neighbor is greater than or equal to the center.
5. Otherwise, assign 0.
6. Read the resulting binary pattern in a fixed order.
7. Convert it into a decimal number.
8. Repeat across the image.

Mathematically:

\[
LBP_{P,R}=\sum_{p=0}^{P-1}s(g_p-g_c)2^p
\]

Where:

\[
s(x)=
\begin{cases}
1 & x\geq0\\
0 & x<0
\end{cases}
\]

- \(g_c\) = Center intensity.
- \(g_p\) = Neighbor intensity.
- \(P\) = Number of neighbors.
- \(R\) = Radius.

##### Q118. Calculate LBP for the following 3 × 3 image region.

\[
\begin{bmatrix}
60&45&70\\
20&50&55\\
80&40&50
\end{bmatrix}
\]

Use clockwise order starting from the top-left neighbor, with the first comparison as the most significant bit.

**Answer:**

Center pixel:

\[
g_c=50
\]

Compare all neighbors.

| Position | Value | Comparison | Bit |
|---|---:|---|---:|
| Top-left | 60 | 60 ≥ 50 | 1 |
| Top | 45 | 45 < 50 | 0 |
| Top-right | 70 | 70 ≥ 50 | 1 |
| Right | 55 | 55 ≥ 50 | 1 |
| Bottom-right | 50 | 50 ≥ 50 | 1 |
| Bottom | 40 | 40 < 50 | 0 |
| Bottom-left | 80 | 80 ≥ 50 | 1 |
| Left | 20 | 20 < 50 | 0 |

Binary pattern:

\[
10111010
\]

Decimal conversion:

\[
1(128)+0(64)+1(32)+1(16)
\]

\[
+1(8)+0(4)+1(2)+0(1)
\]

\[
=128+32+16+8+2
\]

\[
\boxed{LBP=186}
\]

**Important:** The decimal value depends on the chosen starting position and bit order. Implementations may use a different consistent convention.

##### Q119. Write a Python program to calculate an LBP value manually.

**Answer:**

```python
import numpy as np

image = np.array([
    [60, 45, 70],
    [20, 50, 55],
    [80, 40, 50]
])

center = image[1, 1]

neighbors = [
    image[0, 0],
    image[0, 1],
    image[0, 2],
    image[1, 2],
    image[2, 2],
    image[2, 1],
    image[2, 0],
    image[1, 0]
]

binary = ""

for value in neighbors:

    if value >= center:
        binary += "1"
    else:
        binary += "0"

decimal = int(binary, 2)

print("Binary:", binary)
print("Decimal:", decimal)
```

**Output:**

```text
Binary: 10111010
Decimal: 186
```

##### Q120. Why does LBP use neighboring pixel comparisons?

**Answer:** Local comparisons capture texture patterns such as:

- Flat regions.
- Edges.
- Corners.
- Small intensity variations.

A uniform brightness increase can preserve the relative ordering of neighboring pixels.

Example:

Original:

\[
60\geq50\Rightarrow1
\]

After increasing both values by 20:

\[
80\geq70\Rightarrow1
\]

This provides some robustness to monotonic intensity changes when pixel values are not clipped or otherwise distorted.

##### Q121. How many possible binary patterns exist for eight neighbors?

**Answer:**

Each comparison has two possible values.

\[
Patterns=2^P
\]

For eight neighbors:

\[
2^8=\boxed{256}
\]

Possible decimal values range from 0 to 255.

For 16 neighbors:

\[
2^{16}=\boxed{65536}
\]

---

### 16. LBPH Face Recognition

##### Q122. What is LBPH?

**Answer:** LBPH stands for Local Binary Patterns Histograms.

It is a classical face recognition technique that represents facial texture using local binary patterns and regional histograms.

It compares an input face representation against stored training representations to determine the closest identity.

##### Q123. Explain the complete working of LBPH.

**Answer:**

```mermaid
flowchart TD
    A["Detected face"] --> B["Grayscale and resize"]
    B --> C["Calculate local binary patterns"]
    C --> D["Divide into grid regions"]
    D --> E["Calculate regional histograms"]
    E --> F["Concatenate histograms"]
    F --> G["Compare with stored representations"]
    G --> H{"Distance acceptable?"}
    H -->|Yes| I["Recognized identity"]
    H -->|No| J["Unknown person"]
```

**Step 1 — Image preprocessing**

- Detect the face region.
- Convert to grayscale.
- Resize to consistent dimensions.
- Apply appropriate preprocessing.

**Step 2 — Calculate LBP**

Compare neighboring intensities with each center pixel to generate texture codes.

**Step 3 — Divide into regions**

Divide the LBP image into local grid cells.

**Step 4 — Calculate histograms**

Count the occurrence of different binary patterns within every region.

**Step 5 — Combine histograms**

Concatenate regional histograms into a feature vector.

**Step 6 — Recognition**

Compare the new feature vector with stored training histograms.

**Step 7 — Decision**

Return the closest matching identity if the distance satisfies the acceptance policy.

##### Q124. Why does LBPH divide an image into multiple regions?

**Answer:** A single global histogram loses information about where texture patterns occur.

For face recognition, spatial location matters.

- Forehead texture occurs in the upper region.
- Eye texture occurs around the upper-middle region.
- Mouth texture occurs in the lower region.

Regional histograms preserve approximate spatial information.

##### Q125. What are the parameters of LBPH?

**Answer:**

```python
recognizer = cv2.face.LBPHFaceRecognizer_create(
    radius=1,
    neighbors=8,
    grid_x=8,
    grid_y=8
)
```

| Parameter | Common default | Purpose |
|---|---:|---|
| `radius` | 1 | Distance from center to sampled neighbors |
| `neighbors` | 8 | Number of sampled neighboring points |
| `grid_x` | 8 | Number of horizontal grid divisions |
| `grid_y` | 8 | Number of vertical grid divisions |
| `threshold` | Very large by default | Maximum matching distance used for rejection |

OpenCV documents these parameters and provides a native threshold for rejecting distant matches.[4]

##### Q126. What happens when the LBPH radius increases?

**Answer:**

- A larger spatial neighborhood is examined.
- Broader texture patterns may be captured.
- Fine local details can receive less emphasis.
- The valid LBP image region becomes smaller near boundaries.

The best radius depends on face resolution and texture characteristics.

##### Q127. What happens when the number of LBPH neighbors increases?

**Answer:**

- More comparison points are considered.
- More possible binary patterns exist.
- Histogram dimensionality grows exponentially for standard full-pattern LBPH.
- Memory and computation increase.

\[
Number\ of\ bins=2^{neighbors}
\]

##### Q128. Calculate the LBPH feature vector length for eight neighbors and an 8 × 8 grid.

**Answer:**

Number of grid cells:

\[
8\times8=64
\]

Histogram bins per cell:

\[
2^8=256
\]

Feature length:

\[
64\times256
\]

\[
\boxed{16384}
\]

The standard OpenCV LBPH implementation produces a histogram of shape:

```text
(1, 16384)
```

This was verified in the supplied practice program.

##### Q129. Calculate the feature length for eight neighbors and a 4 × 4 grid.

**Answer:**

\[
Feature\ Length=Grid_X\times Grid_Y\times2^{Neighbors}
\]

\[
=4\times4\times256
\]

\[
\boxed{4096}
\]

Increasing grid divisions from 4 × 4 to 8 × 8 increases the feature length four times.

##### Q130. How does LBPH recognize a person?

**Answer:**

Suppose a new face is compared with stored training samples.

| Stored identity | Histogram distance |
|---|---:|
| Person A | 85 |
| Person B | 42 |
| Person C | 105 |

The smallest distance is 42.

Therefore, Person B is the nearest match.

If the maximum acceptable distance is 60, Person B is accepted.

If the maximum acceptable distance is 35, the observation is rejected as unknown.

##### Q131. What is the difference between LBPH distance and confidence?

**Answer:** OpenCV's LBPH `predict()` returns a candidate label and a distance-like value commonly named confidence in examples.

```python
label, distance = recognizer.predict(face)
```

For LBPH:

- Smaller distance generally indicates a closer match.
- Larger distance generally indicates a weaker match.
- Distance is not restricted to 0–100.
- Distance is not a calibrated probability.

##### Q132. How does your project convert LBPH distance into confidence?

**Answer:** Your actual recognition endpoint uses:

```python
confidence = max(
    0,
    int(100 * (1 - float(distance) / 300))
)
```

The default configured matching threshold is 77.

The identity is accepted when:

```python
confidence > MATCH_THRESHOLD
```

Example:

For distance 60:

\[
Confidence=100\left(1-\frac{60}{300}\right)
\]

\[
=100(0.8)=80
\]

\[
\boxed{Confidence=80}
\]

Since:

\[
80>77
\]

The candidate identity is accepted.

##### Q133. Calculate recognition decisions using the actual project formula.

| LBPH distance | Derived confidence | Default decision |
|---:|---:|---|
| 0 | 100 | Accepted |
| 30 | 90 | Accepted |
| 60 | 80 | Accepted |
| 66 | 78 | Accepted |
| 67 | 77 | Unknown |
| 69 | 77 | Unknown |
| 90 | 70 | Unknown |
| 150 | 50 | Unknown |
| 300 | 0 | Unknown |
| 350 | 0 | Unknown |

**Important:** The project uses `>` rather than `>=`.

A confidence value of exactly 77 is rejected under the default configuration.

##### Q134. Does a recognition confidence of 90 mean the model has 90% accuracy?

**Answer:** No.

The project's confidence is calculated from an individual LBPH distance using a manually defined formula.

Accuracy requires evaluation against independently labeled observations.

\[
Accuracy=\frac{Correct\ Predictions}{Total\ Predictions}
\]

For example, if 180 out of 200 independent observations are correctly classified:

\[
Accuracy=\frac{180}{200}\times100
\]

\[
\boxed{90\%}
\]

The individual recognition score and measured system accuracy represent different quantities.

##### Q135. What are `train()`, `update()`, `predict()`, `write()` and `read()` in LBPH?

| Method | Purpose |
|---|---|
| `train()` | Train using supplied images and identity labels |
| `update()` | Add training observations to an existing compatible model |
| `predict()` | Return nearest identity and matching distance |
| `write()` | Serialize model information to a file |
| `read()` | Load previously saved model information |

Example:

```python
recognizer.train(faces, labels)

recognizer.write("classifier.xml")

recognizer.read("classifier.xml")

label, distance = recognizer.predict(face)
```

##### Q136. Write a complete working program demonstrating LBPH training and prediction.

**Answer:**

The following program uses two synthetic texture categories to demonstrate the LBPH API without requiring personal facial images.

```python
import cv2
import numpy as np

# Generate sample textures

y, x = np.indices((128, 128))

vertical = (
    (x // 8 % 2) * 255
).astype(np.uint8)

horizontal = (
    (y // 8 % 2) * 255
).astype(np.uint8)

# Create model

model = cv2.face.LBPHFaceRecognizer_create()

# Training samples

images = [vertical, horizontal]

labels = np.array(
    [1, 2],
    dtype=np.int32
)

# Train model

model.train(images, labels)

# Create a slightly shifted test pattern

test = np.roll(
    vertical,
    1,
    axis=1
)

# Predict

label, distance = model.predict(test)

print("Label:", label)
print("Distance:", round(distance, 3))

print(
    "Histogram shape:",
    model.getHistograms()[0].shape
)
```

**Verified output:**

```text
Label: 1
Distance: 3.319
Histogram shape: (1, 16384)
```

**Explanation:**

- Label 1 represents vertical texture.
- Label 2 represents horizontal texture.
- The test pattern resembles the vertical training texture.
- LBPH predicts label 1.

This demonstrates the algorithm's interface and texture matching. It provides no face recognition accuracy benchmark.

##### Q137. What are the advantages and limitations of LBPH?

| Advantages | Limitations |
|---|---|
| Lightweight computation | Sensitive to significant pose changes |
| Works with grayscale images | Sensitive to inconsistent preprocessing |
| Can work with limited training data | Limited robustness to occlusion |
| Supports incremental updates | Matching cost increases with stored samples |
| Simple implementation | Generally less robust than strong modern embeddings |
| Suitable for local processing | Cannot independently verify liveness |

##### Q138. Compare Haar Cascade, LBP and LBPH.

| Haar Cascade | LBP | LBPH |
|---|---|---|
| Object detector | Texture descriptor | Texture-based recognition algorithm |
| Uses Haar-like features | Uses neighboring intensity comparisons | Uses regional LBP histograms |
| Produces bounding boxes | Produces binary pattern codes | Produces predicted identity and distance |
| Finds facial regions | Describes texture | Compares facial texture representations |

---

### 17. Modern Computer Vision

##### Q139. What is the difference between image classification, object detection and segmentation?

| Classification | Object Detection | Segmentation |
|---|---|---|
| Identifies image categories | Identifies and locates objects | Identifies relevant pixels |
| Outputs class scores | Outputs boxes, classes and scores | Outputs pixel-level masks |
| Example — Vehicle present | Example — Three vehicle locations | Example — Exact vehicle boundaries |

##### Q140. What is the difference between semantic and instance segmentation?

**Answer:**

**Semantic segmentation**

Assigns a class label to each pixel.

All person pixels may receive the same class label.

**Instance segmentation**

Separately identifies individual objects belonging to the same category.

For three people:

- Semantic segmentation identifies person pixels.
- Instance segmentation produces three separate person masks.

##### Q141. What is Intersection over Union (IoU)?

**Answer:** IoU measures the overlap between two bounding boxes.

\[
\boxed{
IoU=\frac{Area\ of\ Intersection}{Area\ of\ Union}
}
\]

\[
Union=Area_A+Area_B-Intersection
\]

| IoU | Meaning |
|---:|---|
| 0 | No overlapping area |
| 0.5 | Partial overlap |
| 1 | Identical boxes |

##### Q142. Calculate IoU for two bounding boxes.

Use continuous corner coordinates.

- Box A = `(0, 0, 100, 100)`.
- Box B = `(10, 10, 110, 110)`.

**Answer:**

Area of box A:

\[
100\times100=10000
\]

Area of box B:

\[
100\times100=10000
\]

Intersection width:

\[
100-10=90
\]

Intersection height:

\[
100-10=90
\]

Intersection area:

\[
90\times90=8100
\]

Union area:

\[
10000+10000-8100=11900
\]

IoU:

\[
\frac{8100}{11900}
\]

\[
\boxed{IoU=0.6807}
\]

##### Q143. What is Non-Maximum Suppression (NMS)?

**Answer:** NMS removes redundant overlapping detection boxes that likely represent the same object.

**Working:**

1. Remove candidates below the confidence threshold.
2. Sort remaining boxes by confidence.
3. Select the highest-confidence box.
4. Calculate its IoU with remaining candidates.
5. Suppress sufficiently overlapping duplicate candidates.
6. Repeat until no candidates remain.

NMS is commonly applied separately for each object class.

##### Q144. Solve an NMS numerical question.

Suppose three same-class detections exist.

| Box | Confidence | Relationship |
|---|---:|---|
| A | 0.94 | Highest confidence |
| B | 0.88 | IoU with A = 0.68 |
| C | 0.80 | No overlap with A or B |

NMS threshold = 0.5.

**Answer:**

- Select A because it has the highest confidence.
- B overlaps with A by 0.68.
- Since \(0.68>0.5\), suppress B.
- C has no overlap, so retain C.

\[
\boxed{Selected\ Boxes=A,\ C}
\]

##### Q145. Write Python code to perform Non-Maximum Suppression.

**Answer:**

```python
import cv2

boxes = [
    [0, 0, 100, 100],
    [10, 10, 100, 100],
    [180, 0, 100, 100]
]

scores = [0.94, 0.88, 0.80]

indices = cv2.dnn.NMSBoxes(
    boxes,
    scores,
    score_threshold=0.5,
    nms_threshold=0.5
)

print(indices)
```

**Verified output:**

```text
[0 2]
```

Here, OpenCV's boxes use `(x, y, width, height)`.

##### Q146. What is the difference between confidence threshold and NMS threshold?

| Confidence threshold | NMS threshold |
|---|---|
| Evaluates individual detection scores | Evaluates overlap between candidate boxes |
| Removes low-scoring detections | Removes redundant overlapping detections |
| Based on confidence | Based on IoU |

Increasing the confidence threshold generally reduces detections.

Increasing the NMS IoU threshold generally allows more overlapping boxes to remain.

---

### 18. Object Detection Evaluation

##### Q147. How are TP, FP and FN determined in object detection?

**Answer:** A prediction is evaluated against ground-truth objects using criteria such as class correctness and an IoU threshold.

Suppose the IoU threshold is 0.5.

| Condition | Result |
|---|---|
| Correct class and sufficient overlap with an unmatched ground-truth object | TP |
| Incorrect class | FP for the predicted class |
| Insufficient overlap | FP |
| Duplicate detection of an already matched object | FP |
| Ground-truth object remains unmatched | FN |

##### Q148. A detector predicts 12 people in an image containing 10 actual people. Eight predictions are correct. Calculate precision, recall and F1-score.

**Answer:**

\[
TP=8
\]

\[
FP=12-8=4
\]

\[
FN=10-8=2
\]

Precision:

\[
P=\frac8{8+4}=0.6667
\]

Recall:

\[
R=\frac8{8+2}=0.8
\]

F1-score:

\[
F1=\frac{2(8)}{16+4+2}
\]

\[
=\frac{16}{22}=0.7273
\]

\[
\boxed{Precision=66.67\%}
\]

\[
\boxed{Recall=80\%}
\]

\[
\boxed{F1=72.73\%}
\]

##### Q149. What is Average Precision in object detection?

**Answer:** Average Precision, or AP, summarizes the precision-recall relationship for a particular object class under a defined matching protocol.

**Working:**

1. Rank predictions by confidence.
2. Match predictions against ground-truth boxes.
3. Calculate precision and recall as detections are included.
4. Construct the precision-recall curve.
5. Calculate AP according to the selected evaluation convention.

##### Q150. What is mAP?

**Answer:** mAP stands for Mean Average Precision.

It averages AP across evaluated classes.

\[
mAP=\frac{AP_1+AP_2+\cdots+AP_n}{n}
\]

Example:

| Object | AP |
|---|---:|
| Person | 0.90 |
| Car | 0.80 |
| Bike | 0.70 |

\[
mAP=\frac{0.90+0.80+0.70}{3}
\]

\[
\boxed{mAP=0.80=80\%}
\]

##### Q151. What is the difference between mAP@0.5 and mAP@0.5:0.95?

| mAP@0.5 | mAP@0.5:0.95 |
|---|---|
| Uses an IoU threshold of 0.5 | Averages across multiple IoU thresholds |
| More tolerant of localization errors | Tests increasingly precise localization |
| Generally produces a higher score | Generally produces a lower score |

COCO-style evaluation uses ten IoU thresholds from 0.50 through 0.95 in steps of 0.05.[5]

---

### 19. YOLO and SSD

##### Q152. What is YOLO?

**Answer:** YOLO stands for You Only Look Once.

It is a family of real-time object detection models that predicts object locations and categories using a single network pass.

The original YOLO approach framed object detection as joint prediction of bounding boxes and class information directly from an image.[6]

##### Q153. How does YOLO work?

**Answer:**

1. Receive an input image.
2. Resize and normalize it according to the model.
3. Extract features using the backbone.
4. Combine features at appropriate scales.
5. Predict bounding boxes and class scores.
6. Filter low-confidence predictions.
7. Apply the model's required postprocessing, often NMS.
8. Display final detections.

```mermaid
flowchart TD
    A["Input image"] --> B["Feature extraction backbone"]
    B --> C["Multi-scale features"]
    C --> D["Detection head"]
    D --> E["Boxes and class scores"]
    E --> F["Filtering and postprocessing"]
    F --> G["Final objects"]
```

Specific YOLO versions differ in their detection heads, anchor usage and postprocessing.

##### Q154. What are the backbone, neck and head in object detection?

| Component | Purpose |
|---|---|
| Backbone | Extract visual features |
| Neck | Combine features from different scales |
| Head | Predict classes, boxes and related scores |

The backbone learns visual representations. The detection head converts those representations into object predictions.

##### Q155. Why is YOLO useful for real-time CCTV applications?

**Answer:**

- Efficient single-stage inference.
- Detects multiple objects in one image.
- Supports person and vehicle detection.
- Lightweight variants are available.
- Can be deployed on suitable accelerated hardware.
- Can be integrated with object tracking.

Actual real-time performance depends on hardware, model size, image resolution and the complete processing pipeline.

##### Q156. What is SSD?

**Answer:** SSD stands for Single Shot MultiBox Detector.

It is a single-stage detector that predicts object categories and bounding-box adjustments using feature maps at different scales.

The original SSD architecture uses predefined default boxes with different sizes and aspect ratios.[7]

##### Q157. Compare YOLO, SSD and Faster R-CNN.

| Property | YOLO | SSD | Faster R-CNN |
|---|---|---|---|
| Detection approach | Single-stage | Single-stage | Two-stage |
| Region proposal network | Generally absent | Absent | Present |
| Detection speed | Often high | Often high | Often lower |
| Multi-scale handling | Version-dependent | Multiple feature maps | Architecture-dependent |
| Suitable use | Real-time detection | Efficient detection | Applications prioritizing detection quality |

The final comparison should use the actual model versions, dataset and target hardware.

---

### 20. Modern Face Recognition

##### Q158. What is the difference between face detection and face recognition?

| Face Detection | Face Recognition |
|---|---|
| Determines whether a face is present | Determines whose face it is |
| Returns face location | Returns identity or similarity |
| No enrolled identity required | Usually requires identity references |
| Example — Haar Cascade | Example — LBPH, FaceNet-based matching |

##### Q159. What is the difference between face verification and identification?

| Face Verification | Face Identification |
|---|---|
| One-to-one comparison | One-to-many comparison |
| Verifies a claimed identity | Searches for a matching identity |
| “Is this person Chirag?” | “Who is this person?” |
| Compares with one claimed identity's references | Compares against an identity gallery |

##### Q160. What is face alignment?

**Answer:** Face alignment adjusts the position, orientation and scale of a facial image using facial landmarks.

Common landmarks include:

- Left eye.
- Right eye.
- Nose.
- Mouth corners.

**Purpose:**

- Reduce rotation differences.
- Standardize face orientation.
- Improve consistency between enrollment and recognition.
- Reduce variations unrelated to identity.

##### Q161. What is a face embedding?

**Answer:** A face embedding is a numerical vector representing identity-related facial features learned by a model.

Example:

```python
embedding = [
    0.12,
    -0.45,
    0.73,
    0.29
]
```

Practical face recognition models often generate vectors containing hundreds of values.

Images of the same person are ideally mapped close together in embedding space, while different identities are separated.

##### Q162. What is the workflow of embedding-based face recognition?

**Answer:**

```mermaid
flowchart TD
    A["Camera image"] --> B["Face detection"]
    B --> C["Face landmarks and alignment"]
    C --> D["Model-specific preprocessing"]
    D --> E["Embedding network"]
    E --> F["Feature vector"]
    F --> G["Compare with enrolled references"]
    G --> H{"Match accepted?"}
    H -->|Yes| I["Recognized identity"]
    H -->|No| J["Unknown identity"]
```

During enrollment, reference embeddings are registered.

During recognition, new embeddings are compared with stored references.

##### Q163. What is FaceNet?

**Answer:** FaceNet is a deep learning approach that maps facial images into an embedding space where distances represent facial similarity.

The original FaceNet work introduced a 128-dimensional representation and used triplet-based learning.[8]

##### Q164. What is triplet loss?

**Answer:** Triplet loss uses three observations.

| Observation | Meaning |
|---|---|
| Anchor | Reference face |
| Positive | Another image of the same person |
| Negative | Image of a different person |

The objective is to make the anchor closer to the positive than to the negative by a suitable margin.

\[
L=\max(0,d(A,P)-d(A,N)+\alpha)
\]

Here, \(d\) can represent squared Euclidean distance.

##### Q165. Calculate triplet loss if the anchor-positive distance is 0.4, anchor-negative distance is 0.7 and margin is 0.5.

**Answer:**

\[
L=\max(0,0.4-0.7+0.5)
\]

\[
=\max(0,0.2)
\]

\[
\boxed{L=0.2}
\]

The negative is farther away, but the separation is smaller than the required margin.

##### Q166. What is ArcFace?

**Answer:** ArcFace is a face recognition training approach based on additive angular margin loss.

It encourages:

- Smaller angular differences between embeddings of the same identity.
- Greater angular separation between different identities.
- More discriminative facial representations.

ArcFace introduces an angular margin into the classification-based training objective.[9]

##### Q167. Compare FaceNet and ArcFace.

| FaceNet | ArcFace |
|---|---|
| Original approach uses triplet loss | Uses additive angular margin loss |
| Learns distance-based embedding relationships | Learns angularly separated representations |
| Uses anchor, positive and negative examples | Uses identity classification with angular margin |
| Suitable for embedding matching | Suitable for embedding matching |

##### Q168. What is cosine similarity?

**Answer:** Cosine similarity measures the similarity between vectors based on their direction.

\[
Cosine\ Similarity=
\frac{A\cdot B}{\|A\|\|B\|}
\]

| Value | Meaning |
|---:|---|
| 1 | Same direction |
| 0 | Orthogonal vectors |
| −1 | Opposite directions |

Higher cosine similarity generally indicates a closer embedding match.

##### Q169. Calculate cosine similarity between A = [1,2] and B = [2,4].

**Answer:**

Dot product:

\[
A\cdot B=1(2)+2(4)=10
\]

Magnitudes:

\[
\|A\|=\sqrt{1+4}=\sqrt5
\]

\[
\|B\|=\sqrt{4+16}=\sqrt{20}
\]

\[
Similarity=\frac{10}{\sqrt5\sqrt{20}}
\]

\[
=\frac{10}{10}
\]

\[
\boxed1
\]

##### Q170. What is the difference between cosine similarity and Euclidean distance?

| Cosine similarity | Euclidean distance |
|---|---|
| Measures vector direction similarity | Measures geometric separation |
| Higher value generally means closer match | Lower value means closer match |
| Commonly ranges from −1 to 1 | Ranges from 0 upward |
| Ignores vector magnitude for nonzero vectors | Depends on vector magnitudes |

For unit-normalized embeddings:

\[
\|A-B\|^2=2-2\cos(A,B)
\]

Therefore, both metrics produce equivalent rankings for unit-normalized vectors.

##### Q171. Compare LBPH and deep learning-based face recognition.

| LBPH | Deep Learning Embeddings |
|---|---|
| Hand-designed local texture representation | Learned facial representation |
| Uses regional histograms | Uses embedding vectors |
| Simple training | Usually relies on substantial model training |
| Can work with limited local samples | Can use pretrained networks for enrollment |
| Sensitive to significant pose changes | Often more robust to realistic variations |
| Low computational requirements in small systems | Depends on model and hardware |
| Distance-based comparison | Distance or similarity-based comparison |

---

### 21. Biometric Evaluation

##### Q172. What is False Acceptance Rate (FAR)?

**Answer:** FAR measures how often an unauthorized identity is incorrectly accepted in a verification system.

\[
FAR=
\frac{False\ Acceptances}{Total\ Impostor\ Attempts}
\times100
\]

Example:

- Impostor attempts = 1,000.
- False acceptances = 5.

\[
FAR=\frac5{1000}\times100
\]

\[
\boxed{0.5\%}
\]

##### Q173. What is False Rejection Rate (FRR)?

**Answer:** FRR measures how often a genuine identity is incorrectly rejected.

\[
FRR=
\frac{False\ Rejections}{Total\ Genuine\ Attempts}
\times100
\]

Example:

- Genuine attempts = 500.
- False rejections = 20.

\[
FRR=\frac{20}{500}\times100
\]

\[
\boxed{4\%}
\]

##### Q174. What is Equal Error Rate (EER)?

**Answer:** EER is the error rate at the operating threshold where FAR and FRR are equal, or approximately equal through interpolation.

Example:

| Similarity threshold | FAR | FRR |
|---:|---:|---:|
| 0.50 | 10% | 1% |
| 0.60 | 6% | 2% |
| 0.70 | 3% | 3% |
| 0.80 | 1% | 7% |
| 0.90 | 0.2% | 15% |

At threshold 0.70:

\[
FAR=FRR=3\%
\]

\[
\boxed{EER=3\%}
\]

Lower EER generally indicates better verification separation under comparable evaluation conditions.

The operational threshold may differ from the EER threshold.

##### Q175. What happens when the face recognition threshold becomes stricter?

**Answer:**

| Stricter acceptance | More permissive acceptance |
|---|---|
| Fewer false acceptances | More false acceptances |
| More false rejections | Fewer false rejections |
| Greater restriction on access | Greater convenience for genuine users |

**Important difference:**

- For similarity-based matching, increasing the minimum similarity makes acceptance stricter.
- For distance-based matching, decreasing the maximum allowable distance makes acceptance stricter.

##### Q176. Which metric is more important in a high-security access-control system?

**Answer:**

“I would prioritize a sufficiently low false acceptance rate because accepting an unauthorized person can create a security incident. I would also monitor false rejection rates to ensure genuine employees can use the system reliably. I would select the threshold using representative validation data and evaluate it on independent genuine and impostor attempts.”

##### Q177. How would you properly evaluate a face recognition system?

**Answer:**

- Collect separate enrollment and test images.
- Include genuine and unknown identities.
- Test different lighting conditions.
- Test different camera angles.
- Test different distances from the camera.
- Separate capture sessions to avoid near-duplicate images.
- Calculate FAR and FRR for verification.
- Measure identification errors separately for gallery searches.
- Measure inference latency and throughput.
- Evaluate liveness and presentation-attack handling separately.

---

### 22. Object Tracking and Motion Detection

##### Q178. What is object tracking?

**Answer:** Object tracking follows detected objects across consecutive video frames and maintains their identities over time.

Example:

| Frame | Detection |
|---|---|
| Frame 1 | Person ID 1 enters |
| Frame 2 | Person ID 1 moves forward |
| Frame 3 | Person ID 1 crosses a line |

Tracking helps determine movement direction, duration and repeated appearances.

##### Q179. What is the difference between object detection and object tracking?

| Object Detection | Object Tracking |
|---|---|
| Locates objects in individual frames | Associates objects across frames |
| Returns bounding boxes and classes | Also maintains track IDs |
| Can operate independently on an image | Uses temporal information |
| Determines what is present | Determines how objects move |

A tracking ID represents a tracked object. It does not necessarily reveal the person's real identity.

##### Q180. What are common object tracking algorithms?

| Algorithm | Main idea |
|---|---|
| Centroid tracking | Match objects using center-point distances |
| Kalman Filter | Predict and correct estimated motion |
| SORT | Motion prediction and detection assignment |
| DeepSORT | Adds learned appearance information |
| ByteTrack | Uses detections at multiple confidence levels for association |
| Optical Flow | Estimates apparent pixel movement |

##### Q181. What is a Kalman Filter?

**Answer:** A Kalman Filter estimates a changing system's state using noisy measurements.

Two main steps:

1. **Prediction:** Estimate the object's next position using its previous state.
2. **Correction:** Update the prediction using the latest observation.

It helps maintain smoother tracking when detections contain noise or are temporarily missing.

##### Q182. What is motion detection?

**Answer:** Motion detection identifies changes between consecutive video frames or between a frame and a background model.

Common approaches:

- Frame differencing.
- Background subtraction.
- Optical flow.

##### Q183. What is frame differencing?

**Answer:** Frame differencing calculates the absolute difference between two frames.

\[
D_t=|I_t-I_{t-1}|
\]

Pixels showing sufficiently large changes are classified as motion candidates.

OpenCV:

```python
difference = cv2.absdiff(
    previous_frame,
    current_frame
)
```

##### Q184. Write a Python program to detect motion between two frames.

**Answer:**

```python
import cv2
import numpy as np

previous = np.zeros(
    (60, 80),
    dtype=np.uint8
)

current = previous.copy()

current[10:30, 20:50] = 180

difference = cv2.absdiff(
    previous,
    current
)

_, mask = cv2.threshold(
    difference,
    25,
    255,
    cv2.THRESH_BINARY
)

changed = cv2.countNonZero(mask)

print("Changed pixels:", changed)

if changed > 100:
    print("Motion detected")
```

**Output:**

```text
Changed pixels: 600
Motion detected
```

Calculation:

\[
Height=30-10=20
\]

\[
Width=50-20=30
\]

\[
Changed\ pixels=20\times30=\boxed{600}
\]

##### Q185. What is background subtraction?

**Answer:** Background subtraction separates moving foreground objects from an estimated background.

OpenCV provides methods such as:

```python
subtractor = cv2.createBackgroundSubtractorMOG2()

mask = subtractor.apply(frame)
```

MOG2 maintains a statistical background model and identifies pixels that differ from expected background behavior.

**Applications:**

- Traffic monitoring.
- Motion detection.
- Surveillance.
- Moving-object counting.

**Limitations:**

- Camera movement.
- Shadows.
- Sudden lighting changes.
- Rain and moving trees.
- Stationary objects becoming part of the background model.

##### Q186. What is the difference between motion detection and person detection?

**Answer:**

Motion detection identifies changing pixels.

Person detection identifies objects belonging to the person category.

For example, a moving curtain may trigger motion detection. A suitable person detector can help distinguish that movement from a human presence.

---

### 23. Matrix Comsec-Specific Computer Vision Applications

##### Q187. Why is Computer Vision particularly important for Matrix Comsec?

**Answer:** Matrix Comsec develops video surveillance and biometric access-control products where computer vision can support automation and security monitoring.

Its product materials describe SATATYA surveillance systems, SAMAS video management, intrusion detection, tripwire, vehicle detection and number plate recognition. COSEC ARGO FACE product specifications also describe deep learning-based face recognition and fake-face detection.[10]

The following implementation scenarios explain relevant engineering approaches. They do not claim knowledge of Matrix's proprietary internal algorithms.

##### Q188. What are the important Matrix product domains to understand?

| Product or domain | Main purpose | Relevant AI/ML concepts |
|---|---|---|
| SATATYA IP cameras | Network video acquisition and surveillance | Image processing, detection, edge inference |
| Network Video Recorder | Manage and record camera streams | Video processing, analytics, storage |
| SAMAS | Video management and monitoring | Video analytics and event management |
| COSEC | Access control and attendance | Biometric recognition and verification |
| Intelligent Video Analytics | Automated event detection | Detection, tracking and rule-based interpretation |
| ANPR | Number plate recognition | Detection, image enhancement and OCR |

##### Q189. What is an IP camera?

**Answer:** An IP camera is a digital camera that captures and transmits video over a network.

A typical IP camera contains:

- Image sensor.
- Image signal processor.
- Video encoder.
- Network interface.
- Firmware.
- Optional AI processing hardware.

It can transmit compressed video to an NVR or video management server.

##### Q190. What is an NVR?

**Answer:** NVR stands for Network Video Recorder.

An NVR receives network video streams from IP cameras and provides functions such as:

- Video recording.
- Live monitoring.
- Playback.
- Storage management.
- Camera management.
- Event handling.
- Video analytics on supported systems.

##### Q191. What is the difference between DVR and NVR?

| DVR | NVR |
|---|---|
| Digital Video Recorder | Network Video Recorder |
| Traditionally used with analog cameras | Used with IP cameras |
| Typically receives video over coaxial connections | Receives video through networks |
| Recorder often performs video digitization and encoding | Cameras commonly encode streams before transmission |

##### Q192. What is a Video Management System?

**Answer:** A Video Management System, or VMS, is software used to centrally manage video surveillance infrastructure.

Typical functions include:

- Camera registration.
- Live monitoring.
- Recording management.
- Playback.
- User permissions.
- Event notifications.
- Analytics integration.
- Search and reporting.

Matrix describes SATATYA SAMAS as a video surveillance management solution with integrated analytics capabilities.[10]

##### Q193. What is Intelligent Video Analytics?

**Answer:** Intelligent Video Analytics automatically analyzes video streams to identify meaningful objects, activities or events.

Examples:

- Person detection.
- Vehicle detection.
- Intrusion detection.
- Tripwire crossing.
- Loitering detection.
- Camera tampering.
- Object counting.
- Number plate recognition.

##### Q194. How would you design a complete AI-based CCTV surveillance pipeline?

**Answer:**

```mermaid
flowchart TD
    A["IP camera"] --> B["Video decoding"]
    B --> C["Frame preprocessing"]
    C --> D["Person or vehicle detector"]
    D --> E["Object tracking"]
    E --> F["Region and event rules"]
    F --> G{"Relevant event?"}
    G -->|Yes| H["Generate alert"]
    H --> I["Store event metadata"]
    G -->|No| J["Continue monitoring"]
    I --> J
```

Important components:

- Camera stream acquisition.
- Efficient decoding.
- Object detector.
- Multi-object tracker.
- Configurable event rules.
- Alert management.
- Event storage.
- Monitoring dashboard.

---

### 24. Intrusion, Tripwire and Loitering Detection

##### Q195. What is intrusion detection in video surveillance?

**Answer:** Intrusion detection identifies when a relevant object enters or occupies a configured restricted region.

Example:

A person enters a restricted warehouse zone outside permitted hours.

Implementation:

1. Define a restricted polygon.
2. Detect people or vehicles.
3. Track detected objects.
4. Check whether the object's representative point lies inside the polygon.
5. Apply time and persistence rules.
6. Generate an event.

OpenCV provides:

```python
cv2.pointPolygonTest(
    polygon,
    point,
    False
)
```

Return values:

- Positive → Inside.
- Zero → On boundary.
- Negative → Outside.

##### Q196. Why might we use the bottom-center point of a person's bounding box?

**Answer:** For a standing person observed by a fixed camera, the bottom-center point often approximates where the person's feet contact the ground.

\[
Point=\left(x+\frac{w}{2},y+h\right)
\]

This can provide a more meaningful location for floor-based restricted zones than the center of the person's upper body.

##### Q197. What is tripwire detection?

**Answer:** Tripwire detection generates an event when a tracked object crosses a predefined virtual line.

Applications include:

- Entry and exit monitoring.
- Restricted-area crossing.
- Vehicle counting.
- Direction-based alerts.

##### Q198. How can we mathematically determine whether a tracked object crossed a line?

**Answer:** Consider a line between:

\[
A(x_1,y_1),\quad B(x_2,y_2)
\]

For a point \(P(x,y)\), calculate:

\[
D=(x_2-x_1)(y-y_1)-(y_2-y_1)(x-x_1)
\]

- Positive and negative signs represent opposite sides of the line.
- A sign change indicates crossing of the infinite line.

A complete tripwire implementation also checks whether the movement intersects the configured line segment.

##### Q199. Solve a tripwire crossing example.

Virtual horizontal line:

\[
A=(0,5),\quad B=(10,5)
\]

Previous position:

\[
P_1=(4,2)
\]

Current position:

\[
P_2=(4,8)
\]

**Answer:**

Previous side:

\[
D_1=(10-0)(2-5)-(5-5)(4-0)
\]

\[
=10(-3)=-30
\]

Current side:

\[
D_2=10(8-5)=30
\]

Since:

\[
D_1D_2=-900<0
\]

The object moved from one side to the other, and the movement crosses the configured segment.

\[
\boxed{Tripwire\ crossing\ detected}
\]

##### Q200. What is loitering detection?

**Answer:** Loitering detection identifies when a person remains within a monitored region for longer than a configured duration.

Example:

- Entry time = 10:00:00.
- Current time = 10:03:30.
- Threshold = 180 seconds.

Duration:

\[
3\times60+30=210\ seconds
\]

Since:

\[
210>180
\]

A loitering event is generated.

##### Q201. How would you implement loitering detection?

**Answer:**

1. Define the monitored region.
2. Detect and track people.
3. Record entry time for each tracking ID.
4. Calculate elapsed time while the track remains inside.
5. Handle short temporary detection gaps.
6. Generate an alert when duration exceeds the threshold.
7. Reset the state after a confirmed exit.

##### Q202. Compare motion detection, intrusion detection, tripwire and loitering.

| Analytics type | Event condition |
|---|---|
| Motion detection | Significant visual change |
| Intrusion detection | Relevant object enters a restricted region |
| Tripwire | Tracked object crosses a virtual line |
| Loitering | Object remains in a region beyond a specified duration |
| People counting | Valid tracked entry or exit is recorded |

##### Q203. How can repeated alerts for the same person be avoided?

**Answer:**

- Maintain a tracking ID.
- Record the state of the object.
- Generate an alert only when a relevant state transition occurs.
- Use a configurable cooldown.
- Require a confirmed exit before generating a new entry event.
- Handle brief tracking interruptions.

Example:

A person remains inside a restricted zone for 100 frames. An entry alert should generally be generated once for that entry event.

---

### 25. Automatic Number Plate Recognition

##### Q204. What is ANPR?

**Answer:** ANPR stands for Automatic Number Plate Recognition.

It detects vehicle number plates and converts their visual characters into machine-readable text.

Applications include:

- Parking management.
- Vehicle entry and exit.
- Toll management.
- Authorized vehicle access.
- Weighbridge automation.

##### Q205. Explain the complete working of ANPR.

**Answer:**

```mermaid
flowchart TD
    A["Vehicle image"] --> B["Vehicle detection"]
    B --> C["Number plate detection"]
    C --> D["Plate cropping"]
    D --> E["Perspective correction"]
    E --> F["Image enhancement"]
    F --> G["OCR"]
    G --> H["Format validation"]
    H --> I["Recognized plate text"]
```

Example output:

```text
GJ06AB1234
```

##### Q206. What is OCR?

**Answer:** OCR stands for Optical Character Recognition.

It converts text contained in an image into editable, searchable or machine-readable characters.

Possible OCR approaches include:

- Traditional character segmentation and classification.
- Tesseract OCR.
- CNN-based character recognition.
- Sequence-based text recognition models.

##### Q207. What is the difference between plate detection and plate recognition?

| Plate Detection | Plate Recognition |
|---|---|
| Locates the number plate | Reads the number plate |
| Produces bounding coordinates | Produces characters |
| Uses localization algorithms | Uses OCR algorithms |

##### Q208. How would you improve ANPR accuracy at night?

**Answer:**

- Improve camera exposure settings.
- Use suitable illumination.
- Reduce motion blur.
- Use a shutter speed appropriate for vehicle movement.
- Improve plate resolution.
- Apply perspective correction.
- Evaluate local contrast enhancement.
- Combine evidence from multiple suitable frames.
- Validate recognized text against expected formats.

##### Q209. How would you evaluate an ANPR system?

**Answer:**

| Metric | Measures |
|---|---|
| Plate detection recall | Proportion of actual plates detected |
| Detection precision | Correctness of plate detections |
| IoU | Plate localization accuracy |
| Character accuracy | Correctly recognized characters |
| Exact plate accuracy | Completely correct registration strings |
| Latency | Processing time |
| Throughput | Frames or vehicles processed per second |

Example:

Out of 100 vehicles, 90 plates are detected and 81 plates are read completely correctly.

Detection recall:

\[
90/100=90\%
\]

Recognition accuracy among detected plates:

\[
81/90=90\%
\]

End-to-end exact plate accuracy:

\[
81/100=\boxed{81\%}
\]

---

### 26. Real-Time Computer Vision and Edge AI

##### Q210. What is real-time inference?

**Answer:** Real-time inference means processing incoming data and producing predictions within the time required by the application.

Examples:

- Face verification before opening an access-controlled door.
- Detecting a person crossing a restricted boundary.
- Recognizing a moving vehicle's plate.

##### Q211. What is FPS?

**Answer:** FPS stands for Frames Per Second.

\[
FPS=\frac{Processed\ Frames}{Time\ in\ Seconds}
\]

For sequential frame processing:

\[
\boxed{FPS=\frac{1000}{Time\ per\ frame\ in\ ms}}
\]

##### Q212. What are the important FPS conversions?

| Processing time per frame | Approximate sequential FPS |
|---:|---:|
| 10 ms | 100 |
| 20 ms | 50 |
| 25 ms | 40 |
| 33.33 ms | 30 |
| 40 ms | 25 |
| 50 ms | 20 |
| 100 ms | 10 |
| 200 ms | 5 |

##### Q213. A surveillance pipeline requires 5 ms for preprocessing, 25 ms for inference and 10 ms for postprocessing. Calculate its FPS.

**Answer:**

Total sequential processing time:

\[
5+25+10=40\ ms
\]

\[
FPS=\frac{1000}{40}
\]

\[
\boxed{25\ FPS}
\]

##### Q214. What is the difference between latency and throughput?

| Latency | Throughput |
|---|---|
| Time required for an individual result | Number of results processed per unit time |
| Measured in milliseconds | Measured in FPS or requests per second |
| Lower is generally better | Higher is generally better |

Example:

A system processes ten images together in 100 milliseconds.

Throughput:

\[
10/0.1=100\ images/second
\]

Individual batch completion latency is approximately 100 milliseconds, excluding queue waiting.

##### Q215. A camera generates 30 FPS, but the model processes only 15 FPS. What happens?

**Answer:**

Incoming frames per second = 30.

Processed frames per second = 15.

Unprocessed frames per second:

\[
30-15=15
\]

If every frame is queued indefinitely, the backlog grows and predictions become increasingly delayed.

Possible solutions:

- Process selected frames.
- Use a bounded queue.
- Process the latest available frame.
- Reduce input resolution.
- Use a lighter model.
- Introduce hardware acceleration.
- Combine periodic detection with tracking.

##### Q216. What is Edge AI?

**Answer:** Edge AI executes artificial intelligence models close to the source of data.

Examples:

- Camera-based person detection.
- Local biometric recognition terminals.
- Embedded vehicle detection.
- NVR-based video analytics.

##### Q217. Compare Edge AI and Cloud AI.

| Edge AI | Cloud AI |
|---|---|
| Processing near the camera or device | Processing on remote servers |
| Lower network dependency | Greater network dependency |
| Potentially lower latency | Network delay may increase latency |
| Limited local hardware | Larger compute resources available |
| Can reduce raw video transmission | Can centralize processing |
| Distributed deployment management | Centralized model management |

##### Q218. Should AI inference be performed on the camera, NVR or cloud?

**Answer:**

| Location | Suitable applications |
|---|---|
| Camera | Immediate local detections and simple event generation |
| NVR | Multi-camera analytics and centralized local processing |
| Cloud | Computationally intensive analysis, aggregated reporting and model management |

A hybrid architecture can distribute responsibilities according to latency, bandwidth, privacy and resource requirements.

##### Q219. What is model quantization?

**Answer:** Quantization represents model weights or activations using lower-precision numerical formats.

Example:

\[
FP32\rightarrow INT8
\]

| FP32 | INT8 |
|---|---|
| 32 bits per value | 8 bits per value |
| 4 bytes | 1 byte |
| Higher storage requirement | Lower storage requirement |

Potential advantages:

- Smaller model storage.
- Reduced memory bandwidth.
- Faster inference on compatible hardware.
- Lower power consumption.

Possible disadvantage:

- Some accuracy loss due to reduced precision.

##### Q220. A model has 10 million FP32 parameters. Calculate its approximate storage after INT8 quantization.

**Answer:**

FP32 storage:

\[
10,000,000\times4=40,000,000\ bytes
\]

\[
=40\ MB
\]

INT8 storage:

\[
10,000,000\times1=10,000,000\ bytes
\]

\[
=10\ MB
\]

Reduction:

\[
\frac{40-10}{40}\times100
\]

\[
\boxed{75\%\ reduction}
\]

This calculation considers parameter storage alone and excludes additional metadata.

##### Q221. What is pruning?

**Answer:** Pruning removes model components that contribute relatively little to performance.

Types:

- **Unstructured pruning:** Removes individual weights.
- **Structured pruning:** Removes complete channels, filters or other structures.

Advantages:

- Potentially smaller models.
- Potentially reduced computation.
- Improved suitability for embedded deployment.

Actual speed improvements depend on hardware and inference-engine support.

##### Q222. What is knowledge distillation?

**Answer:** Knowledge distillation trains a smaller student model using information produced by a larger teacher model.

- Teacher model provides useful target distributions or representations.
- Student model learns to approximate the teacher.
- The smaller model can be deployed on resource-constrained hardware.

##### Q223. Compare quantization, pruning and knowledge distillation.

| Technique | Main idea |
|---|---|
| Quantization | Reduce numerical precision |
| Pruning | Remove less useful model components |
| Knowledge distillation | Transfer learned behavior to a smaller model |
| Lightweight architecture | Design the network to require fewer operations |

##### Q224. How would you optimize a CNN for a resource-constrained camera?

**Answer:**

“I would first measure the existing model's latency, memory usage and detection quality on the actual camera hardware. Then I would evaluate a lightweight model such as MobileNet or a compact object detector. I would consider reducing input resolution, applying INT8 quantization and using available hardware acceleration. Finally, I would compare accuracy, missed detections, FPS, memory usage and power consumption before selecting the deployment configuration.”

---

### 27. Liveness Detection and Biometric Reliability

##### Q225. What is face spoofing?

**Answer:** Face spoofing is an attempt to present an artificial or reproduced facial representation to a biometric recognition system.

Examples include:

- Printed photographs.
- Replayed facial videos.
- Artificial facial masks.
- Digitally generated facial representations.

##### Q226. What is liveness detection?

**Answer:** Liveness detection attempts to determine whether a biometric sample originates from a physically present, live person.

It is commonly discussed as part of Presentation Attack Detection (PAD).

Face recognition and liveness detection answer different questions.

| Face Recognition | Liveness Detection |
|---|---|
| Whose face is presented? | Is the presented sample consistent with a live person? |
| Identity matching | Presentation authenticity |
| Uses identity features | Uses appearance, motion, depth or sensor evidence |

##### Q227. What are the common methods of liveness detection?

| Method | Working |
|---|---|
| Active challenge-response | Requests a particular user action |
| Passive liveness | Analyzes visual characteristics without explicit interaction |
| Depth sensing | Examines three-dimensional facial structure |
| Infrared sensing | Uses additional sensor information |
| Temporal analysis | Examines patterns across video frames |
| Texture analysis | Examines presentation-related visual characteristics |

No individual technique guarantees complete spoof resistance.

##### Q228. What is the difference between active and passive liveness detection?

| Active liveness | Passive liveness |
|---|---|
| Requires user interaction | Usually operates automatically |
| Uses prompted actions | Uses captured sensor evidence |
| Can increase interaction time | Can provide a smoother experience |
| Requires challenge validation | Requires reliable presentation classification |

##### Q229. Does your existing Haar Cascade and LBPH implementation provide liveness detection?

**Answer:**

“The implemented recognition pipeline detects facial regions using Haar Cascade and performs identity matching using LBPH. These operations alone do not establish liveness. The supplied recognition path does not demonstrate a dedicated presentation-attack detection stage. I would treat a separately evaluated liveness component as an improvement for real-world biometric deployment.”

##### Q230. How should biometric information be protected?

**Answer:**

- Provide clear notice about biometric collection and its purpose.
- Obtain appropriate authorization and consent where applicable.
- Collect only necessary information.
- Protect data during transmission and storage.
- Restrict access to biometric records.
- Define retention and deletion procedures.
- Maintain appropriate audit records.
- Evaluate presentation-attack resistance.
- Provide suitable alternatives and recovery procedures.
- Evaluate performance across representative user groups and environments.

Biometric characteristics require special care because they can be observed or collected without the individual's knowledge and are difficult to replace after exposure. NIST's digital identity guidance discusses these risks, presentation-attack detection and privacy safeguards.[11]

##### Q231. Is storing face embeddings completely safe compared with storing images?

**Answer:** No.

Face embeddings are sensitive biometric representations.

Although an embedding is a numerical representation, it can still support identity matching, linking and potentially other privacy-invasive analysis.

Embeddings require appropriate encryption, authorization, retention controls and secure deletion.

---

### 28. OpenCV Debugging and Output-Prediction Questions

##### Q232. Why does OpenCV produce an `!_src.empty()` error?

**Incorrect code:**

```python
import cv2

image = cv2.imread("missing.jpg")

gray = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2GRAY
)
```

**Cause:** The image failed to load, so `image` is `None`.

**Correct code:**

```python
import cv2

image = cv2.imread("image.jpg")

if image is None:
    raise FileNotFoundError("Cannot load image")

gray = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2GRAY
)
```

##### Q233. Why does `cv2.face.LBPHFaceRecognizer_create()` produce an AttributeError?

**Error:**

```text
AttributeError: module 'cv2' has no attribute 'face'
```

**Possible cause:** The installed OpenCV package does not contain the additional face module.

Use a clean Python environment with:

```bash
python -m pip install opencv-contrib-python
```

Verify:

```python
import cv2

print(hasattr(cv2, "face"))
```

Expected output:

```text
True
```

##### Q234. Why does Haar Cascade produce an `!empty()` assertion error?

**Cause:** The classifier XML file was not loaded successfully.

**Correct code:**

```python
import cv2

path = (
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

cascade = cv2.CascadeClassifier(path)

if cascade.empty():
    raise RuntimeError("Invalid cascade path")

print("Classifier loaded")
```

##### Q235. Why does an image display incorrect colors in Matplotlib?

**Cause:** OpenCV normally stores images in BGR order, while Matplotlib expects RGB for standard color images.

**Correct code:**

```python
import cv2
import matplotlib.pyplot as plt
import numpy as np

image = np.zeros(
    (100, 100, 3),
    dtype=np.uint8
)

image[:] = [0, 0, 255]

rgb = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2RGB
)

plt.imshow(rgb)
plt.axis("off")
plt.show()
```

Expected result: A red image.

##### Q236. Predict the output.

```python
import numpy as np

image = np.zeros(
    (480, 640, 3),
    dtype=np.uint8
)

crop = image[100:300, 50:250]

print(crop.shape)
```

**Answer:**

```text
(200, 200, 3)
```

\[
Height=300-100=200
\]

\[
Width=250-50=200
\]

##### Q237. Predict the output.

```python
import cv2
import numpy as np

image = np.zeros(
    (100, 200, 3),
    dtype=np.uint8
)

gray = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2GRAY
)

print(gray.shape)
print(gray.ndim)
```

**Answer:**

```text
(100, 200)
2
```

Grayscale conversion removes the separate color-channel dimension.

##### Q238. Predict the output.

```python
import cv2
import numpy as np

image = np.zeros(
    (400, 600, 3),
    dtype=np.uint8
)

result = cv2.resize(
    image,
    (100, 50)
)

print(result.shape)
```

**Answer:**

```text
(50, 100, 3)
```

`resize()` accepts width followed by height.

##### Q239. Predict the output.

```python
import numpy as np

image = np.array([
    [10, 20],
    [30, 40]
])

print(image.mean())
print(image.max())
print(image.min())
```

**Answer:**

```text
25.0
40
10
```

##### Q240. Predict the output.

```python
distance = 90

confidence = max(
    0,
    int(100 * (1 - distance / 300))
)

if confidence > 77:
    print("Recognized")
else:
    print("Unknown")
```

**Answer:**

```text
Unknown
```

\[
100(1-90/300)=70
\]

Since 70 is below the configured acceptance threshold, the identity is rejected.

---

### 29. Important Computer Vision MCQs

##### Q241. Which color format does OpenCV normally use when reading a color image?

A. RGB 
B. BGR 
C. HSV 
D. CMYK

**Correct answer: B. BGR**

OpenCV normally uses Blue, Green and Red channel order.

##### Q242. Which filter is particularly effective against salt-and-pepper noise?

A. Gaussian filter 
B. Averaging filter 
C. Median filter 
D. Sobel filter

**Correct answer: C. Median filter**

The median reduces the influence of isolated extreme pixel values.

##### Q243. Which operation shrinks white foreground regions?

A. Dilation 
B. Erosion 
C. Normalization 
D. Histogram equalization

**Correct answer: B. Erosion**

Erosion removes foreground boundary pixels according to the structuring element.

##### Q244. Which operation performs erosion followed by dilation?

A. Opening 
B. Closing 
C. Thresholding 
D. Convolution

**Correct answer: A. Opening**

Opening is commonly used to remove small white foreground disturbances.

##### Q245. Which algorithm automatically determines a global image threshold from intensity distributions?

A. Canny 
B. Sobel 
C. Otsu 
D. LBPH

**Correct answer: C. Otsu**

Otsu selects a threshold using class separation in the histogram.

##### Q246. Which technique allows constant-time rectangular intensity sums after preprocessing?

A. Gaussian Blur 
B. Integral Image 
C. Histogram Equalization 
D. Max Pooling

**Correct answer: B. Integral Image**

A rectangle sum requires four cumulative values.

##### Q247. Which learning technique is associated with selecting useful Haar features in Viola-Jones?

A. K-Means 
B. PCA 
C. AdaBoost 
D. Linear Regression

**Correct answer: C. AdaBoost**

It selects informative features and combines weak classifiers.

##### Q248. Which function detects faces using a loaded OpenCV cascade?

A. `predict()` 
B. `detectMultiScale()` 
C. `findContours()` 
D. `imdecode()`

**Correct answer: B. `detectMultiScale()`**

It searches for objects across multiple scales.

##### Q249. How many possible binary patterns exist for eight LBP neighbors?

A. 8 
B. 64 
C. 128 
D. 256

**Correct answer: D. 256**

\[
2^8=256
\]

##### Q250. Which algorithm is primarily used for classical face recognition through local texture histograms?

A. Haar Cascade 
B. Canny 
C. LBPH 
D. Sobel

**Correct answer: C. LBPH**

LBPH compares local binary pattern histograms.

##### Q251. What does a lower LBPH prediction distance generally represent?

A. Weaker match 
B. Closer match 
C. Higher image resolution 
D. More faces detected

**Correct answer: B. Closer match**

A smaller distance indicates greater similarity between the compared representations.

##### Q252. Which metric evaluates bounding-box overlap?

A. MAE 
B. RMSE 
C. IoU 
D. R²

**Correct answer: C. IoU**

\[
IoU=\frac{Intersection}{Union}
\]

##### Q253. Which technique removes redundant overlapping detections?

A. PCA 
B. NMS 
C. Dropout 
D. Histogram equalization

**Correct answer: B. NMS**

Non-Maximum Suppression retains stronger detections and suppresses overlapping duplicates.

##### Q254. Which metric represents unauthorized users incorrectly accepted by a biometric verification system?

A. FRR 
B. FAR 
C. EER 
D. FPS

**Correct answer: B. FAR**

False Acceptance Rate measures incorrect acceptance of impostor attempts.

##### Q255. A vision model processes one frame in 25 milliseconds. What is its approximate sequential FPS?

A. 20 
B. 25 
C. 40 
D. 50

**Correct answer: C. 40**

\[
FPS=\frac{1000}{25}=40
\]

##### Q256. Which face recognition approach uses triplet loss in its original formulation?

A. Haar Cascade 
B. FaceNet 
C. LBPH 
D. Canny

**Correct answer: B. FaceNet**

Triplet loss learns relationships between anchor, positive and negative examples.

##### Q257. Which technique reduces model weight representation from FP32 to INT8?

A. Pruning 
B. Data augmentation 
C. Quantization 
D. Segmentation

**Correct answer: C. Quantization**

Quantization uses lower-precision numerical representations.

##### Q258. Which operation is commonly used to decode uploaded image bytes into an OpenCV image?

A. `cv2.imread()` 
B. `cv2.imdecode()` 
C. `cv2.imwrite()` 
D. `cv2.imshow()`

**Correct answer: B. `cv2.imdecode()`**

It converts an encoded memory buffer into a decoded pixel array.

---

### 30. Historical Matrix Comsec Interview Questions

The following six questions are the historical interview questions listed in your master preparation material. The original interview pages could not be independently verified, so these are treated as reported interview topics rather than guaranteed questions.

##### Q259. What is CNN and how does it work?

**Answer:**

“CNN stands for Convolutional Neural Network. It is a deep learning architecture mainly used for image processing and computer vision.

A CNN applies learnable filters across an image to extract features. Initial layers generally learn edges and textures, while deeper layers learn more complex visual representations.

ReLU introduces nonlinearity, pooling reduces spatial dimensions, and the final prediction layers generate class scores or other required outputs.

During training, backpropagation calculates gradients and an optimizer updates the filter weights to reduce prediction loss.”

##### Q260. What is convolution in CNN?

**Answer:**

“Convolution is an operation where a small matrix called a filter moves across an image. At each position, the filter weights are multiplied with corresponding pixel values, and the results are added to produce a feature-map value.

Different filters can learn different visual patterns, such as edges, corners and textures. The same filter is used across different image positions, which reduces the number of trainable parameters.”

**Numerical follow-up:**

For a grayscale input region:

\[
X=
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
\]

Kernel:

\[
K=
\begin{bmatrix}
1&0\\
0&-1
\end{bmatrix}
\]

Using the common CNN convention:

\[
1(1)+2(0)+3(0)+4(-1)
\]

\[
\boxed{-3}
\]

##### Q261. What is the difference between OpenCV, Haar Cascade and Deep Learning?

**Answer:**

“OpenCV is a computer vision library that provides functions for image processing, camera handling, object detection and other visual operations.

Haar Cascade is a classical machine learning-based object detection algorithm available through OpenCV. It uses Haar-like features, integral images, AdaBoost and cascaded classifiers.

Deep learning is a broader machine learning approach that uses neural networks to learn complex features automatically. CNNs are commonly used for image-related deep learning tasks.

OpenCV can be used to implement classical techniques and to perform inference with trained deep learning models.”

##### Q262. Which face detection approach is better and why?

**Answer:**

“For complex real-world applications, I would generally prefer a suitably trained deep learning-based face detector because it can achieve better robustness across different lighting conditions, face orientations, backgrounds and partial occlusions.

However, Haar Cascade can still be suitable for controlled environments and lightweight CPU-based applications.

I would select the approach by comparing detection precision, recall, missed faces, processing latency and memory usage on the actual target hardware.”

##### Q263. If deep learning approaches are more accurate, why is Haar Cascade still used?

**Answer:**

“Haar Cascade remains useful because it is relatively lightweight, easy to implement and can operate on ordinary CPUs. Pretrained cascade files are available through OpenCV, so developers can quickly implement basic face detection without training a new neural network.

For applications involving frontal faces, controlled lighting and limited computational resources, Haar Cascade may provide sufficient performance. The engineering decision depends on the required accuracy, speed and hardware cost.”

##### Q264. What can be done using Haar Cascade?

**Answer:**

“Haar Cascade can be used for object detection when a suitable classifier has been trained for the target object.

It can detect frontal faces, profile faces, eyes, smiles, upper bodies, full bodies and other trained object categories.

In our Advanced Face Recognition System, Haar Cascade is used to locate facial regions. The detected regions are then processed separately using LBPH for identity recognition.”

---

### 31. Likely Matrix Technical Follow-Up Questions

##### Q265. Why did your project use Haar Cascade and LBPH instead of CNN?

**Answer:**

“Our academic project uses a classical OpenCV pipeline consisting of Haar Cascade for facial detection and LBPH for recognition.

This combination provides a comparatively simple CPU-based implementation, supports local training with a limited collection of face samples and allows incremental model updates.

Its limitations include sensitivity to lighting, face orientation and image quality. For a more robust deployment, I would evaluate deep learning-based detection and embedding-based face recognition against the existing implementation.”

##### Q266. Is Haar Cascade a Machine Learning or Deep Learning algorithm?

**Answer:**

“Haar Cascade is a classical machine learning-based detection technique. It learns a combination of classifiers using predefined Haar-like feature types and boosting techniques. It does not use a multilayer neural network.”

##### Q267. Is LBPH supervised or unsupervised?

**Answer:**

“The LBP feature extraction operation itself uses predefined local intensity comparisons. In our recognition pipeline, LBPH receives training images with known identity labels and uses them to classify new facial observations. Therefore, the overall identity recognition task is supervised.”

##### Q268. Does LBPH learn weights like a neural network?

**Answer:**

“LBPH calculates predefined texture descriptors and stores regional histogram representations associated with identity labels. During prediction, it compares a new representation against stored training samples. A neural network learns its internal weights and feature representations through optimization and backpropagation.”

##### Q269. Why is the face image resized before LBPH recognition?

**Answer:**

“Resizing ensures that detected facial regions have consistent dimensions. Since LBPH divides images into spatial grid regions, standardizing the image size helps maintain comparable texture representations. Consistent face alignment and cropping are also important because resizing alone cannot correct every variation.”

##### Q270. What actual Haar Cascade parameters are used in your project?

**Answer:** Your source code uses the following settings in the enrollment-related detection paths:

```python
boxes = FACE_CASCADE.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=8,
    minSize=(100, 100)
)
```

The recognition endpoint uses:

```python
boxes = FACE_CASCADE.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=6,
    minSize=(80, 80)
)
```

| Parameter | Enrollment | Recognition |
|---|---:|---:|
| `scaleFactor` | 1.1 | 1.1 |
| `minNeighbors` | 8 | 6 |
| `minSize` | 100 × 100 | 80 × 80 |

Enrollment uses stricter candidate support and a larger minimum face size.

Recognition allows somewhat smaller faces and requires less neighboring detection support.

A reasonable engineering explanation is that enrollment benefits from higher-quality reference samples, while recognition may need to accommodate more variation. The code establishes the parameter differences, but it does not establish that these values were experimentally optimal.

##### Q271. What happens if your recognition system incorrectly identifies an unknown person as a registered employee?

**Answer:**

“I would investigate the false match by examining the predicted identity, LBPH distance, converted confidence score and input image quality.

I would collect independent genuine and impostor attempts, evaluate several acceptance thresholds and measure how each threshold affects false acceptance and false rejection rates.

I would also check whether enrollment samples are representative and whether training and recognition preprocessing are consistent.”

##### Q272. How would you improve recognition under different lighting conditions?

**Answer:**

“I would first improve image acquisition and camera placement. Next, I would evaluate consistent grayscale preprocessing, histogram equalization or CLAHE and collect enrollment samples under different realistic lighting conditions.

I would also evaluate face alignment and pretrained facial embeddings because lighting enhancement alone cannot solve every recognition problem.”

##### Q273. How would you detect multiple people entering a restricted area simultaneously?

**Answer:**

“I would use an object detector that returns multiple person bounding boxes and apply an appropriate multi-object tracker. Each tracked person would receive a temporary tracking ID.

For every track, I would check whether its representative point enters the restricted polygon. I would maintain independent event states for each track to generate alerts without repeatedly reporting the same entry.”

##### Q274. How would you reduce false intrusion alerts caused by trees, shadows and animals?

**Answer:**

“I would combine motion-based processing with a trained person or vehicle detector. I would restrict analytics to relevant regions, use appropriate detection thresholds and require consistent detection across multiple frames.

I would then examine real false-alert examples, evaluate the detector under different environmental conditions and measure precision and recall before deploying the changes.”

##### Q275. How would you process video streams from 16 cameras when each camera requires 10 FPS of analytics?

**Answer:**

Required total throughput:

\[
16\times10=\boxed{160\ FPS}
\]

If one inference worker processes 40 FPS:

\[
Workers=\frac{160}{40}=\boxed4
\]

Four such workers represent the theoretical minimum under ideal scaling.

For practical deployment, I would also account for decoding, preprocessing, network delays, workload variation and additional capacity for peak demand.

##### Q276. What would you do if the camera has limited processing power and no dedicated GPU?

**Answer:**

“I would benchmark lightweight CPU-compatible models, reduce input resolution where acceptable and evaluate quantized inference. I would consider running expensive detection periodically and using tracking between detections.

If local processing cannot satisfy the required detection quality and latency, I would evaluate moving part of the analytics to a local NVR or server.”

##### Q277. How would you convert your existing classical face recognition project into a modern deep learning-based solution?

**Answer:**

“I would preserve the existing registration and recognition workflow while replacing the computer vision components in controlled stages.

First, I would evaluate a modern face detector and facial landmark alignment. Next, I would use a pretrained embedding model to convert each aligned face into a numerical representation.

During enrollment, I would store appropriate reference embeddings. During recognition, I would compare the new embedding against registered references using cosine similarity or Euclidean distance.

I would select an acceptance threshold using validation data, introduce a dedicated liveness component and compare the new implementation against the existing Haar Cascade and LBPH pipeline using false acceptance rate, false rejection rate, identification performance, latency, memory consumption and representative real-world testing.”

**Sources:**

1. [OpenCV: Canny Edge Detection](https://docs.opencv.org/4.13.0/da/d22/tutorial_py_canny.html?utm_source=chatgpt.com) (docs.opencv.org)
2. [paper.dvi](https://www.cs.jhu.edu/~ayuille1/JHUcourses/VisionAsBayesianInference2020/19/ViolaJonesAdaBoost%202001.pdf?utm_source=chatgpt.com#page=1) (cs.jhu.edu)
3. [OpenCV: cv::CascadeClassifier Class Reference](https://docs.opencv.org/4.13.0/d1/de5/classcv_1_1CascadeClassifier.html?utm_source=chatgpt.com) (docs.opencv.org)
4. [OpenCV: cv::face::LBPHFaceRecognizer Class Reference](https://docs.opencv.org/4.13.0/df/d25/classcv_1_1face_1_1LBPHFaceRecognizer.html?utm_source=chatgpt.com) (docs.opencv.org)
5. [https://raw.githubusercontent.com/cocodataset/cocoapi/master/PythonAPI/pycocotools/cocoeval.py](https://raw.githubusercontent.com/cocodataset/cocoapi/master/PythonAPI/pycocotools/cocoeval.py?utm_source=chatgpt.com) (raw.githubusercontent.com)
6. [[1506.02640] You Only Look Once: Unified, Real-Time Object Detection](https://arxiv.org/abs/1506.02640?utm_source=chatgpt.com) (arxiv.org)
7. [[1512.02325] SSD: Single Shot MultiBox Detector](https://arxiv.org/abs/1512.02325?utm_source=chatgpt.com) (arxiv.org)
8. [[1503.03832] FaceNet: A Unified Embedding for Face Recognition and Clustering](https://arxiv.org/abs/1503.03832?utm_source=chatgpt.com) (arxiv.org)
9. [[1801.07698] ArcFace: Additive Angular Margin Loss for Deep Face Recognition](https://arxiv.org/abs/1801.07698?utm_source=chatgpt.com) (arxiv.org)
10. [MATRIX SATATYA: THREE DIMENSIONAL SECURITY](https://www.matrixcomsec.com/wp-content/uploads/2024/03/Matrix-IPVS-Product-Catalog.pdf?utm_source=chatgpt.com#page=12) (www.matrixcomsec.com)
11. [NIST Special Publication 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html?utm_source=chatgpt.com) (pages.nist.gov)
12. [COSEC ARGO FACEE](https://www.marketing.matrixcomsec.com/wp-content/uploads/2023/07/Matrix-COSEC-ARGO-FACEE-Technical-Specifications.pdf?utm_source=chatgpt.com#page=1) (marketing.matrixcomsec.com)

---

## #17 · User · 12/21/2026, 6:48:30 PM

Start Next Phase

---
