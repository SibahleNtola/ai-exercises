# Design Pattern Implementation Challenge

## Selected Pattern
Factory Pattern

## Original Problem

The original `DatabaseConnection` class used large conditional
statements to handle multiple database types.

Problems identified:

- Violated Open/Closed Principle
- Difficult to maintain
- Difficult to extend
- Constructor handled too many responsibilities

---

## Chosen Design Pattern

Factory Pattern

The Factory Pattern was used to separate object creation from
business logic.

---

## Refactored Structure

```text
DatabaseConnection
├── MySQLConnection
├── PostgreSQLConnection
├── MongoDBConnection
└── RedisConnection

DatabaseFactory
```

---

## Benefits Gained

### 1. Improved Maintainability

Each database implementation is isolated into its own class.

### 2. Easier Extensibility

New databases can be added without modifying existing logic.

### 3. Reduced Conditional Complexity

Large `if/elif` chains were removed.

### 4. Better Testing

Each connection type can be tested independently.

---

## Challenges Encountered

- Deciding which logic belongs in the factory
- Managing shared configuration fields
- Avoiding duplicated connection setup code

---

## Conclusion

The Factory Pattern significantly improved scalability and code organization while reducing coupling between database implementations.
# Reflection Questions

## How did implementing the pattern improve maintainability?

The Factory Pattern reduced conditional complexity and separated
database-specific behavior into independent classes. This makes
the code easier to modify and debug.

---

## What future changes will be easier?

Adding support for databases like SQLite or Oracle will now only
require creating a new class and updating the factory.

---

## Were there unexpected challenges?

One challenge was deciding how much logic should remain inside
the factory versus the connection classes themselves.