from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import json
import os

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

TASKS_FILE = "tasks.json"

class Task(BaseModel):
    id: Optional[int] = None
    title: str
    description: str = ""
    priority: str = "low"
    due_date: str = ""
    completed: bool = False

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except Exception as e:
        print(f"Error loading tasks: {e}")
        return []

def save_tasks(tasks):
    try:
        with open(TASKS_FILE, "w") as f:
            json.dump(tasks, f, indent=4)
    except Exception as e:
        print(f"Error saving tasks: {e}")
        raise

@app.get("/")
def home():
    return {"message": "FastAPI installed successfully 🚀"}

# Create a task
@app.post("/tasks")
def createtask(task: Task):
    try:
        tasks = load_tasks()
        # Generate next ID
        next_id = 1
        if tasks:
            try:
                max_id = max([int(t.get("id", 0)) for t in tasks])
                next_id = max_id + 1
            except:
                next_id = len(tasks) + 1
        
        task.id = next_id
        task_dict = task.dict()
        tasks.append(task_dict)
        save_tasks(tasks)
        return {"message": "Task created successfully", "task": task_dict}
    except Exception as e:
        print(f"Error creating task: {e}")
        raise HTTPException(status_code=400, detail=f"Error creating task: {str(e)}")

# Get all tasks (with optional search)
@app.get("/tasks")
def get_tasks(search: str = ""):
    tasks = load_tasks()
    if search.strip():
        # Filter tasks by search query in title and description
        return [t for t in tasks if search.lower() in t.get("title", "").lower() or search.lower() in t.get("description", "").lower()]
    return tasks

# Update a task
@app.put("/tasks/{task_id}")
def updatetask(task_id: int, updated_task: Task):
    try:
        tasks = load_tasks()
        for i, t in enumerate(tasks):
            if t["id"] == task_id:
                updated_task.id = task_id
                tasks[i] = updated_task.dict()
                save_tasks(tasks)
                return {"message": "Task updated successfully", "task": updated_task.dict()}
        raise HTTPException(status_code=404, detail="Task not found")
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error updating task: {e}")
        raise HTTPException(status_code=400, detail=f"Error updating task: {str(e)}")

# Delete a task
@app.delete("/tasks/{task_id}")
def deletetask(task_id: int):
    try:
        tasks = load_tasks()
        for i, t in enumerate(tasks):
            if t["id"] == task_id:
                deleted_task = tasks.pop(i)
                save_tasks(tasks)
                return {"message": "Task deleted successfully", "task": deleted_task}
        raise HTTPException(status_code=404, detail="Task not found")
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error deleting task: {e}")
        raise HTTPException(status_code=400, detail=f"Error deleting task: {str(e)}")
    return {"error": "Task not found"}
    return{"message": "Task deleted successfully", "task": deleted_task}