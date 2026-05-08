import json
import os
from datetime import datetime



FILE = 'tasks.json'

def load_task():
    if not os.path.exists(FILE):
        return []
    with open(FILE,'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_tasks(tasks):
    try:
        with open(FILE,'w') as f:
            json.dump(tasks,f,indent=4)
        print("task saved")
    except Exception as e:
        print("error saving task" ,e)


VALID_STATUS = ["pending", "completed", "hold"]


def validate_task(status):
    if status.lower() not in VALID_STATUS:
        raise ValueError(f"Invalid status. Must be one of {VALID_STATUS}")

def create_task(title, description, priority, due_date, status):
    validate_task(status)
    tasks = load_task()
    task = {
        "id": len(tasks) + 1,
        "title":title,
        "description":description,
        "priority":priority,
        "status":status,
        "due_date":due_date,
        "created_at": datetime.now().strftime("%d/%m/%Y")
    }
    tasks.append(task)
    save_tasks(tasks)
    print("task created")


def list_tasks(priority=None, status=None):
    tasks = load_task()
    print("tasks__:", tasks)
    if priority:
        tasks = [task for task in tasks if task.get('priority', '').lower() == priority.lower()]
    if status:
        tasks = [task for task in tasks if task.get("status", "").lower() == status.lower()]
    return tasks

def get_task(task_id):
    tasks = load_task()
    for task in tasks:
        if task['id'] == task_id:
            return task
    return None
    

def update_task(task_id, title=None, description=None, priority=None, due_date=None, status=None):
    tasks = load_task()
    for task in tasks:
        if task['id'] == task_id:

            if title is not None:
                task['title'] = title

            if description is not None:
                task['description'] = description

            if priority is not None:
                task['priority'] = priority

            if due_date is not None:
                task['due_date'] = due_date

            if status is not None:
                task['status'] = status

            break
    save_tasks(tasks)
    print("task updated")


def delete_task(task_id):
    tasks = load_task()
    tasks = [task for task in tasks if task['id'] != task_id]
    save_tasks(tasks)
    print("task deleted")

