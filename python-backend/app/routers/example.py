from fastapi import APIRouter

# Create a router for example endpoints
router = APIRouter(prefix="/api/v1/example", tags=["example"])

@router.get("/")
async def get_examples():
    """Example GET endpoint - replace with your actual logic"""
    return {"message": "This is an example endpoint", "data": []}

@router.post("/")
async def create_example():
    """Example POST endpoint - replace with your actual logic"""
    return {"message": "Example created successfully", "id": 1}

@router.get("/{item_id}")
async def get_example(item_id: int):
    """Example GET endpoint with path parameter"""
    return {"message": f"Retrieved example with ID {item_id}", "id": item_id}