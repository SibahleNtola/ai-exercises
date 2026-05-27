## Part 1 — Test Plan

### Functions Under Test

```python
def calculate_task_score(task): ...
def sort_tasks_by_importance(tasks): ...
def get_top_priority_tasks(tasks, limit=5): ...
```

### Dependency Map

```
calculate_task_score
        ↓
sort_tasks_by_importance
        ↓
get_top_priority_tasks
```

> **Key insight:** `calculate_task_score` is the foundation of the chain.
> A bug there breaks all three functions. Unit test in isolation first,
> then integration test the full chain.

---

### Priority 1 — Unit Tests: `calculate_task_score`

These run first since everything depends on this function.

| # | Test Case | Type | Input | Expected Output |
|---|-----------|------|-------|----------------|
| 1 | Baseline score | Unit | MEDIUM priority, no due date, TODO, no tags | Score = 20 |
| 2 | DONE status reduces score | Unit | MEDIUM priority, DONE status | Score = 20 − 50 = −30 |
| 3 | REVIEW status reduces score | Unit | MEDIUM priority, REVIEW status | Score = 20 − 15 = 5 |
| 4 | Overdue task boost | Unit | Any task, due date in the past | +35 added to score |
| 5 | Due today boost | Unit | due_date = today | +20 added to score |
| 6 | Due in exactly 2 days | Unit | due_date = now + 2 days | +15 not +10 (boundary) |
| 7 | Due in exactly 7 days | Unit | due_date = now + 7 days | +10 added to score |
| 8 | Urgent tag boost | Unit | Task tagged "blocker" | +8 added to score |
| 9 | Multiple matching tags | Unit | Tagged "blocker", "critical", "urgent" | Still only +8 |
| 10 | Recently updated boost | Unit | updated_at = today | +5 added to score |
| 11 | Unknown priority | Unit | Priority not in weights dict | Base score = 0 |
| 12 | No due date | Unit | due_date = None | No crash, due date block skipped |
| 13 | DONE + overdue combined | Unit | DONE status + past due date | 20 + 35 − 50 = 5 |
| 14 | All boosts combined | Unit | Overdue + urgent tag + recently updated | All stack: +35 +8 +5 |

---

### Priority 2 — Unit Tests: `sort_tasks_by_importance`

Mock `calculate_task_score` to return fixed scores — testing sorting logic only.

| # | Test Case | Type | Input | Expected Output |
|---|-----------|------|-------|----------------|
| 15 | Descending order | Unit (mocked) | Tasks with scores [30, 75, 10, 55] | Tasks returned as [75, 55, 30, 10] |
| 16 | Equal scores | Unit (mocked) | Two tasks with same score | Both returned, order stable |
| 17 | Single task | Unit (mocked) | One task | Returns that one task |
| 18 | Empty list | Unit (mocked) | No tasks | Returns empty list, no crash |

---

### Priority 3 — Unit Tests: `get_top_priority_tasks`

Mock `sort_tasks_by_importance` to return a pre-sorted list — testing limit logic only.

| # | Test Case | Type | Input | Expected Output |
|---|-----------|------|-------|----------------|
| 19 | Default limit | Unit (mocked) | 10 tasks, no limit specified | Returns top 5 |
| 20 | Custom limit | Unit (mocked) | 10 tasks, limit=3 | Returns top 3 |
| 21 | Limit exceeds task count | Unit (mocked) | 3 tasks, limit=5 | Returns all 3, no crash |
| 22 | limit=0 | Unit (mocked) | Any tasks, limit=0 | Returns empty list |
| 23 | Negative limit | Unit (mocked) | Any tasks, limit=−1 | **Bug risk** — returns all except last |

---

### Priority 4 — Integration Tests: Full Chain

No mocking — all three functions run together as they would in production.

