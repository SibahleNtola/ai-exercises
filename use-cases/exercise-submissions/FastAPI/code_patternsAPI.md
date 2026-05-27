# FastAPI Code Patterns and Architecture Analysis

# Part 1 — Analyzing Complex Code

---

# 1. Repository Pattern

## What is the Repository Pattern?

The Repository Pattern creates a layer between:

* Business logic
* Database operations

Instead of directly writing SQL queries throughout the application, all database access is centralized into repository classes.

---

## Repository in This Code

```python
class Repository(Generic[T]):
    def __init__(self, model: Type[T]):
        self.model = model
```

This is a reusable base repository.

It contains common CRUD operations:

```python
async def get_by_id(self, db: AsyncSession, id: int)
async def list(self, db: AsyncSession, skip: int = 0, limit: int = 100)
```

The specialized repository:

```python
class UserRepository(Repository[User]):
```

inherits all generic functionality and adds user-specific methods:

```python
async def get_by_username(...)
```

---

## Why Structure Code This Way?

### Benefits

| Benefit                | Explanation                                |
| ---------------------- | ------------------------------------------ |
| Separation of concerns | Database logic is separated from API logic |
| Reusability            | Common CRUD methods are reused             |
| Easier testing         | Repositories can be mocked                 |
| Cleaner endpoints      | Routes stay focused on HTTP behavior       |
| Scalability            | Large projects remain organized            |

---

## Example Without Repository Pattern

Bad approach:

```python
@app.get("/users")
async def get_users():
    result = await db.execute(...)
```

Problem:

* SQL is scattered everywhere
* Harder to maintain
* Harder to test

---

## Example With Repository Pattern

Better approach:

```python
users = await user_repo.list(db)
```

The endpoint does not care how data is fetched.

That abstraction is the main advantage.

---

# 2. Understanding `Generic[T]`

---

## What Does This Mean?

```python
T = TypeVar('T', bound=Base)

class Repository(Generic[T]):
```

This allows one repository class to work with many models.

Examples:

```python
Repository[User]
Repository[Product]
Repository[Order]
```

Instead of writing:

```python
UserRepository
ProductRepository
OrderRepository
```

with duplicate CRUD code.

---

## Why Is This More Maintainable?

### Without Generics

You would repeat:

```python
get_by_id()
list()
delete()
update()
```

for every model.

---

### With Generics

You write shared logic once.

That reduces:

* duplication
* bugs
* maintenance effort

---

## Mental Model

Think of it like a template:

```python
Repository[T]
```

where `T` becomes:

* `User`
* `Product`
* `Invoice`
* etc.

---

# 3. Dependency Injection in FastAPI

---

# What is Dependency Injection?

Dependency Injection (DI) means:

> FastAPI automatically provides required objects/functions to your route handlers.

Instead of manually creating everything yourself.

---

# Dependency Layers in This Application

---

## Layer 1 — Database Dependency

```python
async def get_db():
```

Purpose:

* Creates database session
* Yields session
* Closes session safely

Usage:

```python
db: AsyncSession = Depends(get_db)
```

FastAPI automatically injects the session.

---

## Layer 2 — OAuth Token Dependency

```python
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
```

Purpose:

* Extract Bearer token from request header

Example:

```http
Authorization: Bearer <JWT>
```

---

## Layer 3 — Current User Dependency

```python
async def get_current_user(...)
```

Depends on:

* OAuth token
* Database session

Responsibilities:

* Decode JWT
* Validate token
* Fetch user from DB

---

## Layer 4 — Endpoint Dependencies

Example:

```python
async def read_users_me(
    current_user: User = Depends(get_current_user)
)
```

FastAPI automatically:

1. Reads token
2. Validates token
3. Loads user
4. Injects user into endpoint

---

# Full Dependency Chain

```text
Request
   ↓
OAuth2PasswordBearer
   ↓
get_current_user
   ↓
get_db
   ↓
Database Session
```

---

# Why DI Is Useful

| Benefit               | Explanation                     |
| --------------------- | ------------------------------- |
| Less boilerplate      | FastAPI handles object creation |
| Cleaner code          | Endpoints stay small            |
| Reusable dependencies | Shared auth/db logic            |
| Easier testing        | Dependencies can be overridden  |

