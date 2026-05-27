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