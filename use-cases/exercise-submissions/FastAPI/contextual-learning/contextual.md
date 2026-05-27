# Exercise: Contextual Learning with FastAPI
---

# Part 1: Framework Comparison

## Comparing FastAPI and Flask

| Concept       | Flask                        | FastAPI                                |
| ------------- | ---------------------------- | -------------------------------------- |
| Routing       | `@app.route()` decorators    | `@app.get()`, `@app.post()` decorators |
| Validation    | Manual or external libraries | Automatic with Pydantic                |
| Documentation | Manual setup required        | Automatic Swagger/OpenAPI docs         |
| Async Support | Limited support              | Built-in async-first design            |
| Type Hints    | Optional                     | Core part of framework                 |
| Performance   | Good                         | Higher performance with ASGI           |

---

## FastAPI Dependency Injection vs Django Middleware

| Django Middleware           | FastAPI Dependency Injection    |
| --------------------------- | ------------------------------- |
| Runs globally on requests   | Injected only where needed      |
| Request/response processing | Dependency-based reusable logic |
| Centralized processing      | Modular and route-specific      |
| Often class-based           | Function-based                  |

### Key Difference

Django middleware affects the entire request lifecycle, while FastAPI dependencies are more targeted and reusable.

---

## Flask Blueprint Equivalent in FastAPI

| Flask     | FastAPI   |
| --------- | --------- |
| Blueprint | APIRouter |

### Example

### Flask Blueprint

```python
from flask import Blueprint

users = Blueprint("users", __name__)
```

### FastAPI Router

```python
from fastapi import APIRouter

router = APIRouter(prefix="/users")
```

---

## Validation Comparison

| Django Forms              | FastAPI Pydantic          |
| ------------------------- | ------------------------- |
| Form-based validation     | Data-model validation     |
| Mostly HTML form focused  | API-focused               |
| Manual serialization      | Automatic serialization   |
| Separate validation logic | Validation tied to models |

---

# Personal Translation Table

| Familiar Framework Concept | FastAPI Equivalent         |
| -------------------------- | -------------------------- |
| Flask Blueprint            | APIRouter                  |
| Django Middleware          | Dependencies               |
| Django Serializer          | Pydantic Model             |
| Flask Request Object       | Typed Request Parameters   |
| Django URL Patterns        | Decorator-based Routes     |
| Flask Extensions           | Dependencies and Utilities |

---

# Part 2: Understanding FastAPI Design Choices

## Why FastAPI Uses Pydantic

FastAPI uses Pydantic because:

* it already provides strong validation features,
* supports Python type hints,
* reduces duplicated validation logic,
* automatically generates schemas.

This allows FastAPI to focus on API functionality rather than building a separate validation system from scratch.

---

## Automatic Documentation Problem Solved

In older frameworks:

* documentation often became outdated,
* API specifications had to be written manually,
* keeping docs synchronized was difficult.

FastAPI solves this by generating documentation automatically from:

* routes,
* type hints,
* Pydantic models.

This improves consistency and developer productivity.

---

## Why FastAPI Uses Type Hints Extensively

Advantages:

1. Better readability
2. Automatic validation
3. IDE autocomplete support
4. Automatic schema generation
5. Reduced runtime bugs

Example:

```python
async def get_user(user_id: int):
```

The framework already knows `user_id` must be an integer.

---

## Why FastAPI Is Async-First

FastAPI was designed for modern web workloads where:

* APIs handle many simultaneous requests,
* waiting on databases or APIs should not block the server.

Async support improves scalability and performance.

Flask was originally synchronous, while FastAPI was built around asynchronous execution from the beginning.

---

# FastAPI Design Philosophy Summary

FastAPI emphasizes:

* modern Python practices,
* strong typing,
* developer productivity,
* automatic validation,
* scalability,
* clean architecture.

Applications should therefore be:

* modular,
* strongly typed,
* dependency-driven,
* async-friendly.

---

# Part 3: Applied Contextual Learning

# JWT Authentication in FastAPI

## Project Goal

Build a FastAPI application with:

* JWT authentication,
* login endpoint,
* protected routes,
* token verification.

---

# JWT Authentication Project

## main.py

