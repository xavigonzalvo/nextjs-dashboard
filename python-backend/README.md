# Finance Buddy Python Backend

A FastAPI-based backend server for the Finance Buddy application.

## Setup

1. **Navigate to the python-backend directory:**

   ```bash
   cd python-backend
   ```

2. **Create and activate a virtual environment:**

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Server

1. **Development mode:**

   ```bash
   python main.py
   ```

   Or using uvicorn directly:

   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **The server will be available at:**
   - Main API: http://localhost:8000
   - Interactive API docs: http://localhost:8000/docs
   - Alternative API docs: http://localhost:8000/redoc

## API Endpoints

### Core Endpoints

- `GET /` - Root endpoint with welcome message
- `GET /health` - Health check endpoint
- `GET /api/v1/status` - API status information

### Example Endpoints (for reference)

- `GET /api/v1/example/` - Get all examples
- `POST /api/v1/example/` - Create a new example
- `GET /api/v1/example/{item_id}` - Get specific example by ID

## Project Structure

```
python-backend/
├── main.py              # FastAPI application entry point
├── requirements.txt     # Python dependencies
├── app/
│   ├── __init__.py
│   ├── config.py        # Application configuration
│   └── routers/         # API route modules
│       ├── __init__.py
│       └── example.py   # Example router (replace with actual routes)
```

## Adding New Routes

1. Create a new router file in `app/routers/`
2. Import and include the router in `main.py`
3. Follow the pattern shown in `app/routers/example.py`

Example:

```python
# In app/routers/your_new_route.py
from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/your-route", tags=["your-tag"])

@router.get("/")
async def your_endpoint():
    return {"message": "Your response"}

# In main.py
from app.routers import your_new_route
app.include_router(your_new_route.router)
```

## Docker Setup

### Building and Running with Docker

1. **Build the Docker image:**

   ```bash
   docker build -t finance-buddy-api .
   ```

2. **Run the container:**

   ```bash
   docker run -d -p 8000:8000 --name finance-buddy-backend finance-buddy-api
   ```

3. **Or use Docker Compose for easier management:**

   ```bash
   docker-compose up -d
   ```

4. **Stop the container:**
   ```bash
   docker-compose down
   # or
   docker stop finance-buddy-backend && docker rm finance-buddy-backend
   ```

### Docker Features

- **Health checks**: Container includes health monitoring via `/health` endpoint
- **Non-root user**: Runs as `appuser` for security
- **Optimized builds**: Uses `.dockerignore` to exclude unnecessary files
- **Multi-stage ready**: Base image optimized for production

### Development with Docker

For development with auto-reload, mount your source code:

```bash
docker run -d -p 8000:8000 -v $(pwd):/app finance-buddy-api uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Or use the provided docker-compose.yml which includes volume mounting.

## CORS Configuration

The server is configured to accept requests from:

- http://localhost:3000 (Next.js default)
- http://127.0.0.1:3000

Modify the `allow_origins` list in `main.py` to add additional allowed origins.
