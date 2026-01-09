# FastAPI GitHub Bridge API

A robust REST API built with **FastAPI** and **PostgreSQL**, acting as a bridge between a local database and the **GitHub API**. This service implements full **CRUD operations** and demonstrates **strict validation, external API integration, and proper HTTP status handling**.

---

## Table of Contents

1. [Features](#features)  
2. [Tech Stack](#tech-stack)  
3. [Requirements](#requirements)  
4. [Project Structure](#project-structure)  
5. [Setup & Installation](#setup--installation)  
6. [Environment Variables](#environment-variables)  
7. [API Endpoints](#api-endpoints)  
8. [Testing](#testing)  
9. [Notes](#notes)  

---

## Features

- Full **CRUD operations** on GitHub repositories:
  - `POST /repos/` – Create a repo entry after fetching from GitHub
  - `GET /repos/{id}` – Read a repo from the database
  - `PUT /repos/{id}` – Update a repo
  - `DELETE /repos/{id}` – Delete a repo
- **External API Integration:** Fetches GitHub repo details before saving
- **Strict Validation:** All requests and responses use **Pydantic models**
- **Database:** PostgreSQL backend for persistent state
- Proper **HTTP status codes** for all responses
- **Async operations** for improved performance

---

## Tech Stack

- **Language:** Python 3.10+  
- **Framework:** FastAPI  
- **Database:** PostgreSQL (via SQLAlchemy / SQLModel)  
- **Validation:** Pydantic  
- **External API:** GitHub REST API  
- **Testing:** Pytest + HTTPX  

---

## Requirements

- Python 3.10+  
- PostgreSQL  
- GitHub Personal Access Token (optional but recommended)  

Install dependencies:

```bash
pip install fastapi uvicorn sqlmodel psycopg2-binary python-dotenv httpx pytest
```

---

## Project Structure

```
fastapi_postgres_service/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database/
│   │   ├── db.py
│   │   └── models.py
│   ├── schemas/
│   │   └── repo.py
│   ├── services/
│   │   └── github_service.py
│   └── routers/
│       └── repo.py
├── tests/
│   └── test_repo.py
├── .env
├── requirements.txt
└── README.md
```

---

## Setup & Installation

1. Clone the repo:

```bash
git clone https://github.com/yourusername/fastapi_postgres_service.git
cd fastapi_postgres_service
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create PostgreSQL database:

```sql
CREATE DATABASE fastapi_github;
```

5. Create a `.env` file:

```
DATABASE_URL=postgresql+psycopg2://user:password@localhost:5432/fastapi_github
GITHUB_TOKEN=your_github_token_here
```

6. Run the server:

```bash
uvicorn app.main:app --reload
```

---

## Environment Variables

| Variable       | Description                       |
|----------------|-----------------------------------|
| `DATABASE_URL` | PostgreSQL connection string      |
| `GITHUB_TOKEN` | GitHub API token for authentication |

---

## API Endpoints

| Method | Endpoint          | Description                                               | Status Codes       |
|--------|-----------------|-----------------------------------------------------------|------------------|
| POST   | `/repos/`        | Fetch repo from GitHub & save to DB                       | 201 Created / 404 Not Found |
| GET    | `/repos/{id}`    | Retrieve a repo from DB                                   | 200 OK / 404 Not Found |
| PUT    | `/repos/{id}`    | Update a repo’s description, stars, or forks             | 200 OK / 404 Not Found |
| DELETE | `/repos/{id}`    | Delete a repo from DB                                     | 204 No Content / 404 Not Found |

**Example POST request body:**

```json
{
  "owner": "octocat",
  "name": "Hello-World"
}
```

**Example GET response:**

```json
{
  "id": 1,
  "owner": "octocat",
  "name": "Hello-World",
  "description": "My first repository on GitHub!",
  "stars": 1500,
  "forks": 200
}
```

---

## Testing

Run tests using **pytest**:

```bash
pytest tests/
```

Tests include:

- API endpoint validation
- CRUD operations
- External API integration

---

## Notes

- All endpoints interact with **PostgreSQL** to ensure state is maintained
- Strict **Pydantic validation** prevents invalid requests
- Handles **external API errors** gracefully (e.g., repo not found)
- Designed for **async operations** with `httpx` for efficiency
- Fully ready for **deployment** on any platform (Docker, Heroku, AWS, etc.)