| # | Test Case | Type | Input | Expected Output |
|---|-----------|------|-------|----------------|
| 24 | Top task is urgent + overdue | Integration | Mix of tasks, one urgent+overdue | That task appears first |
| 25 | DONE tasks sink to bottom | Integration | Mix of tasks, one DONE | DONE task appears last |
| 26 | Full chain with limit | Integration | 10 mixed tasks, limit=3 | Correct top 3 returned end-to-end |
| 27 | All DONE tasks | Integration | 5 DONE tasks | All returned with negative scores, still sorted |

---

### Open Questions for the Developer

- Should `get_top_priority_tasks` validate that `limit` is a positive integer?
- Is a negative overall score for a DONE + overdue task intentional behaviour?
- Should equal-score tasks have a tiebreaker (e.g. most recently updated)?

---

## Part 2 — Improved Unit Tests

### The Function Being Tested

```python
def calculate_task_score(task):
    """Calculate a priority score for a task based on multiple factors."""
    priority_weights = {
        TaskPriority.LOW: 1,
        TaskPriority.MEDIUM: 2,
        TaskPriority.HIGH: 4,
        TaskPriority.URGENT: 6
    }

    score = priority_weights.get(task.priority, 0) * 10

    if task.due_date:
        days_until_due = (task.due_date - datetime.now()).days
        if days_until_due < 0:
            score += 35
        elif days_until_due == 0:
            score += 20
        elif days_until_due <= 2:
            score += 15
        elif days_until_due <= 7:
            score += 10

    if task.status == TaskStatus.DONE:
        score -= 50
    elif task.status == TaskStatus.REVIEW:
        score -= 15

    if any(tag in ["blocker", "critical", "urgent"] for tag in task.tags):
        score += 8

    days_since_update = (datetime.now() - task.updated_at).days
    if days_since_update < 1:
        score += 5

    return score
```

### Exercise 2.1 — Baseline and Status Tests

```python
from datetime import datetime, timedelta
import pytest


class TestCalculateTaskScoreBaseline:
    """
    Tests for the baseline scoring and status reduction logic.
    Establish the foundation before testing edge cases.
    """

    def test_medium_priority_task_with_no_due_date_returns_score_of_20(self):
        """
        Simplest possible case — confirms the foundation works.
        All other tests build on this baseline of 20.
        """
        # Arrange
        task = Task(
            priority=TaskPriority.MEDIUM,       # 2 * 10 = 20
            status=TaskStatus.TODO,
            due_date=None,
            tags=[],
            updated_at=datetime.now() - timedelta(days=5)  # Not recently updated
        )

        # Act
        score = calculate_task_score(task)

        # Assert — precise value, not just > 0
        assert score == 20, f"Expected 20 for MEDIUM priority baseline, got {score}"

    def test_done_status_reduces_score_by_50(self):
        """
        DONE is the largest single reduction in the function (-50).
        Confirms completed tasks won't surface as high priority.
        """
        # Arrange
        task = Task(
            priority=TaskPriority.MEDIUM,       # Base = 20
            status=TaskStatus.DONE,             # Should reduce by 50
            due_date=None,
            tags=[],
            updated_at=datetime.now() - timedelta(days=5)
        )

        # Act
        score = calculate_task_score(task)

        # Assert — 20 - 50 = -30
        assert score == -30, f"Expected -30 (20 base - 50 done), got {score}"

    def test_review_status_reduces_score_by_15(self):
        """
        REVIEW reduces score less severely than DONE.
        Tasks in review should still appear but with lower priority.
        """
        # Arrange
        task = Task(
            priority=TaskPriority.MEDIUM,       # Base = 20
            status=TaskStatus.REVIEW,           # Should reduce by 15
            due_date=None,
            tags=[],
            updated_at=datetime.now() - timedelta(days=5)
        )

        # Act
        score = calculate_task_score(task)

        # Assert — 20 - 15 = 5
        assert score == 5, f"Expected 5 (20 base - 15 review), got {score}"

    def test_unknown_priority_returns_base_score_of_zero(self):
        """
        Edge case: priority not in the weights dictionary.
        The .get(task.priority, 0) default should handle this gracefully.
        """
        # Arrange
        task = Task(
            priority="UNKNOWN_PRIORITY",        # Not in priority_weights dict
            status=TaskStatus.TODO,
            due_date=None,
            tags=[],
            updated_at=datetime.now() - timedelta(days=5)
        )

        # Act
        score = calculate_task_score(task)

        # Assert — 0 * 10 = 0
        assert score == 0, f"Expected 0 for unknown priority, got {score}"

    def test_all_priority_weights_produce_correct_base_scores(self):
        """
        Parametrized check — confirms all four priority weights are correct.
        """
        expected_scores = {
            TaskPriority.LOW: 10,       # 1 * 10
            TaskPriority.MEDIUM: 20,    # 2 * 10
            TaskPriority.HIGH: 40,      # 4 * 10
            TaskPriority.URGENT: 60,    # 6 * 10
        }

        for priority, expected in expected_scores.items():
            task = Task(
                priority=priority,
                status=TaskStatus.TODO,
                due_date=None,
                tags=[],
                updated_at=datetime.now() - timedelta(days=5)
            )
            score = calculate_task_score(task)
            assert score == expected, (
                f"Expected {expected} for {priority}, got {score}"
            )
```