```python
from datetime import datetime, timedelta
from typing import Optional

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel

# Security configuration
SECRET_KEY = "my-secret-key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Fake database
fake_users_db = {
    "johndoe": {
        "username": "johndoe",
        "email": "johndoe@example.com",
        "hashed_password": "$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW",
        "disabled": False,
    }
}

# Models
class Token(BaseModel):
    access_token: str
    token_type: str


class User(BaseModel):
    username: str
    email: Optional[str] = None
    disabled: Optional[bool] = None


class UserInDB(User):
    hashed_password: str


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

app = FastAPI(title="JWT Authentication Example")


def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)


def get_user(db, username: str):
    if username in db:
        return UserInDB(**db[username])

    return None


def authenticate_user(db, username: str, password: str):

    user = get_user(db, username)

    if not user:
        return False

    if not verify_password(password, user.hashed_password):
        return False

    return user


def create_access_token(data: dict):

    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire})

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


async def get_current_user(
    token: str = Depends(oauth2_scheme)
):

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid credentials"
    )

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        username = payload.get("sub")

        if username is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user = get_user(fake_users_db, username)

    if user is None:
        raise credentials_exception

    return user


@app.post("/token", response_model=Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends()
):

    user = authenticate_user(
        fake_users_db,
        form_data.username,
        form_data.password
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password"
        )

    access_token = create_access_token(
        data={"sub": user.username}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@app.get("/users/me")
async def read_users_me(
    current_user: User = Depends(get_current_user)
):
    return current_user
```

---

# Installing Dependencies

```bash
pip install fastapi uvicorn python-jose[cryptography] passlib[bcrypt]
```

---

# Running the Application

```bash
uvicorn main:app --reload
```

---

# Authentication Workflow

1. User logs in at `/token`
2. Server validates credentials
3. JWT token is generated
4. Client stores token
5. Protected endpoints require Bearer token

---

# Reflection Questions

## How does FastAPI authentication compare to Flask or Django?

FastAPI authentication feels more modular because dependencies can be attached directly to routes.

Django often centralizes authentication through middleware, while FastAPI keeps authentication logic more explicit.

---

## Advantages of Dependency Injection

1. Reusable authentication logic
2. Cleaner route handlers
3. Easier testing
4. Better separation of concerns

---

## How Type Hinting Improves Security Code

Type hints:

* clarify expected data,
* improve readability,
* reduce validation mistakes,
* improve editor support.

---

## Patterns Recognized from Other Frameworks

| Familiar Pattern              | FastAPI Equivalent       |
| ----------------------------- | ------------------------ |
| Django authentication backend | Dependency functions     |
| Flask login decorators        | Depends() authentication |
| Middleware authorization      | Route dependencies       |
| Serializers                   | Pydantic models          |

---

# Part 4: Mental Model Translation Exercise

# Mental Model Comparison

| Traditional Framework Concept | FastAPI Equivalent    |
| ----------------------------- | --------------------- |
| Django Views                  | Route Functions       |
| Flask Routes                  | Route Decorators      |
| Django Middleware             | Dependencies          |
| Django Serializers            | Pydantic Models       |
| Flask Blueprints              | APIRouter             |
| Request Validators            | Type Hints + Pydantic |
| WSGI Apps                     | ASGI Apps             |

---

# Updated FastAPI Mental Model

## Traditional Framework Thinking

* Request enters middleware
* View handles logic
* Serializer validates data
* Response returned

## FastAPI Thinking

* Typed request enters route
* Dependencies provide reusable functionality
* Pydantic validates automatically
* Async functions handle scalable operations
* OpenAPI documentation generated automatically

---

# Key Learnings

1. FastAPI is heavily centered around Python typing and validation.
2. Dependency injection replaces many middleware-style patterns.
3. Async-first architecture changes how applications are structured.
4. Pydantic significantly simplifies API validation.
5. Automatic documentation improves developer productivity.

---

# Final Reflection

## Most Valuable Insight

Understanding how FastAPI combines:

* routing,
* validation,
* documentation,
* and dependency injection
  into a single clean workflow.

---

## Biggest Difference from Older Frameworks

The extensive use of:

* type hints,
* async functions,
* dependency injection.

---

