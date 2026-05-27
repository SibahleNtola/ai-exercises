## Exercise 1: Code Readability Improvement (Java)

### Readability Issues Identified

#### 1. Code Readability Improvement (Java)

The code uses abbreviated class names, method names, and variables that make the code difficult to understand.

| Current Name | Suggested Name |
|---|---|
| `UserMgr` | `UserManager` |
| `U` | `User` |
| `a()` | `registerUser()` |
| `f()` | `findUserByUsername()` |
| `u_list` | `users` |
| `db` | `databaseConnection` |

---

#### 2. Validation Logic is Hard to Read

This validation logic is difficult to maintain:

```java
if (un.length() < 3 || pw.length() < 8 || !em.contains("@"))
```

It would be clearer if moved into a separate method.

Example:

```java
private boolean isValidUserData(String username, String password, String email)
```

---

#### 3. Multiple Responsibilities in One Method

The `a()` method currently:
- validates user input
- checks for duplicate users
- creates a user object
- updates memory storage
- writes to the database

This makes the method harder to test and maintain.

---

#### 4. Unsafe SQL Construction

This line is vulnerable to SQL injection:

```java
db.execute("INSERT INTO users VALUES ('" + un + "', '" + pw + "', '" + em + "')");
```

Prepared statements should be used instead.

---

## Refactored Java Example

```java
class UserManager {

    private List<User> users;
    private DatabaseConnection databaseConnection;

    public UserManager(DatabaseConnection databaseConnection) {
        this.databaseConnection = databaseConnection;
        this.users = new ArrayList<>();
    }

    public boolean registerUser(String username, String password, String email) {

        if (!isValidUserData(username, password, email)) {
            return false;
        }

        if (userExists(username)) {
            return false;
        }

        User newUser = new User(username, password, email);

        users.add(newUser);

        return saveUserToDatabase(newUser);
    }

    public User findUserByUsername(String username) {

        for (User user : users) {
            if (user.getUsername().equals(username)) {
                return user;
            }
        }

        return null;
    }

    private boolean isValidUserData(
            String username,
            String password,
            String email) {

        return username.length() >= 3
                && password.length() >= 8
                && email.contains("@");
    }

    private boolean userExists(String username) {

        for (User user : users) {
            if (user.getUsername().equals(username)) {
                return true;
            }
        }

        return false;
    }

    private boolean saveUserToDatabase(User user) {

        String query =
                "INSERT INTO users VALUES (?, ?, ?)";

        return databaseConnection.execute(
                query,
                user.getUsername(),
                user.getPassword(),
                user.getEmail()
        );
    }
}
```

---

## Additional Improvements Suggested by AI

The AI also identified:
- inconsistent naming conventions
- poor separation of concerns
- missing null handling
- password storage concerns
- lack of abstraction between business logic and persistence

---

# Exercise 2: Function Refactoring (Python)

## Responsibilities Identified

The original function handles too many tasks:
- order validation
- inventory validation
- customer validation
- price calculation
- discount calculation
- shipping calculation
- tax calculation
- inventory updates
- revenue tracking
- error handling
- result formatting

This violates the Single Responsibility Principle.

---

## Suggested Refactoring

| Responsibility | Suggested Function |
|---|---|
| Validate orders | `validate_order()` |
| Calculate subtotal | `calculate_price()` |
| Apply discounts | `apply_discount()` |
| Calculate shipping | `calculate_shipping()` |
| Calculate tax | `calculate_tax()` |
| Update inventory | `update_inventory()` |
| Build response object | `build_order_result()` |

---

## Refactored Python Example

```python
def process_orders(orders, inventory, customer_data):

    processed_orders = []
    error_orders = []
    total_revenue = 0

    for order in orders:

        validation_error = validate_order(
            order,
            inventory,
            customer_data
        )

        if validation_error:
            error_orders.append(validation_error)
            continue

        subtotal = calculate_price(order, inventory)

        discounted_price = apply_discount(
            subtotal,
            order,
            customer_data
        )

        shipping = calculate_shipping(
            discounted_price,
            order,
            customer_data
        )

        tax = calculate_tax(discounted_price)

        final_price = discounted_price + shipping + tax

        update_inventory(order, inventory)

        total_revenue += final_price

        processed_orders.append(
            build_order_result(
                order,
                discounted_price,
                shipping,
                tax,
                final_price
            )
        )

    return {
        'processed_orders': processed_orders,
        'error_orders': error_orders,
        'total_revenue': total_revenue
    }
```

---

## Additional Issues Detected

### Hidden Side Effects

This line mutates inventory directly:

```python
inventory[item_id]['quantity'] -= quantity
```

This could lead to difficult debugging later.

---

### Hardcoded Business Rules

The function contains hardcoded values such as:

```python
0.08
5.99
15.99
0.9
```

These should be stored as constants or configuration values.

---

### Lack of Type Safety

The function relies heavily on nested dictionaries. Using:
- dataclasses
- TypedDict
- Pydantic models

would improve maintainability.

---

# Exercise 3: Code Duplication Detection (JavaScript)

## Repeated Patterns Identified

The code repeats nearly identical logic for:
- calculating averages
- finding highest values

The only difference is the field being processed:
- `age`
- `income`
- `score`

---

## Suggested Refactoring

### Helper Function Approach

```javascript
function calculateAverage(data, field) {
  let total = 0;

  for (let i = 0; i < data.length; i++) {
    total += data[i][field];
  }

  return total / data.length;
}

function calculateHighest(data, field) {
  let highest = data[0][field];

  for (let i = 1; i < data.length; i++) {
    if (data[i][field] > highest) {
      highest = data[i][field];
    }
  }

  return highest;
}
```

---

## Refactored JavaScript Example

```javascript
function calculateUserStatistics(userData) {

  const fields = ['age', 'income', 'score'];

  const results = {};

  for (const field of fields) {

    results[field] = {
      average: calculateAverage(userData, field),
      highest: calculateHighest(userData, field)
    };
  }

  return results;
}
```

---

## Benefits of Refactoring

### Reduced Duplication

The original code repeated six nearly identical loops.

The refactored version centralizes:
- average calculation logic
- maximum value logic

---

### Easier Maintenance

Future changes only need to be made in one location.

---

### Better Scalability

Adding a new field becomes simple:

```javascript
fields.push('experience');
```

instead of duplicating additional loops.

---

### Improved Readability

The helper-function approach is easier for junior developers to understand than heavily condensed `reduce()`-based solutions.

---

# Reflection Questions

## Which Prompting Strategy Was Most Useful?

The most effective prompting strategy depends on the problem:
- readability prompts work well for legacy code
- refactoring prompts work well for large functions
- duplication prompts work well for repetitive utility code

---

## Improvements Suggested by AI

The AI identified:
- hidden architectural issues
- security concerns
- duplicated logic
- naming inconsistencies
- testability concerns
- separation of concerns issues

Some of these problems are easy to miss during manual review.

---

## Suggestions Worth Questioning

Some AI suggestions may:
- overcomplicate the code
- introduce too many helper methods
- reduce readability through excessive abstraction

Not every "clean code" suggestion improves maintainability.

---

## Safeguards Before Production Refactoring

Before applying AI-generated refactoring:
1. Write unit tests
2. Review changes manually
3. Use incremental commits
4. Run static analysis tools
5. Check performance impacts
6. Conduct security reviews
7. Verify no behavior changed

AI should be treated as:
- a code review assistant
- a brainstorming tool
- a first-pass refactoring helper

rather than a replacement for engineering judgment.