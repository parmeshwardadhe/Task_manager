import requests

API_URL = "http://127.0.0.1:8000"

def get_tasks():
    try:
        res = requests.get(f"{API_URL}/tasks")
        res.raise_for_status()  # Check if the request was successful
        data = res.json()  # Return the JSON data
        # Ensure we always return a list
        return data if isinstance(data, list) else []
    except Exception as e:
        print(f"Error fetching tasks: {e}")
        return []

def add_task(title, description, priority, due_date):
    try:
        task = {
            "title": title,
            "description": description,
            "priority": priority,
            "due_date": due_date,
            "completed": False
        }
        response = requests.post(f"{API_URL}/tasks", json=task)
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        print(f"Error adding task: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error adding task: {e}")
        return False

def delete_task(task_id):
    try:
        requests.delete(f"{API_URL}/tasks/{task_id}")
        return True
    except Exception as e:
        print(f"Error deleting task: {e}")
        return False  

def update_task(task_id, title=None, description=None, priority=None, due_date=None, completed=None):
    try:
        data = {
            "id": task_id,
            "title": title,
            "description": description,   
            "priority": priority,
            "due_date": due_date,
            "completed": completed
        }
        requests.put(f"{API_URL}/tasks/{task_id}", json=data)
        return True
    except Exception as e:
        print(f"Error updating task: {e}")
        return False

def search_tasks(query):
    try:
        res = requests.get(f"{API_URL}/tasks?search={query}")
        res.raise_for_status()
        data = res.json()
        # Handle if API returns a dict with a 'tasks' key
        if isinstance(data, dict) and 'tasks' in data:
            return data['tasks']
        # Ensure we always return a list
        return data if isinstance(data, list) else []
    except Exception as e:
        print("Search error:", e)
        return []