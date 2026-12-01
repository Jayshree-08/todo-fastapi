# To-Do API

A simple To-Do application backend built using Python and FastAPI.

## Features

- Create tasks
- View all tasks
- Update task titles
- Mark tasks as completed or pending
- Delete tasks
- SQLite database for persistent storage
- Input validation using Pydantic
- Error handling for non-existent tasks
- Automated API testing using Pytest

## Technologies Used

- Python
- FastAPI
- SQLite
- Pydantic
- Uvicorn
- Pytest

## Project Structure

```text
todo/
├── main.py
├── routes.py
├── models.py
├── database.py
├── tests/
│   └── test_main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

1. Clone the repository.
2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate it:

```bash
# Windows
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Start the server:

```bash
uvicorn main:app --reload
```

6. Open Swagger documentation:

http://127.0.0.1:8000/docs

## Run Tests

```bash
python -m pytest
```

## Author

Jayshree