---

# 4. Role-Based Access Control (RBAC)

---

# What Is Happening?

```python
@requires_role("admin")
```

This decorator protects admin endpoints.

---

# How It Works

---

## Step 1 — Decorator Factory

```python
def requires_role(role: str):
```

Returns a decorator configured for a role.

---

## Step 2 — Wrapper Function

```python
async def wrapper(...)
```

Intercepts endpoint execution.

---

## Step 3 — Inject Current User

```python
current_user: User = Depends(get_current_user)
```

Authenticated user is automatically injected.

---

## Step 4 — Authorization Check

```python
if role == "admin" and not current_user.is_superuser:
```

If user is not admin:

```python
raise HTTPException(
    status_code=403
)
```

---

# Authentication vs Authorization

| Concept        | Meaning          |
| -------------- | ---------------- |
| Authentication | Who are you?     |
| Authorization  | Are you allowed? |

---

# Why RBAC Matters

Prevents:

* unauthorized access
* privilege escalation
* exposure of sensitive operations

---

# Part 2 — Tracing Execution Flow

---

# Request Flow for `/admin/users/`

Endpoint:

```python
@app.get("/admin/users/")
```

---

# Step-by-Step Execution Flow

```text
Client Request
      ↓
FastAPI Router
      ↓
TimingMiddleware
      ↓
requires_role("admin")
      ↓
get_current_user()
      ↓
oauth2_scheme()
      ↓
Extract JWT Token
      ↓
get_db()
      ↓
Create DB Session
      ↓
Decode JWT
      ↓
Load User from Database
      ↓
Verify Admin Permissions
      ↓
Execute list_users()
      ↓
UserRepository.list()
      ↓
Database Query
      ↓
Return Users
      ↓
Serialize with UserSchema
      ↓
TimingMiddleware Adds Header
      ↓
Response Sent
```

---

# Authentication Flow

---

## 1. Client Sends Token

```http
Authorization: Bearer eyJhbGci...
```

---

## 2. `oauth2_scheme` Extracts Token

```python
token: str = Depends(oauth2_scheme)
```

---

## 3. JWT Decoding

```python
payload = jwt.decode(...)
```

Extracts:

```python
"sub": username
```

---

## 4. User Lookup

```python
user_repo.get_by_username(...)
```

Ensures user still exists.

---

## 5. Authorization Check

```python
current_user.is_superuser
```

Determines admin access.

---

# Sequence Diagram

```text
Client
  |
  | GET /admin/users/
  v
FastAPI
  |
  v
TimingMiddleware
  |
  v
requires_role("admin")
  |
  v
get_current_user
  |
  +--> oauth2_scheme
  |
  +--> get_db
  |
  +--> JWT decode
  |
  +--> UserRepository.get_by_username
  |
  v
list_users
  |
  v
UserRepository.list
  |
  v
Database
  |
  v
Response
```

---

# Part 3 — Simplifying Advanced Concepts

---

# 1. `asynccontextmanager` and Lifespan

---

## Code

```python
@asynccontextmanager
async def lifespan(app: FastAPI):
```

---

## What Problem Does It Solve?

Applications often need startup/shutdown tasks.

Examples:

* DB connections
* Redis connections
* cache warmup
* loading ML models

---

## Simplified Explanation

Think of it like:

```text
Application Starts
   ↓
Run setup code
   ↓
Application Runs
   ↓
Run cleanup code
```

---

## In This Example

Startup:

```python
print("Application startup")
```

Shutdown:

```python
print("Application shutdown")
```

---

# 2. TimingMiddleware

---

# What Middleware Does

Middleware sits between:

* incoming request
* outgoing response

It can:

* inspect requests
* modify responses
* log activity
* authenticate users

---

# TimingMiddleware Explained

```python
start_time = datetime.utcnow()
```

Records request start time.

---

```python
response = await call_next(request)
```

Passes request to endpoint.

---

```python
process_time = ...
```

Calculates duration.

---

```python
response.headers["X-Process-Time"]
```

Adds timing information to response headers.

---

# Example

Client receives:

```http
X-Process-Time: 12.45
```

