from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Welcomeeee"}

def test_create_task():
    response = client.post(
        "/tasks",
        json={"title": "Testing task"}
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Testing task"
    assert "id" in data

    # Delete the test task so it doesn't remain in your database
    client.delete(f"/tasks/{data['id']}")

def test_get_tasks():
    # First, create a task
    create_response = client.post(
        "/tasks",
        json={"title": "GET testing task"}
    )

    task_id = create_response.json()["id"]

    # Now, fetch all tasks
    response = client.get("/tasks")

    assert response.status_code == 200

    tasks = response.json()

    # Check whether our task exists in the returned list
    assert any(task["id"] == task_id for task in tasks)

    # Clean up
    client.delete(f"/tasks/{task_id}")
def test_update_task():
    # Create a task
    create_response = client.post(
        "/tasks",
        json={"title": "Old title"}
    )

    task_id = create_response.json()["id"]

    # Update the task
    response = client.put(
        f"/tasks/{task_id}",
        json={"title": "Updated title"}
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Task updated successfully"

    # Clean up
    client.delete(f"/tasks/{task_id}")

def test_delete_task():
    # Create a task
    create_response = client.post(
        "/tasks",
        json={"title": "Task to delete"}
    )

    task_id = create_response.json()["id"]

    # Delete the task
    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "Task deleted successfully"

    # Verify that the task no longer exists
    get_response = client.get("/tasks")
    tasks = get_response.json()

    assert not any(task["id"] == task_id for task in tasks)

def test_update_nonexistent_task():

    response = client.put(
        "/tasks/999999",
        json={"title": "New title"}
    )

    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}

def test_create_task_without_title():

    response = client.post(
        "/tasks",
        json={}
    )

    assert response.status_code == 422


from fastapi import APIRouter, HTTPException
from database import get_connection
from models import Task, TaskResponse, MessageResponse

router = APIRouter()


# CREATE TASK
@router.post("/tasks", status_code=201, response_model=TaskResponse)
def create_task(task: Task):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks (title, completed) VALUES (?, ?)",
        (task.title, task.completed)
    )

    conn.commit()

    new_id = cursor.lastrowid

    conn.close()

    return {
        "id": new_id,
        "title": task.title,
        "completed": task.completed
    }


# GET ALL TASKS
@router.get("/tasks", response_model=list[TaskResponse])
def get_tasks():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")

    tasks = cursor.fetchall()

    result = [dict(task) for task in tasks]

    conn.close()

    return result


# UPDATE TASK
@router.put("/tasks/{task_id}", response_model=MessageResponse)
def update_task(task_id: int, updated_task: Task):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET title = ?, completed = ? WHERE id = ?",
        (updated_task.title, updated_task.completed, task_id)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    conn.close()

    return {"message": "Task updated successfully"}


# DELETE TASK
@router.delete("/tasks/{task_id}", response_model=MessageResponse)
def delete_task(task_id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()

    deleted = cursor.rowcount

    conn.close()

    if deleted == 0:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {"message": "Task deleted successfully"}

def test_create_completed_task():

    response = client.post(
        "/tasks",
        json={
            "title": "Completed task",
            "completed": True
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Completed task"
    assert data["completed"] == True

    client.delete(f"/tasks/{data['id']}")

def test_update_task_completion():

    create_response = client.post(
        "/tasks",
        json={"title": "Pending task"}
    )

    task_id = create_response.json()["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={
            "title": "Pending task",
            "completed": True
        }
    )

    assert response.status_code == 200

    get_response = client.get("/tasks")
    tasks = get_response.json()

    task = next(task for task in tasks if task["id"] == task_id)

    assert task["completed"] is True

    client.delete(f"/tasks/{task_id}")