### Exercise 2.2 — Due Date Calculation Tests

```python
class TestCalculateTaskScoreDueDates:
    """
    Tests for the due date calculation portion of calculate_task_score.

    Due date scoring rules:
      Overdue  (days < 0):    +35
      Today    (days == 0):   +20
      <= 2days (days <= 2):   +15
      <= 7days (days <= 7):   +10
      No due date:            +0

    All tests use MEDIUM priority (base=20), TODO status, no tags,
    and updated 5 days ago — so only the due date factor varies.
    """

    def _make_task(self, due_date):
        """Helper: create a controlled task where only due_date varies."""
        return Task(
            priority=TaskPriority.MEDIUM,
            status=TaskStatus.TODO,
            due_date=due_date,
            tags=[],
            updated_at=datetime.now() - timedelta(days=5)
        )

    # --- Core behaviours ---

    def test_overdue_task_adds_35_to_base_score(self):
        """Overdue tasks should get +35 boost."""
        task = self._make_task(
            due_date=datetime.now() - timedelta(days=3)  # Clearly in the past
        )
        score = calculate_task_score(task)
        # 20 base + 35 overdue = 55
        assert score == 55, f"Expected 55 (20 base + 35 overdue), got {score}"

    def test_task_due_today_adds_20_to_base_score(self):
        """Tasks due today should get +20 boost."""
        # Use noon to avoid any hour/minute edge cases with .days rounding
        task = self._make_task(
            due_date=datetime.now().replace(hour=12, minute=0, second=0)
        )
        score = calculate_task_score(task)
        # 20 base + 20 due today = 40
        assert score == 40, f"Expected 40 (20 base + 20 due today), got {score}"

    def test_no_due_date_returns_base_score_only(self):
        """Tasks with no due date should not crash and return base score only."""
        task = self._make_task(due_date=None)
        score = calculate_task_score(task)
        assert score == 20, f"Expected 20 (base only, no due date), got {score}"

    # --- Boundary tests ---

    def test_task_due_in_exactly_2_days_adds_15_not_10(self):
        """
        Boundary test: exactly 2 days should hit the '<= 2' branch (+15),
        NOT the '<= 7' branch (+10).
        This is a common off-by-one bug location.
        """
        task = self._make_task(
            due_date=datetime.now() + timedelta(days=2)
        )
        score = calculate_task_score(task)
        # 20 base + 15 = 35, NOT 20 + 10 = 30
        assert score == 35, f"Expected 35 (20 base + 15 for <=2 days), got {score}"

    def test_task_due_in_exactly_7_days_adds_10_not_0(self):
        """
        Boundary test: exactly 7 days should hit the '<= 7' branch (+10),
        NOT fall through with no boost.
        """
        task = self._make_task(
            due_date=datetime.now() + timedelta(days=7)
        )
        score = calculate_task_score(task)
        # 20 base + 10 = 30, NOT just 20
        assert score == 30, f"Expected 30 (20 base + 10 for <=7 days), got {score}"

    def test_task_due_in_8_days_adds_no_due_date_boost(self):
        """Tasks due in more than 7 days should get no due date boost."""
        task = self._make_task(
            due_date=datetime.now() + timedelta(days=8)
        )
        score = calculate_task_score(task)
        assert score == 20, f"Expected 20 (base only, >7 days away), got {score}"

    def test_task_due_in_3_days_adds_10(self):
        """Tasks due in 3–7 days should get +10 boost."""
        task = self._make_task(
            due_date=datetime.now() + timedelta(days=3)
        )
        score = calculate_task_score(task)
        # 20 base + 10 = 30
        assert score == 30, f"Expected 30 (20 base + 10 for 3-7 days), got {score}"

    # --- Combined factor tests ---

    def test_done_status_and_overdue_combined(self):
        """
        DONE + overdue: reductions and boosts both apply.
        Score can go positive because overdue(+35) partially offsets done(-50).
        """
        task = Task(
            priority=TaskPriority.MEDIUM,                          # Base = 20
            status=TaskStatus.DONE,                                # -50
            due_date=datetime.now() - timedelta(days=3),           # +35
            tags=[],
            updated_at=datetime.now() - timedelta(days=5)
        )
        score = calculate_task_score(task)
        # 20 + 35 - 50 = 5
        assert score == 5, f"Expected 5 (20 base + 35 overdue - 50 done), got {score}"

    def test_maximum_possible_score_for_overdue_task(self):
        """
        All boosts combined: URGENT + overdue + critical tag + recently updated.
        Verifies all factors stack correctly and documents the upper bound.
        """
        task = Task(
            priority=TaskPriority.URGENT,                          # Base = 60
            status=TaskStatus.TODO,
            due_date=datetime.now() - timedelta(days=1),           # +35 overdue
            tags=["critical"],                                     # +8 tag boost
            updated_at=datetime.now()                              # +5 recent update
        )
        score = calculate_task_score(task)
        # 60 + 35 + 8 + 5 = 108
        assert score == 108, f"Expected 108 (max score), got {score}"
```