Useful for:

* monitoring
* debugging
* performance optimization

---

# 3. JWT Authentication Simplified

---

# JWT Flow

---

## Step 1 — User Logs In

```python
POST /token
```

---

## Step 2 — Credentials Verified

```python
authenticate_user()
```

---

## Step 3 — JWT Created

```python
create_access_token()
```

Token contains:

```json
{
  "sub": "username",
  "exp": "expiration"
}
```

---

## Step 4 — Client Stores Token

Usually:

* local storage
* cookies
* mobile secure storage

---

## Step 5 — Client Sends Token on Requests

```http
Authorization: Bearer <token>
```

---

## Step 6 — Server Validates Token

```python
jwt.decode(...)
```

If valid:

* request continues

If invalid:

* return 401 Unauthorized

---

# Simple Analogy

JWT is like a temporary digital ID card:

* signed by the server
* trusted until expiration

---

# Part 4 — Implementing a Logging System

---

# Goal

Track:

* user logins
* admin actions

using the same architecture patterns.

---

# Proposed Architecture

```text
Model
  ↓
Repository
  ↓
Service
  ↓
Endpoint / Middleware
```

---

# Step 1 — Create AuditLog Model

```python
class AuditLog(Base):
    __tablename__ = "audit_logs"

    id: int
    user_id: int
    action: str
    timestamp: datetime
```

---

# Step 2 — Create Repository

```python
class AuditLogRepository(Repository[AuditLog]):

    async def create_log(
        self,
        db: AsyncSession,
        user_id: int,
        action: str
    ):
        log = AuditLog(
            user_id=user_id,
            action=action,
            timestamp=datetime.utcnow()
        )

        db.add(log)
        await db.commit()
```

---

# Step 3 — Create Service Layer

```python
class AuditLogService:

    def __init__(self, repository):
        self.repository = repository

    async def log_action(
        self,
        db,
        user_id,
        action
    ):
        await self.repository.create_log(
            db,
            user_id,
            action
        )
```

---

# Step 4 — Add Logging to Login Endpoint

```python
await audit_service.log_action(
    db,
    user.id,
    "User login"
)
```

---

# Step 5 — Add Logging to Admin Endpoint

```python
await audit_service.log_action(
    db,
    current_user.id,
    "Viewed user list"
)
```

---

# Why This Matches Existing Architecture

| Existing Pattern       | Logging Feature          |
| ---------------------- | ------------------------ |
| Repository pattern     | `AuditLogRepository`     |
| Service layer          | `AuditLogService`        |
| Dependency injection   | Inject DB session        |
| Async architecture     | Async DB operations      |
| Separation of concerns | Logging isolated cleanly |

---

# Reflection Answers

---

# 1. How does implementing this feature help understand the architecture?

Adding the logging system forces you to work through:

* repositories
* services
* dependencies
* async DB operations
* endpoint integration

This creates practical understanding instead of theoretical understanding.

---

# 2. Which design patterns were most useful?

Most useful patterns:

* Repository Pattern
* Dependency Injection
* Service Layer Pattern

These patterns keep the application modular and scalable.

---

# 3. How would you explain Repository Pattern and Dependency Injection to a colleague?

## Repository Pattern

A repository is a dedicated layer responsible for database access.
It prevents database logic from being scattered throughout the application.

---

## Dependency Injection

Dependency Injection means the framework automatically provides required objects (database sessions, authenticated users, etc.) to functions instead of developers creating them manually.

---

# 4. How did tracing execution flow help?

Tracing execution flow revealed:

* where authentication occurs
* where authorization occurs
* where middleware executes
* where database access happens

This makes it easier to determine:

* where to add features
* where bugs originate
* how requests move through the system

---

# Conclusion

This FastAPI application demonstrates several enterprise-grade backend architecture patterns commonly used in production systems.

Key takeaways:

* Repository pattern improves maintainability and reuse
* Dependency injection simplifies resource management
* Middleware centralizes cross-cutting concerns
* JWT authentication enables stateless security
* RBAC protects sensitive endpoints
* Async patterns improve scalability

Understanding how these pieces interact is essential for extending and maintaining modern FastAPI applications.
