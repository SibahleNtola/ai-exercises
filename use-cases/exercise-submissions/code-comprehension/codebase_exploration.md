# Codebase Exploration Challenge

## Introduction

For this exercise, I explored the Python version of the Task Manager application. The purpose of the exercise was to understand an unfamiliar codebase using AI-assisted prompt strategies instead of immediately modifying the code.

The main project files were:

* `app.py`
* `cli.py`
* `models.py`
* `storage.py`

At the start, I did not fully understand how these files interacted, so I used structured prompts and guided exploration to build understanding gradually.

---

# Part 1: Understanding a Specific Feature

## Feature Explored

Task creation and task status updates.

---

## Files Related to the Feature

| File         | Purpose                                           |
| ------------ | ------------------------------------------------- |
| `cli.py`     | Handles user commands for creating/updating tasks |
| `models.py`  | Defines the Task object and task status logic     |
| `storage.py` | Saves and retrieves task data                     |
| `app.py`     | Coordinates application flow                      |

---

# Main Components Involved

## 1. CLI Layer (`cli.py`)

Handles:

* user input,
* command parsing,
* and calling task operations.

Example responsibilities:

* create task,
* update task status,
* display tasks.

---

## 2. Domain Model (`models.py`)

Contains:

* task entities,
* statuses,
* priorities,
* and task-related business rules.

Example:

```python id="5d4gnx"
Task
TaskStatus
TaskPriority
```

---

## 3. Storage Layer (`storage.py`)

Responsible for:

* saving tasks,
* loading tasks,
* and persisting task state.

---

## Execution Flow for Task Creation

```text id="c7uee8"
User Command
 ↓
cli.py receives input
 ↓
Task object created in models.py
 ↓
Task passed to storage.py
 ↓
Task saved to file/database
```

---

## Execution Flow for Task Status Updates

```text id="y4jpnv"
User updates task status
 ↓
cli.py processes command
 ↓
models.py updates task object
 ↓
storage.py persists changes
```

---

## How Data Is Stored and Retrieved

The application uses a storage layer to:

* save task data,
* retrieve existing tasks,
* and update task information.

The storage system acts as an abstraction between:

* business logic,
* and persistence.

---

## Interesting Design Patterns Identified

| Pattern                | Description                                       |
| ---------------------- | ------------------------------------------------- |
| Separation of Concerns | Different files handle different responsibilities |
| Layered Structure      | CLI → Models → Storage                            |
| Object-Oriented Design | Tasks represented as objects                      |

---

# Part 2: Deepening Understanding Through Guided Questions

## Feature Explored

Task prioritization system.

---

# Initial Understanding

Initially, I believed:

* task priority was simply a label like LOW or HIGH,
* and tasks were sorted directly using those labels.

---

# What I Discovered

After exploring the code and using AI-guided questions, I discovered:

* priorities are part of a weighted scoring system,
* due dates and statuses also affect importance,
* and business rules influence sorting behavior.

---

# Key Insights

## Insight 1 — Priority Is Dynamic

Tasks are not ranked using priority alone.

Other factors include:

* due dates,
* tags,
* completion status,
* and update timestamps.

---

## Insight 2 — Business Logic Exists in Multiple Places

Task importance is affected by:

* model logic,
* scoring functions,
* and sorting behavior.

---

## Insight 3 — Status Changes Affect Priority

Completed tasks lose importance through score penalties.

---

# Misconceptions Clarified

| Initial Assumption               | Correct Understanding                    |
| -------------------------------- | ---------------------------------------- |
| Priority alone controls sorting  | Multiple weighted factors affect sorting |
| DONE tasks remain high if urgent | Completion heavily reduces importance    |
| Tags are only labels             | Some tags directly affect scoring        |

---

# Part 3: Mapping Data Flow

## Feature Explored

Marking a task as complete.

---

# Entry Points Identified

| Component    | Role                           |
| ------------ | ------------------------------ |
| `cli.py`     | Receives complete-task command |
| `models.py`  | Updates task status            |
| `storage.py` | Saves updated task             |

---

# Data Flow Diagram

```text id="x4jmhz"
User marks task complete
 ↓
cli.py receives command
 ↓
Task loaded from storage
 ↓
models.py updates status to DONE
 ↓
Task updated in memory
 ↓
storage.py saves updated task
 ↓
Updated task persisted
```

---

# State Changes During Completion

| Before      | After                  |
| ----------- | ---------------------- |
| IN_PROGRESS | DONE                   |
| Active task | Completed task         |
| High score  | Reduced priority score |

---

# Potential Points of Failure

| Possible Issue        | Impact               |
| --------------------- | -------------------- |
| Task not found        | Update fails         |
| Storage write failure | Changes lost         |
| Invalid status update | Incorrect task state |
| Corrupted task data   | Persistence issues   |

---

# Persistence Process

When task state changes:

1. task object updates in memory,
2. storage layer writes updated data,
3. application reloads updated information when needed.

---

# Part 4: Reflection and Presentation Notes

# High-Level Architecture Overview

The application follows a simple layered architecture:

```text id="lbk5o7"
CLI Layer
 ↓
Application Logic
 ↓
Domain Models
 ↓
Storage Layer
```

Each layer has a specific responsibility.

---

# How the Three Key Features Work

| Feature             | Description                            |
| ------------------- | -------------------------------------- |
| Task Creation       | CLI creates task object and stores it  |
| Task Prioritization | Weighted scoring determines importance |
| Task Completion     | Status updated and persisted           |

---

# Interesting Design Pattern

The most interesting design pattern was:

* Separation of Concerns.

The project separates:

* user interaction,
* business logic,
* and storage responsibilities.

This makes the application easier to understand and maintain.

---

# Most Challenging Aspect

The hardest part was:

* tracing data flow across multiple files,
* especially understanding how state changes persisted.

The AI prompts helped by:

* guiding exploration,
* asking targeted questions,
* and helping connect business logic to implementation details.

---

# Final Reflection

This exercise improved my ability to:

* understand unfamiliar codebases,
* analyze execution flow,
* map application architecture,
* and use AI prompts effectively for software comprehension.

I also learned the importance of:

* tracing features end-to-end,
* documenting discoveries,
* and validating assumptions during exploration.

---

# Key Strategies Developed

## 1. Start With File Structure

Understand the project layout before reading deeply.

---

## 2. Trace One Feature Completely

Following one feature end-to-end improves architectural understanding.

---

## 3. Use AI to Validate Understanding

AI was most useful for:

* clarifying misconceptions,
* identifying missing edge cases,
* and explaining relationships between components.

---

## 4. Focus on Business Logic

Understanding:

* why the system behaves a certain way

is often more valuable than memorizing syntax.

---

# Conclusion

By the end of this exercise, I was able to:

* explain the overall architecture,
* understand data flow,
* identify major components,
* and analyze how the application manages task state and business rules.

The exercise also demonstrated how structured AI prompts can accelerate onboarding into unfamiliar codebases.
