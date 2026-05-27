# Algorithm Deconstruction Challenge  
## Task Priority Sorting and Filtering Algorithm (Python)

---

# Original Function

```python
def calculate_task_score(task):
    """Calculate a priority score for a task based on multiple factors."""
    # Base priority weights
    priority_weights = {
        TaskPriority.LOW: 1,
        TaskPriority.MEDIUM: 2,
        TaskPriority.HIGH: 4,
        TaskPriority.URGENT: 6
    }

    # Calculate base score from priority
    score = priority_weights.get(task.priority, 0) * 10

    # Add due date factor (higher score for tasks due sooner)
    if task.due_date:
        days_until_due = (task.due_date - datetime.now()).days
        if days_until_due < 0:  # Overdue tasks
            score += 35
        elif days_until_due == 0:  # Due today
            score += 20
        elif days_until_due <= 2:  # Due in next 2 days
            score += 15
        elif days_until_due <= 7:  # Due in next week
            score += 10

    # Reduce score for tasks that are completed or in review
    if task.status == TaskStatus.DONE:
        score -= 50
    elif task.status == TaskStatus.REVIEW:
        score -= 15

    # Boost score for tasks with certain tags
    if any(tag in ["blocker", "critical", "urgent"] for tag in task.tags):
        score += 8

    # Boost score for recently updated tasks
    days_since_update = (datetime.now() - task.updated_at).days
    if days_since_update < 1:
        score += 5

    return score

def sort_tasks_by_importance(tasks):
    """Sort tasks by calculated importance score (highest first)."""
    # Calculate scores once and sort by the score
    task_scores = [(calculate_task_score(task), task) for task in tasks]
    sorted_tasks = [task for _, task in sorted(task_scores, reverse=True)]
    return sorted_tasks

def get_top_priority_tasks(tasks, limit=5):
    """Return the top N priority tasks."""
    sorted_tasks = sort_tasks_by_importance(tasks)
    return sorted_tasks[:limit]
```

---

# My Initial Understanding

1. I think this function is trying to rank tasks so the most important work appears first.

2. The inputs seem to be:
   - `task` objects containing:
     - priority
     - due date
     - status
     - tags
     - updated timestamp

   It returns:
   - a numeric score
   - then uses those scores to sort tasks

3. The part that was initially confusing:
   - why some values add points while others subtract points
   - how the sorting avoids recalculating scores repeatedly
   - why overdue tasks get such a large bonus

---

# Step-by-Step Breakdown

## Section 1 — Base Priority Weight

```python
priority_weights = {
    TaskPriority.LOW: 1,
    TaskPriority.MEDIUM: 2,
    TaskPriority.HIGH: 4,
    TaskPriority.URGENT: 6
}

score = priority_weights.get(task.priority, 0) * 10
```

### Purpose

This creates the foundation of the scoring system.

The algorithm converts human-readable priority levels into numbers.

| Priority | Weight | Score |
|---|---|---|
| LOW | 1 | 10 |
| MEDIUM | 2 | 20 |
| HIGH | 4 | 40 |
| URGENT | 6 | 60 |

### Important Observation

The weights are intentionally uneven.

The jump from:
- MEDIUM → HIGH = +20
- HIGH → URGENT = +20

This means priority heavily influences the final ordering.

---

## Section 2 — Due Date Scoring

```python
if task.due_date:
    days_until_due = (task.due_date - datetime.now()).days
```

This calculates how close the task is to its deadline.

### Rules

| Condition | Score Added |
|---|---|
| Overdue | +35 |
| Due today | +20 |
| Due within 2 days | +15 |
| Due within 7 days | +10 |

### Purpose

This makes urgent deadlines rise in the list even if their base priority is lower.

Example:
- A MEDIUM task overdue by 2 days can outrank a HIGH task due next month.

---

## Section 3 — Status Penalties

```python
if task.status == TaskStatus.DONE:
    score -= 50
elif task.status == TaskStatus.REVIEW:
    score -= 15
```

### Purpose

The algorithm reduces attention on tasks already finished or nearly finished.

### Why negative values?

Because the algorithm is trying to prioritize actionable work.

A completed task should almost never appear near the top.

---

## Section 4 — Tag-Based Boosting

```python
if any(tag in ["blocker", "critical", "urgent"] for tag in task.tags):
    score += 8
```

### Purpose

This checks whether a task contains high-impact tags.

### Technique Used

The algorithm uses:

```python
any(...)
```

This is a short-circuit operation.

Meaning:
- it stops checking as soon as it finds one matching tag

This is more efficient than scanning the entire list unnecessarily.

---

## Section 5 — Recent Activity Boost

```python
days_since_update = (datetime.now() - task.updated_at).days
if days_since_update < 1:
    score += 5
```

### Purpose

Recently edited tasks receive a small priority increase.

This reflects a common productivity assumption:

> recently touched tasks are probably actively being worked on

---

# Sorting Phase

```python
task_scores = [(calculate_task_score(task), task) for task in tasks]
```