---

## Part 3 — TDD Implementation

### Exercise 3.1 — New Feature: Assigned User Boost (+12)

**Feature requirement:** Tasks assigned to the current user should get a score boost of +12.

**TDD cycle followed:**

```
Write failing test → Implement minimal code → Verify passing → Write next test → Repeat
```

#### Code Change

```python
# BEFORE
def calculate_task_score(task):

# AFTER — minimal change: one parameter, one if statement
def calculate_task_score(task, current_user=None):
    ...
    # Boost score for tasks assigned to current user
    if current_user and task.assigned_to == current_user:
        score += 12

    return score
```

> `current_user=None` default ensures existing calls throughout the codebase
> don't break — backward compatible by design.

#### Test Suite

```python
class TestAssignedUserBoost:
    """
    TDD tests for the assigned user +12 boost feature.
    Written in the order they were developed during the TDD cycle.
    """

    def test_task_assigned_to_current_user_adds_12_to_score(self):
        """
        Test 1 (Happy path) — written FIRST, before the feature existed.
        This was the failing test that drove the implementation.
        """
        # Arrange
        current_user = "sibs"
        task = Task(
            priority=TaskPriority.MEDIUM,       # Base = 20
            status=TaskStatus.TODO,
            due_date=None,
            tags=[],
            updated_at=datetime.now() - timedelta(days=5),
            assigned_to="sibs"                  # Matches current user
        )

        # Act
        score = calculate_task_score(task, current_user=current_user)

        # Assert — 20 base + 12 assigned boost = 32
        assert score == 32, f"Expected 32 (20 base + 12 assigned), got {score}"

    def test_task_assigned_to_different_user_gets_no_boost(self):
        """
        Test 2 — proves the boost only applies to the CURRENT user.
        Catches the bug where 'or' is used instead of 'and' in the condition.
        """
        # Arrange
        current_user = "sibs"
        task = Task(
            priority=TaskPriority.MEDIUM,       # Base = 20
            status=TaskStatus.TODO,
            due_date=None,
            tags=[],
            updated_at=datetime.now() - timedelta(days=5),
            assigned_to="thabo"                 # Different user — no boost
        )

        # Act
        score = calculate_task_score(task, current_user=current_user)

        # Assert — no boost applied, base score only
        assert score == 20, f"Expected 20 (no boost for different user), got {score}"

    def test_task_with_no_assigned_user_gets_no_boost(self):
        """
        Test 3 (Safety) — assigned_to=None should not crash and give no boost.
        """
        # Arrange
        task = Task(
            priority=TaskPriority.MEDIUM,
            status=TaskStatus.TODO,
            due_date=None,
            tags=[],
            updated_at=datetime.now() - timedelta(days=5),
            assigned_to=None                    # No user assigned
        )

        # Act
        score = calculate_task_score(task, current_user="sibs")

        # Assert — no boost, no crash
        assert score == 20, f"Expected 20 (no assigned user), got {score}"

    def test_no_current_user_passed_gets_no_boost(self):
        """
        Test 4 (Safety) — omitting current_user entirely defaults to None.
        Verifies backward compatibility with existing code.
        """
        # Arrange
        task = Task(
            priority=TaskPriority.MEDIUM,
            status=TaskStatus.TODO,
            due_date=None,
            tags=[],
            updated_at=datetime.now() - timedelta(days=5),
            assigned_to="sibs"
        )

        # Act — no current_user passed, defaults to None
        score = calculate_task_score(task)

        # Assert — no boost, no crash
        assert score == 20, f"Expected 20 (no current user passed), got {score}"

    def test_assigned_to_current_user_and_overdue_boosts_stack(self):
        """
        Test 5 (Combination) — assigned boost and overdue boost should both apply.
        Verifies the new feature integrates correctly with existing logic.
        """
        # Arrange
        task = Task(
            priority=TaskPriority.MEDIUM,                          # Base = 20
            status=TaskStatus.TODO,
            due_date=datetime.now() - timedelta(days=3),           # +35 overdue
            tags=[],
            updated_at=datetime.now() - timedelta(days=5),
            assigned_to="sibs"                                     # +12 assigned
        )

        # Act
        score = calculate_task_score(task, current_user="sibs")

        # Assert — 20 + 35 + 12 = 67
        assert score == 67, f"Expected 67 (20 base + 35 overdue + 12 assigned), got {score}"
```

