def parse_task_from_text(text):
    """
    Convert a free-form task input string into a structured Task object.

    The parser extracts metadata embedded in plain text using lightweight
    inline markers while preserving the remaining text as the task title.

    Supported markers:
        @tag
            Adds a tag to the task.

        !1 / !2 / !3 / !4
            Sets numeric priority:
                1 = LOW
                2 = MEDIUM
                3 = HIGH
                4 = URGENT

        !low / !medium / !high / !urgent
            Sets priority by name.

        #today
        #tomorrow
        #next_week
        #monday ... #friday
        #YYYY-MM-DD
            Sets the task due date.

    High-Level Behavior
    -------------------
    The function allows users to create structured tasks from a single
    natural-style text input instead of manually populating separate fields.

    Example:
        "Finish report @work !urgent #friday"

    becomes:
        - title = "Finish report"
        - tags = ["work"]
        - priority = URGENT
        - due_date = next Friday

    Parameters
    ----------
    text : str
        Free-form task description containing optional metadata markers.

    Returns
    -------
    Task
        A Task object populated with:
            - cleaned title
            - parsed priority
            - parsed due date
            - extracted tags

    Raises
    ------
    TypeError
        Raised if `text` is not compatible with regex operations.

    AttributeError
        Raised if the Task model lacks expected attributes.

    Notes
    -----
    - Only the first detected priority token is used.
    - The first valid parsed date token becomes the due date.
    - Invalid date tokens are ignored silently.
    - Metadata markers are removed from the title.
    - Weekday references always return the next occurrence.
    - Current regex patterns do not support hyphenated tags or ISO dates
      correctly because they rely on `\\w+`.

    Edge Cases
    ----------
    Multiple priorities:
        "Task !low !urgent"
        -> only the first value is applied.

    Invalid date tokens:
        "Fix issue #someday"
        -> token removed even though parsing fails.

    Regex limitations:
        "#2026-05-25"
        -> not parsed correctly using current implementation.

    Examples
    --------
    >>> task = parse_task_from_text(
    ...     "Buy milk @shopping !2 #tomorrow"
    ... )

    >>> task.title
    'Buy milk'

    >>> task.tags
    ['shopping']

    >>> task.priority
    TaskPriority.MEDIUM

    >>> task.due_date
    datetime(...)

    Suggested Maintenance Improvements
    ----------------------------------
    - Replace `\\w+` regex usage with support for hyphenated tokens.
    - Consider tokenizing once instead of repeated regex passes.
    - Preserve invalid metadata tokens in the title.
    - Add support for time parsing and escaped literals.
    """