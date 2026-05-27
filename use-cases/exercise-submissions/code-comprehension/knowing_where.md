# Task Manager Codebase Exploration Summary

## 1. Initial vs Final Understanding of the Codebase

### Initial Understanding

At the beginning of the exercise, I only knew that the project was a simple Task Manager application written in Python. After looking at the file names (`app.py`, `cli.py`, `models.py`, and `storage.py`), I guessed that:

* `app.py` started the application,
* `cli.py` handled user commands,
* `models.py` contained task-related classes,
* and `storage.py` handled saving and loading data.

I also assumed the project was similar to Trello or a small command-line task tracking system.

---

### Final Understanding

After exploring the codebase and using AI prompts, I gained a clearer understanding of how the application is organized.

The project follows a simple modular structure:

| File         | Responsibility                        |
| ------------ | ------------------------------------- |
| `app.py`     | Main application coordination         |
| `cli.py`     | User interaction and command handling |
| `models.py`  | Task entities and business logic      |
| `storage.py` | Data persistence and file operations  |

I also learned that:

* the application uses object-oriented programming principles,
* task data is stored using file-based persistence,
* and the project separates responsibilities across components to improve maintainability.

I now understand how tasks are created, updated, prioritized, stored, and retrieved throughout the application.

---

# 2. Most Valuable Insights Gained From Each Prompt

## Project Structure Prompt

The most valuable insight was learning how to quickly identify:

* application entry points,
* architectural patterns,
* and the responsibilities of each file.

This helped me understand the overall structure without reading every line of code.

---

## Feature Location Prompt

This prompt helped me understand how to:

* trace functionality through the codebase,
* identify related components,
* and determine where new features should be implemented.

I learned that implementing a feature often affects multiple files, not just one location.

---

## Domain Understanding Prompt

This prompt helped me connect the code to actual business concepts.

I gained a better understanding of:

* task statuses,
* priorities,
* due dates,
* and how business rules are represented in code.

It also helped me think about relationships between entities instead of only focusing on syntax.

---

# 3. Approach to Implementing the New Business Rule

## Business Rule

> Tasks overdue for more than 7 days should automatically be marked as abandoned unless they are high priority.

---

## Files to Modify

| File         | Reason                          |
| ------------ | ------------------------------- |
| `models.py`  | Add new `ABANDONED` task status |
| `app.py`     | Add overdue checking logic      |
| `storage.py` | Persist abandoned task state    |

---

## Planned Changes

### Step 1

Add a new task status:

```python id="a0qgh9"
ABANDONED
```

### Step 2

Check task due dates during task updates or application startup.

### Step 3

If:

* task is overdue by more than 7 days,
* and task priority is not HIGH,

then:

* automatically update status to `ABANDONED`.

### Step 4

Save the updated task information using the storage system.

---

## Questions I Would Ask the Team

Before implementing, I would confirm:

1. Should abandoned tasks still appear in active task lists?
2. Can users restore abandoned tasks?
3. Should HIGH priority and URGENT tasks both be excluded?
4. When should this rule run automatically?
5. Should users receive notifications before abandonment?

---

# 4. Strategies Developed for Approaching Unfamiliar Code

Through this exercise, I developed a more structured approach to understanding unfamiliar projects.

## Strategy 1 — Start With File Structure

Before reading code deeply:

* examine folders,
* identify entry points,
* and understand file responsibilities.

---

## Strategy 2 — Trace One Feature End-to-End

Instead of trying to understand everything at once:

* follow one feature completely through the system.

This makes the architecture easier to understand.

---

## Strategy 3 — Use AI to Validate Understanding

I learned that AI is most useful when:

* validating assumptions,
* identifying missed edge cases,
* and helping connect technical code to business logic.

---

## Strategy 4 — Focus on Business Logic

Understanding:

* why the system behaves a certain way

is often more important than memorizing syntax.

---

## Strategy 5 — Document Findings Continuously

Writing notes while exploring helped me:

* track discoveries,
* identify misconceptions,
* and organize my understanding more clearly.

---

# Conclusion

This exercise improved my ability to:

* understand unfamiliar codebases,
* locate feature implementations,
* analyze domain models,
* and plan software changes systematically.

It also showed me how AI prompts can support learning and accelerate onboarding into an unfamiliar project.