---

### Exercise 3.2 — Bug Fix: `days_since_update` Calculation

**Bug report:** The `days_since_update` calculation uses `.seconds` instead of `.days`,
causing tasks updated several days ago to incorrectly receive the recent update boost.

**Root cause:**

```python
# BUGGY — .seconds only counts seconds within the current day,
# ignoring full elapsed days entirely
days_since_update = (datetime.now() - task.updated_at).seconds / 86400

# FIXED — .days counts full elapsed days correctly
days_since_update = (datetime.now() - task.updated_at).days
```

**Why `.seconds` is wrong:** A `timedelta` of 3 days has `.days = 3` but `.seconds = 0`.
The buggy version sees 0 / 86400 = 0.0, which is `< 1`, so the +5 boost is applied
to a task updated 3 days ago — completely wrong.

#### Bug-Reproducing Tests (written BEFORE the fix)

```python
class TestDaysSinceUpdateCalculation:
    """
    TDD tests for the days_since_update bug fix.

    Test 1 & 2 were written first to reproduce the bug.
    Tests 3-5 were added as regression guards after the fix.
    """

    def test_task_updated_today_gets_5_point_boost(self):
        """
        Happy path — updated within last 24 hours should get +5.
        This passed even with the bug (coincidentally correct for recent updates).
        """
        # Arrange
        task = Task(
            priority=TaskPriority.MEDIUM,       # Base = 20
            status=TaskStatus.TODO,
            due_date=None,
            tags=[],
            updated_at=datetime.now() - timedelta(hours=2)  # 2 hours ago
        )

        # Act
        score = calculate_task_score(task)

        # Assert — 20 base + 5 recent update = 25
        assert score == 25, f"Expected 25 (20 base + 5 recent update), got {score}"

    def test_task_updated_3_days_ago_gets_no_boost(self):
        """
        BUG-REPRODUCING TEST — written before the fix.
        With the buggy .seconds version this test FAILS because
        .seconds returns 0 for a 3-day timedelta, triggering the boost wrongly.
        """
        # Arrange
        task = Task(
            priority=TaskPriority.MEDIUM,       # Base = 20
            status=TaskStatus.TODO,
            due_date=None,
            tags=[],
            updated_at=datetime.now() - timedelta(days=3)  # 3 days ago = NOT recent
        )

        # Act
        score = calculate_task_score(task)

        # Assert — base score only, no recent update boost
        assert score == 20, f"Expected 20 (no boost for 3-day-old update), got {score}"

    # --- Regression tests added after the fix ---

    def test_task_updated_exactly_1_day_ago_gets_no_boost(self):
        """
        Boundary regression — exactly 1 day ago should NOT get boost.
        days_since_update = 1, which is NOT < 1.
        """
        task = Task(
            priority=TaskPriority.MEDIUM,
            status=TaskStatus.TODO,
            due_date=None,
            tags=[],
            updated_at=datetime.now() - timedelta(days=1)
        )
        score = calculate_task_score(task)
        assert score == 20, f"Expected 20 (exactly 1 day = no boost), got {score}"

    def test_task_updated_23_hours_ago_gets_boost(self):
        """
        Boundary regression — 23 hours IS less than 1 day, boost should apply.
        days_since_update = 0, which IS < 1.
        """
        task = Task(
            priority=TaskPriority.MEDIUM,
            status=TaskStatus.TODO,
            due_date=None,
            tags=[],
            updated_at=datetime.now() - timedelta(hours=23)
        )
        score = calculate_task_score(task)
        assert score == 25, f"Expected 25 (23 hours = recent, boost applies), got {score}"

    def test_task_updated_1_week_ago_gets_no_boost(self):
        """Far past update — definitely no boost."""
        task = Task(
            priority=TaskPriority.MEDIUM,
            status=TaskStatus.TODO,
            due_date=None,
            tags=[],
            updated_at=datetime.now() - timedelta(days=7)
        )
        score = calculate_task_score(task)
        assert score == 20, f"Expected 20 (1 week old = no boost), got {score}"
```

