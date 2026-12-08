# Python Arithmetic API

A RESTful API built with **Python and FastAPI** that provides basic arithmetic operations through structured HTTP endpoints.

## Features

- Addition
- Subtraction
- Multiplication
- Division
- Input validation using Pydantic
- Division-by-zero error handling
- API documentation with Swagger UI
- Automated unit and API testing using Pytest
- Isolated dependency management using a Python virtual environment

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Programming language |
| FastAPI | REST API framework |
| Pydantic | Request validation |
| Uvicorn | ASGI server |
| Pytest | Automated testing |
| HTTPX | API testing client |
| Git & GitHub | Version control |

## Project Structure

```text
python-arithmetic-api/
│
├── app/
│   ├── api/
│   │   └── routes/
│   │       └── calculator.py
│   ├── operations/
│   │   ├── addition/
│   │   ├── subtraction/
│   │   ├── multiplication/
│   │   └── division/
│   ├── schemas/
│   │   └── calculator.py
│   └── main.py
│
├── tests/
│   ├── test_addition.py
│   ├── test_subtraction.py
│   ├── test_multiplication.py
│   ├── test_division.py
│   └── test_api.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sankarasubhash/python-arithmetic-api.git
cd python-arithmetic-api
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Run the Application

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

### API Documentation

Swagger UI:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| GET | `/api/v1/operations` | List available operations |
| POST | `/api/v1/calculator/add` | Addition |
| POST | `/api/v1/calculator/subtract` | Subtraction |
| POST | `/api/v1/calculator/multiply` | Multiplication |
| POST | `/api/v1/calculator/divide` | Division |

## Example API Request

**Endpoint:**

`POST /api/v1/calculator/multiply`

**Request body:**

```json
{
    "num1": 20,
    "num2": 10
}
```

**Response:**

```json
{
    "operation": "multiplication",
    "num1": 20,
    "num2": 10,
    "result": 200
}
```

## Error Handling

The API handles invalid inputs and division by zero.

Example division-by-zero response:

```json
{
    "detail": "Division by zero is not allowed."
}
```

The API returns HTTP 400 for division by zero and HTTP 422 for invalid request data.

## Running Tests

Execute all automated tests:

```bash
python -m pytest -v
```

### Test Results

- 25 automated tests implemented
- Service-level unit tests
- API endpoint tests
- Input validation tests
- Error-handling tests

## Learning Objectives

This project demonstrates practical understanding of:

- Python modular programming
- REST API development
- FastAPI routing
- Pydantic validation
- Exception handling
- Unit testing and API testing
- Git branching and pull request workflows
- Virtual environment and dependency management

## Future Improvements

- Add structured logging
- Add API authentication
- Add database integration
- Add Docker support
- Add CI/CD pipeline using GitHub Actions

---

**Author:** Subhash

**Project:** Python Arithmetic API