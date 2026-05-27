# Exercise: Getting Started with FastAPI

---

# Part 1: Understanding FastAPI Fundamentals

## What is FastAPI?

FastAPI is a modern Python web framework used to build APIs quickly and efficiently. It focuses on:

* High performance
* Easy API development
* Automatic validation
* Automatic API documentation
* Clean and readable code

FastAPI uses Python type hints heavily, which allows it to automatically validate request data and generate API documentation.

---

## Comparison Between FastAPI, Flask, and Django

| Framework | Purpose                      | Advantages                        | Disadvantages                        |
| --------- | ---------------------------- | --------------------------------- | ------------------------------------ |
| FastAPI   | Building APIs                | Fast, automatic docs, validation  | Smaller ecosystem compared to Django |
| Flask     | Lightweight web applications | Flexible and simple               | Requires more manual setup           |
| Django    | Full-stack web development   | Built-in features and admin panel | More heavyweight                     |

---

## Core FastAPI Concepts

| Concept         | Description                             |
| --------------- | --------------------------------------- |
| Route           | API endpoint URL                        |
| Path Parameter  | Dynamic value inside a URL              |
| Query Parameter | Optional value in the URL               |
| Pydantic Model  | Data validation model                   |
| Request Body    | Data sent to the API                    |
| Response Model  | Structured API response                 |
| Async Function  | Non-blocking function using async/await |

---

## Advantages of FastAPI

1. Automatic API documentation
2. Built-in request validation
3. Fast performance
4. Uses modern Python features
5. Easy to learn and maintain

---

# Part 2: Creating My First FastAPI Application

## Basic Hello World API

### main.py

```python
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI(
    title="My First FastAPI App",
    description="Simple FastAPI example",
    version="0.1.0"
)

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Hello World from FastAPI!"}


# Path parameter example
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {
        "item_id": item_id,
        "message": f"You requested item {item_id}"
    }


# Query parameter example
@app.get("/search/")
async def search_items(
    q: str = None,
    skip: int = 0,
    limit: int = 10
):
    return {
        "query": q,
        "skip": skip,
        "limit": limit
    }
```

---

## Installing Dependencies

```bash
pip install fastapi uvicorn
```

---

## Running the Application

```bash
uvicorn main:app --reload
```

---

## Testing the API

| Endpoint                                                                   | Purpose                   |
| -------------------------------------------------------------------------- | ------------------------- |
| [http://127.0.0.1:8000/](http://127.0.0.1:8000/)                           | Root endpoint             |
| [http://127.0.0.1:8000/items/1](http://127.0.0.1:8000/items/1)             | Get item by ID            |
| [http://127.0.0.1:8000/search?q=test](http://127.0.0.1:8000/search?q=test) | Search example            |
| [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)                   | Swagger API documentation |

---

# Part 3: Enhancing the API

## Improved Project Structure

```text
my_fastapi_app/
│
├── app/
│   ├── main.py
│   ├── models/
│   │   └── item.py
│   ├── routes/
│   │   └── items.py
│   └── utils/
│       └── exceptions.py
│
└── requirements.txt
```

---

## Understanding Pydantic

Pydantic is a Python library used for data validation.

It helps FastAPI:

* Validate incoming request data
* Enforce data types
* Automatically generate schemas
* Reduce manual validation code

### Example Pydantic Model

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
```

---

## Example Validation Model

### models/item.py

```python
from pydantic import BaseModel, Field
from typing import Optional

class Item(BaseModel):
    name: str = Field(..., min_length=1)
    description: Optional[str] = None
    price: float = Field(..., gt=0)
```

---

## Example Error Handling

```python
from fastapi import HTTPException

if item_id not in fake_db:
    raise HTTPException(
        status_code=404,
        detail="Item not found"
    )
```

---

# Part 4: FastAPI To-Do List Challenge

## Project Objective

Create a FastAPI application that can:

* Create to-do items
* List to-do items
* Filter completed tasks
* Mark tasks as completed
* Delete tasks

---

# Final To-Do API Project

## Project Structure

```text
todo_api/
│
├── app/
│   ├── main.py
│   ├── models.py
│   └── routes.py
│
└── requirements.txt
```

---

## models.py

```python
from pydantic import BaseModel
from datetime import date
from typing import Optional


class TodoCreate(BaseModel):
    title: str
    description: Optional[str] = None
    due_date: date


class TodoResponse(TodoCreate):
    id: int
    completed: bool
```

---

## routes.py

```python
from fastapi import APIRouter, HTTPException
from typing import List, Optional

from .models import TodoCreate, TodoResponse

router = APIRouter(prefix="/todos", tags=["todos"])

todos = {}
counter = 0


@router.post("/", response_model=TodoResponse)
async def create_todo(todo: TodoCreate):
    global counter

    counter += 1

    new_todo = {
        "id": counter,
        "title": todo.title,
        "description": todo.description,
        "due_date": todo.due_date,
        "completed": False
    }

    todos[counter] = new_todo

    return new_todo


@router.get("/", response_model=List[TodoResponse])
async def list_todos(completed: Optional[bool] = None):

    items = list(todos.values())

    if completed is not None:
        items = [
            item for item in items
            if item["completed"] == completed
        ]

    return items


@router.put("/{todo_id}/complete")
async def complete_todo(todo_id: int):

    if todo_id not in todos:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    todos[todo_id]["completed"] = True

    return todos[todo_id]


@router.delete("/{todo_id}")
async def delete_todo(todo_id: int):

    if todo_id not in todos:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    deleted = todos.pop(todo_id)

    return {
        "message": "Todo deleted",
        "todo": deleted
    }
```

---

## main.py

```python
from fastapi import FastAPI

from .routes import router

app = FastAPI(
    title="Todo API",
    description="Simple FastAPI todo application",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to the Todo API"
    }
```

---

# Running the Final Project

## Install Dependencies

```bash
pip install fastapi uvicorn
```

---

## Run the Server

```bash
uvicorn app.main:app --reload
```

---

# API Endpoints

| Action        | Method | URL                    |
| ------------- | ------ | ---------------------- |
| Create Todo   | POST   | /todos/                |
| List Todos    | GET    | /todos/                |
| Filter Todos  | GET    | /todos/?completed=true |
| Complete Todo | PUT    | /todos/1/complete      |
| Delete Todo   | DELETE | /todos/1               |

---

# Key Learnings

1. FastAPI uses Python type hints for validation and documentation.
2. Pydantic models simplify request validation and data handling.
3. FastAPI automatically generates interactive API documentation.
4. Proper project structure improves maintainability.
5. Async endpoints improve performance and scalability.

---

# Reflection

## What I Found Most Useful

The most useful part was learning how FastAPI automatically handles validation and documentation with very little code.

---

## Challenges Faced

Understanding asynchronous programming and API request handling was initially difficult.

---

## What Surprised Me

I was surprised by how much functionality FastAPI provides automatically compared to other frameworks.

---

## Areas for Further Learning

* Database integration using SQLAlchemy
* Authentication and authorization
* JWT token handling
* Dependency injection
* Testing FastAPI applications
* Deploying FastAPI applications