---

## Part 4 — Integration Tests

### What Integration Tests Verify

Unlike unit tests (which test each function in isolation with mocking),
integration tests run all three functions together with **no mocking** —
exactly as they would behave in production.

They answer the question: *does the whole chain produce the right real-world result?*

```python
class TestTaskPriorityWorkflowIntegration:
    """
    Integration tests for the full task priority workflow.
    No mocking — all three functions run together as in production.

    Chain under test:
    calculate_task_score → sort_tasks_by_importance → get_top_priority_tasks
    """

    def _make_task(self, name, priority, status=TaskStatus.TODO,
                   due_date=None, tags=[], days_since_update=5):
        """Helper to create named tasks for readable test data."""
        return Task(
            name=name,
            priority=priority,
            status=status,
            due_date=due_date,
            tags=tags,
            updated_at=datetime.now() - timedelta(days=days_since_update)
        )

    # --- Scenario 1: Correct ordering end to end ---

    def test_tasks_sorted_by_importance_highest_first(self):
        """
        Given a mixed list in wrong order, sort_tasks_by_importance
        should return them in descending score order end to end.
        """
        # Arrange — intentionally in wrong order
        task_low    = self._make_task("Low Task",    TaskPriority.LOW)       # Score ~10
        task_medium = self._make_task("Medium Task", TaskPriority.MEDIUM)    # Score ~20
        task_high   = self._make_task("High Task",   TaskPriority.HIGH)      # Score ~40

        tasks = [task_low, task_medium, task_high]

        # Act
        sorted_tasks = sort_tasks_by_importance(tasks)

        # Assert
        assert sorted_tasks[0].name == "High Task", \
            f"Expected 'High Task' first, got '{sorted_tasks[0].name}'"
        assert sorted_tasks[1].name == "Medium Task", \
            f"Expected 'Medium Task' second, got '{sorted_tasks[1].name}'"
        assert sorted_tasks[2].name == "Low Task", \
            f"Expected 'Low Task' last, got '{sorted_tasks[2].name}'"

    # --- Scenario 2: Urgent overdue task always surfaces first ---

    def test_urgent_overdue_critical_task_always_first(self):
        """
        An urgent, overdue, critically tagged task should always
        appear at the top regardless of what other tasks exist.
        Expected score: URGENT(60) + overdue(35) + critical tag(8) = 103
        """
        # Arrange
        task_urgent = self._make_task(
            "Urgent Task",
            priority=TaskPriority.URGENT,
            due_date=datetime.now() - timedelta(days=2),   # Overdue
            tags=["critical"]
        )
        task_high = self._make_task(
            "High Task",
            priority=TaskPriority.HIGH,
            due_date=datetime.now() + timedelta(days=1)    # Due tomorrow
        )
        task_medium = self._make_task("Medium Task", TaskPriority.MEDIUM)

        # Intentionally in wrong order
        tasks = [task_medium, task_high, task_urgent]

        # Act
        result = get_top_priority_tasks(tasks, limit=3)

        # Assert
        assert result[0].name == "Urgent Task", \
            f"Expected 'Urgent Task' first, got '{result[0].name}'"

    # --- Scenario 3: DONE tasks sink to the bottom ---

    def test_done_task_sinks_to_bottom_regardless_of_priority(self):
        """
        A DONE task should always appear last even if it has high priority.
        Expected score: HIGH(40) + DONE(-50) = -10 — lower than any active task.
        """
        # Arrange
        task_done   = self._make_task("Done Task",   TaskPriority.HIGH,   status=TaskStatus.DONE)
        task_low    = self._make_task("Low Task",    TaskPriority.LOW)
        task_medium = self._make_task("Medium Task", TaskPriority.MEDIUM)

        tasks = [task_done, task_low, task_medium]

        # Act
        sorted_tasks = sort_tasks_by_importance(tasks)

        # Assert — DONE task last despite high priority
        assert sorted_tasks[-1].name == "Done Task", \
            f"Expected 'Done Task' last, got '{sorted_tasks[-1].name}'"

    # --- Scenario 4: Limit works correctly end to end ---

    def test_get_top_priority_tasks_returns_correct_limit(self):
        """
        get_top_priority_tasks should return exactly N tasks,
        and they should be the N highest scoring ones.
        """
        # Arrange
        tasks = [
            self._make_task("Task 1", TaskPriority.LOW),        # Score ~10
            self._make_task("Task 2", TaskPriority.MEDIUM),     # Score ~20
            self._make_task("Task 3", TaskPriority.HIGH),       # Score ~40
            self._make_task("Task 4", TaskPriority.URGENT),     # Score ~60
            self._make_task("Task 5", TaskPriority.LOW),        # Score ~10
        ]

        # Act
        result = get_top_priority_tasks(tasks, limit=3)

        # Assert — exactly 3 returned
        assert len(result) == 3, f"Expected 3 tasks, got {len(result)}"

        # Assert — correct 3 returned
        result_names = [t.name for t in result]
        assert "Task 4" in result_names, "URGENT task should be in top 3"
        assert "Task 3" in result_names, "HIGH task should be in top 3"
        assert "Task 2" in result_names, "MEDIUM task should be in top 3"
        assert "Task 1" not in result_names, "LOW task should NOT be in top 3"

    # --- Scenario 5: Limit exceeds available tasks ---

    def test_get_top_priority_tasks_with_limit_exceeding_task_count(self):
        """
        If limit=5 but only 3 tasks exist, all 3 should be returned.
        Python slicing handles this gracefully — no crash, no empty slots.
        """
        # Arrange
        tasks = [
            self._make_task("Task 1", TaskPriority.LOW),
            self._make_task("Task 2", TaskPriority.MEDIUM),
            self._make_task("Task 3", TaskPriority.HIGH),
        ]

        # Act
        result = get_top_priority_tasks(tasks, limit=5)

        # Assert — all 3 returned, not 5 with empty slots
        assert len(result) == 3, f"Expected 3 tasks (not 5), got {len(result)}"

    # --- Scenario 6: Empty task list ---

    def test_full_workflow_with_empty_task_list(self):
        """
        Edge case — empty list should flow through all three
        functions without crashing and return an empty list.
        """
        # Act
        sorted_tasks = sort_tasks_by_importance([])
        top_tasks    = get_top_priority_tasks([], limit=5)

        # Assert
        assert sorted_tasks == [], "Expected empty list from sort"
        assert top_tasks    == [], "Expected empty list from get_top"
```