This creates tuples:

```python
(score, task)
```

Example:

```python
[
   (73, taskA),
   (45, taskB),
   (12, taskC)
]
```

Then:

```python
sorted(task_scores, reverse=True)
```

sorts by the first tuple value automatically.

---

# Why This Is Smart

Instead of:

```python
sorted(tasks, key=calculate_task_score)
```

the algorithm precomputes scores once.

That avoids repeated recalculation during sorting.

This is a small optimization.

---

# Full Example Walkthrough

## Example Tasks

### Task A

```python
priority = HIGH
due tomorrow
status = IN_PROGRESS
tags = ["critical"]
updated today
```

### Score Calculation

Base:

```python
HIGH = 4 × 10 = 40
```

Due soon:

```python
+15
```

Critical tag:

```python
+8
```

Recently updated:

```python
+5
```

Final:

```python
68
```

---

### Task B

```python
priority = MEDIUM
overdue
status = REVIEW
tags = []
updated 5 days ago
```

Base:

```python
20
```

Overdue:

```python
+35
```

Review penalty:

```python
-15
```

Final:

```python
40
```

---

### Task C

```python
priority = URGENT
no due date
status = DONE
tags = ["urgent"]
updated today
```

Base:

```python
60
```

Done penalty:

```python
-50
```

Urgent tag:

```python
+8
```

Recent update:

```python
+5
```

Final:

```python
23
```

---

# Final Sort Order

| Task | Score |
|---|---|
| A | 68 |
| B | 40 |
| C | 23 |

So the sorted result becomes:

```python
[A, B, C]
```

---

# Core Algorithmic Pattern

The main pattern here is:

## Weighted Scoring System

The algorithm combines multiple independent factors into one numeric score.

This is common in:
- recommendation systems
- search ranking
- productivity apps
- issue trackers
- prioritization engines

General formula:

```text
Final Score =
(base importance)
+ urgency adjustments
+ context bonuses
- completion penalties
```

---

# Non-Obvious Design Choices

## 1. Overdue Tasks Receive Huge Weight

```python
+35
```

This is intentional.

The algorithm assumes overdue work is dangerous and should surface quickly.

---

## 2. Completed Tasks Can Still Have Positive Scores

Even after:

```python
-50
```

an URGENT completed task could still have a positive score.

This may or may not be desirable.

Possible improvement:
- filter completed tasks entirely before sorting

---

## 3. Missing Due Dates Are Neutral

No due date:
- neither reward nor penalty

This avoids punishing flexible tasks.

---

# Time Complexity

## Score Calculation

Each task:
- constant-time operations
- small tag scan

Approx:

```text
O(1)
```

per task.

---

## Sorting

Python sorting:

```text
O(n log n)
```

where:
- `n` = number of tasks

Overall complexity:

```text
O(n log n)
```

because sorting dominates runtime.

---

# Possible Improvements

## Improvement 1 — Configurable Weights

Hardcoded numbers:

```python
+35
-50
+8
```

could move into configuration.

---

## Improvement 2 — Exponential Deadline Pressure

Currently deadlines are step-based.

Could instead use gradual urgency:

```text
score_deadline = 50 / (daysUntilDue + 1)
```

This creates smoother prioritization.

---

## Improvement 3 — Avoid Negative Scores

Some tasks may become heavily negative.

Could clamp minimum value:

```python
score = max(score, 0)
```

---

# Reflection Answers

## How did the AI explanation change your understanding?

It clarified that this is not “just sorting.”

It is actually:
1. converting task attributes into numeric weights
2. combining them into a composite score
3. ranking tasks using that score

The explanation also made it clearer why some factors are additive and others are subtractive.

---

## What aspects were still difficult to understand?

The hardest part is deciding appropriate weights.

Questions like:
- Why is overdue worth +35?
- Why is DONE worth -50?

are business-rule decisions rather than technical decisions.

---

## How would you explain this to another junior developer?

I would explain it as:

> “The algorithm turns task properties into points. Higher total points mean higher importance. After calculating points for every task, it sorts them from highest to lowest.”

---

## Did you test this understanding against AI?

Yes.

Walking through concrete examples verified:
- how scores accumulate
- how penalties affect ranking
- how sorting behaves

---

## How might you improve the algorithm?

Potential improvements:
- configurable scoring rules
- machine-learning based weighting
- better deadline decay functions
- separate ranking for completed tasks
- user-customized prioritization

---

# Questions to Test Understanding

## 1. Underlying Principle

Why does the algorithm convert task attributes into a single numeric score instead of sorting separately by priority, due date, and status?

---

## 2. Edge Case

What happens if:
- a task is overdue
- marked DONE
- and tagged “critical”

Could it still rank highly? Why?

---

## 3. Performance

Why is this implementation slightly more efficient?

```python
task_scores = [(calculate_task_score(task), task) for task in tasks]
```

instead of:

```python
sorted(tasks, key=calculate_task_score)
```