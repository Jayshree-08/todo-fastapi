from fastapi import APIRouter, HTTPException
from database import get_connection
from models import Task, TaskResponse, MessageResponse

router = APIRouter()

@router.post("/tasks", status_code=201, response_model=TaskResponse)
def create_task(task: Task):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks (title) VALUES (?)",
        (task.title,)
    )

    conn.commit()

    new_id = cursor.lastrowid

    conn.close()

    return {
        "id": new_id,
        "title": task.title
    }

@router.get("/tasks", response_model=list[TaskResponse])
def get_tasks():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")

    tasks = cursor.fetchall()

    result = [dict(task) for task in tasks]

    conn.close()

    return result

@router.put("/tasks/{task_id}", response_model=MessageResponse)
def update_task(task_id: int, updated_task: Task):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET title = ? WHERE id = ?",
        (updated_task.title, task_id)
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