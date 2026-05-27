# Activity 1: Idiomatic Code Transformation (Python)

## Original Code

```python
def get_even_numbers(numbers):
    result = []

    for i in range(len(numbers)):
        if numbers[i] % 2 == 0:
            result.append(numbers[i])

    return result
```

## AI Prompt Used

```text
I'm learning to write more idiomatic Python. Here's my current code:

def get_even_numbers(numbers):
    result = []

    for i in range(len(numbers)):
        if numbers[i] % 2 == 0:
            result.append(numbers[i])

    return result

Could you:
1. Suggest ways to make this more idiomatic
2. Explain why these changes follow language best practices
3. Point out any language features I'm not taking advantage of
4. Show me both my version and an improved version side by side
```

## Side-by-Side Comparison

| Original Version               | Improved Version                                |
| ------------------------------ | ----------------------------------------------- |
| ```python                      | ```python                                       |
| def get_even_numbers(numbers): | def get_even_numbers(numbers):                  |
| result = []                    | return [num for num in numbers if num % 2 == 0] |
|                                |                                                 |
| for i in range(len(numbers)):  |                                                 |
| if numbers[i] % 2 == 0:        |                                                 |
| result.append(numbers[i])      |                                                 |
|                                |                                                 |
| return result                  |                                                 |
| ```                            | ```                                             |

## Why the Improved Version is More Idiomatic

* Uses a **list comprehension**, which is a common Python pattern.
* Avoids unnecessary indexing with `range(len(...))`.
* Makes the code shorter and easier to read.
* Reduces boilerplate code.

## Language Features Used

* List comprehensions
* Direct iteration over collections
* Expression-based returns

## 3 Key Learnings

1. Python favors readability and concise syntax.
2. List comprehensions are often cleaner than manual loops.
3. Iterating directly over items is preferred over index-based iteration when indexes are unnecessary.

---

# Activity 2: Code Quality Detective (Python)

## Old Code Example

```python
def calculate_total(items):
    total = 0

    for i in range(len(items)):
        total = total + items[i]["price"]

    if total > 100:
        print("Large order")

    return total
```

## AI Review Findings

### Code Smells / Quality Issues

* Uses index-based iteration unnecessarily.
* Function mixes calculation logic with printing/output.
* No validation for missing `"price"` keys.
* Hardcoded value (`100`) reduces flexibility.

## Improved Version

```python
def calculate_total(items, large_order_threshold=100):
    total = sum(item.get("price", 0) for item in items)

    return {
        "total": total,
        "is_large_order": total > large_order_threshold
    }
```

## Why These Improvements Matter in Python

* `sum()` with generators is more Pythonic and efficient.
* Separating logic from output improves maintainability.
* Default values using `.get()` prevent runtime errors.
* Configurable thresholds improve reusability.

## Ratings

| Category        | Rating | Reason                                    |
| --------------- | ------ | ----------------------------------------- |
| Readability     | 6/10   | Understandable but verbose                |
| Performance     | 7/10   | Fine for small lists                      |
| Maintainability | 5/10   | Mixed responsibilities reduce flexibility |

## Code Review Checklist

* Avoid unnecessary index loops
* Separate business logic from UI/output
* Handle missing dictionary keys safely
* Replace magic numbers with parameters/constants
* Prefer built-in functions (`sum`, `any`, `all`)

## 3 Key Learnings

1. Small design choices affect maintainability significantly.
2. Python built-ins often replace manual looping logic.
3. Functions should focus on one responsibility.

---

# Activity 3: Understanding Language Feature — Python Decorators

## What are Decorators?

Decorators allow you to modify or extend function behavior without changing the original function.

## Simple Example

```python
def logger(func):
    def wrapper():
        print("Function started")
        func()
        print("Function ended")
    return wrapper


@logger
def greet():
    print("Hello")


greet()
```

## Output

```text
Function started
Hello
Function ended
```

---

## 3 Practical Use Cases

### 1. Logging

```python
@logger
def process_data():
    print("Processing...")
```

### 2. Authentication

```python
def require_admin(func):
    def wrapper(user):
        if user == "admin":
            return func(user)
        return "Access denied"
    return wrapper
```

### 3. Timing Functions

```python
import time

def timer(func):
    def wrapper():
        start = time.time()
        func()
        print(time.time() - start)
    return wrapper
```

---

## Small Practice Project Idea

Build a small task manager application where decorators:

* log task execution,
* measure execution time,
* restrict access to admin-only actions.

---

## Common Mistakes to Avoid

* Forgetting to return the wrapper function.
* Losing function metadata (can use `functools.wraps`).
* Overcomplicating decorators with too much logic.
* Forgetting to pass `*args` and `**kwargs`.

---

## Small Implementation Example

```python
from functools import wraps

def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Running {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


@logger
def add(a, b):
    return a + b


print(add(2, 3))
```

## AI Feedback on Implementation

* Correct use of `@wraps`.
* Flexible handling of arguments using `*args` and `**kwargs`.
* Clear separation of decorator logic and function logic.

## 3 Key Learnings

1. Decorators help reuse functionality cleanly across functions.
2. `functools.wraps` preserves metadata and is considered best practice.
3. Decorators are powerful but should remain focused and simple.
