from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from app.routers import example

# Create FastAPI app instance
app = FastAPI(
    title="Finance Buddy API",
    description="Backend API for Finance Buddy application",
    version="1.0.0"
)

# Add CORS middleware to allow requests from Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # Next.js default ports
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(example.router)

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Finance Buddy API is running!", "status": "healthy"}

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "finance-buddy-api"}

# Example API endpoint that can be extended later
@app.get("/api/v1/status")
async def api_status():
    return {
        "api_version": "1.0.0",
        "status": "operational",
        "endpoints": [
            "/",
            "/health",
            "/api/v1/status"
        ]
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)