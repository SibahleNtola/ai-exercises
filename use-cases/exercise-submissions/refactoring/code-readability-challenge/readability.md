# Code Readability Challenge – Exercise 1

## What the Original Function Does

The original function processes customer orders against available inventory.

It performs the following tasks:

- Checks whether each requested item exists in inventory
- Verifies that enough stock is available
- Updates inventory quantities after purchase
- Calculates the total purchase cost
- Returns successfully processed items and the final total cost

---

# Main Readability Improvements

## Variable Renaming

| Original Name | Improved Name |
|---|---|
| `p` | `process_inventory_order` |
| `i` | `requested_items` |
| `a` | `inventory` |
| `q` | `quantity_requested` |
| `r` | `successful_items` |
| `t` | `total_cost` |
| `c` | `requested_item` |
| `f` | `item_found` |

---

# Biggest Readability Improvements

## 1. Descriptive Variable Names

The original variable names were too short and unclear.  
Renaming variables made the business logic much easier to understand.

Example:

```python
t += c.p * q

## 2. Improved Formatting

The refactored version uses:

- Proper indentation
- Clear spacing
- Multi-line statements where needed
- Consistent structure

This makes nested logic easier to follow.

---

## 3. Explicit Business Terminology

Using names like:

- `inventory`
- `requested_items`
- `total_cost`

made the function’s purpose immediately clear without needing extra comments.

---

# Reflection

## How much easier is the code to understand now?

The refactored code is significantly easier to read because the variable names clearly describe their purpose.

---

## What readability issues did the AI catch?

- Poor variable naming
- Lack of descriptive function naming
- Hard-to-read condensed logic

---

## What improvements had the biggest impact?

The descriptive naming had the biggest impact because it clarified the business logic immediately.

---

## What readability patterns can be used in future projects?

- Use meaningful variable names
- Keep formatting consistent
- Use clear function names
- Avoid single-letter variables unless necessary
- Group related operations logically