---

## Reflection

### What I learned about testing through this exercise

**1. Vague assertions let bugs hide**

My first instinct was to write `assert score > 0`. That feels like a test but it's
barely one — a bug that changes the score from 20 to 1 would pass right through.
Writing `assert score == 20` forces you to actually understand what the correct
answer should be, which is the real work of testing.

**2. Test names are documentation**

`test_calculate_task_score_basic` tells you nothing. 
`test_medium_priority_task_with_no_due_date_returns_score_of_20` tells you exactly
what is being tested and what to expect — no need to read the code. A failing test
with a descriptive name is a bug report that writes itself.

**3. Boundary conditions are where bugs live**

The `<= 2` and `<= 7` checks look simple but they're exactly where off-by-one bugs
hide. Testing `days=2` explicitly (expecting +15, not +10) would catch a `< 2` vs
`<= 2` typo immediately. Without boundary tests, that bug could ship.

**4. Unit tests and integration tests answer different questions**

Unit tests answer: *does this function do its one job correctly?*
Integration tests answer: *does the whole system produce the right real-world result?*
You need both. A unit test with mocked scores can confirm `sort_tasks_by_importance`
sorts correctly, but only an integration test confirms that an urgent overdue task
actually surfaces first in a real list.

**5. TDD changes how you think about code**

Writing the test before the feature (the assigned user boost) forced me to think
about the API first — what should the function signature look like? What does the
caller need to pass in? That thinking produced a cleaner, backward-compatible
`current_user=None` default that I might not have considered otherwise.

**6. Bug fix tests prevent regression**

Writing a test that *reproduces the bug* before fixing it gives you two things:
proof the bug existed, and a permanent guard that ensures it never comes back.
The `days_since_update` bug could easily creep back in a refactor — but now there
are five tests watching for it.

---

### Test Count Summary

| Part | Area | Tests Written |
|------|------|--------------|
| Part 2 — Ex 2.1 | Baseline & status | 5 |
| Part 2 — Ex 2.2 | Due date calculations | 8 |
| Part 3 — Ex 3.1 | Assigned user feature (TDD) | 5 |
| Part 3 — Ex 3.2 | Bug fix + regression guards | 5 |
| Part 4 — Ex 4.1 | Integration tests | 6 |
| **Total** | | **29 tests** |