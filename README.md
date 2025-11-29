# Memorix

Memorix is a modern learning platform designed to optimize knowledge retention using spaced repetition and granular learning units. It allows instructors to create courses composed of multi-functional "Units" (flashcards/micro-lessons) and manages the student's learning schedule to maximize retention.

## Tech Stack

- **Backend**: Python 3.11+, FastAPI
- **Database**: PostgreSQL (Production), SQLite (Local Dev)
- **ORM**: SQLAlchemy (Async) + Alembic
- **Task Queue**: Celery + Redis (Planned)

## Local Development Setup

### Prerequisites

- Python 3.11+
- pip

### Installation

1.  **Clone the repository** (if applicable)

2.  **Create and activate a virtual environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r backend/requirements.txt
    pip install aiosqlite # Required for local SQLite support
    ```

4.  **Environment Configuration**:
    The project comes with a default `.env` file in `backend/.env` configured for local SQLite development.
    
    ```bash
    # backend/.env content for local dev:
    PROJECT_NAME=Memorix
    DATABASE_URL=sqlite+aiosqlite:///./memorix.db
    ```

5.  **Apply Database Migrations**:
    ```bash
    cd backend
    alembic upgrade head
    ```

6.  **Run the Server**:
    ```bash
    # From the root directory (make sure venv is active)
    uvicorn backend.app.main:app --reload
    ```
    
    The API will be available at `http://localhost:8000`.
    Interactive API docs: `http://localhost:8000/docs`.

### Docker Setup (Optional)

If you prefer to run the entire stack (Backend + Postgres + Redis) using Docker:

1.  **Ensure Docker Desktop is running**.

2.  **Build and Run**:
    ```bash
    docker-compose up --build
    ```

3.  **Access the API**:
    The API will be available at `http://localhost:8000`.
    
    *Note: The Docker setup uses PostgreSQL by default, as defined in `docker-compose.yml`.*

## Project Structure

- `backend/app`: Main application code
    - `api/`: API endpoints
    - `core/`: Configuration and security
    - `db/`: Database session and base models
    - `models/`: SQLAlchemy database models
    - `schemas/`: Pydantic schemas (to be added)
    - `services/`: Business logic (to be added)
- `backend/alembic`: Database migration scripts
