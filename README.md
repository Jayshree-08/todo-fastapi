# To-Do REST API

A simple To-Do REST API built using FastAPI and SQLite.

## Technologies Used
- Python
- FastAPI
- SQLite
- Pydantic

## Features
- Create a task
- View all tasks
- Update a task
- Delete a task
- Store tasks permanently using SQLite
- Validate API requests and responses

## How to Run

1. Clone the repository.
2. Create a virtual environment:

   python -m venv venv

3. Activate it:

   .\venv\Scripts\Activate.ps1

4. Install dependencies:

   pip install fastapi uvicorn

5. Start the server:

   uvicorn main:app --reload

6. Open the API documentation:

   http://127.0.0.1:8000/docs