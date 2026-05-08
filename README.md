# Task Management System (CLI + REST API)

A simple **Python Task Management System** that supports:

* ✅ Command Line Interface (CLI)
* ✅ REST API Server
* ✅ JSON File Storage
* ✅ CRUD Operations
* ✅ Shared Business Logic

---

## Project Structure

```
project/
│
├── api.py        # CLI Application
├── resource.py   # Business Logic Layer
├── server.py     # REST API Server
├── tasks.json    # Task Storage
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone <your-repository-url>
cd project
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

> This project uses only Python Standard Library.

---

## 🖥️ Running the CLI Application

Start CLI:

```bash
python api.py
```

You will see:

```
Task Management System
1. List tasks
2. Get task
3. Create task
4. Update task
5. Delete task
6. Exit
```

---

### ✅ Create Task

Enter:

* Title
* Description
* Priority
* Due Date
* Status

Example:

```
Title: Learn Python
Priority: high
Status: pending
```

---

### ✅ List Tasks

Displays all tasks in table format.

---

### ✅ Get Task

Enter task ID to view single task.

---

### ✅ Update Task

Provide task ID and new values.

---

### ✅ Delete Task

Provide task ID to delete task.

---

## 🌐 Running REST API Server

Start API server:

```bash
python server.py
```

Server runs at:

```
http://localhost:8000
```

---

## 📌 API Endpoints

---

### 🔹 Get All Tasks

```
GET /tasks
```

Example:

```
http://localhost:8000/tasks
```

#### Filter Examples

```
GET /tasks?priority=high
GET /tasks?status=pending
GET /tasks?priority=high&status=pending
```

---

### 🔹 Get Single Task

```
GET /tasks/<id>
```

Example:

```
GET /tasks/1
```

---

### 🔹 Create Task

```
POST /tasks
```

#### Request Body (JSON)

```json
{
  "title": "Learn Python",
  "description": "Practice REST API",
  "priority": "high",
  "due_date": "10/05/2026",
  "status": "pending"
}
```

---

### 🔹 Update Task

```
PUT /tasks/<id>
```

Example:

```json
{
  "status": "completed"
}
```

---

### 🔹 Delete Task

```
DELETE /tasks/<id>
```

Example:

```
DELETE /tasks/1
```

---

## 🧪 Testing API Using curl

### Create Task

```bash
curl -X POST http://localhost:8000/tasks \
-H "Content-Type: application/json" \
-d "{\"title\":\"Test Task\",\"priority\":\"high\"}"
```

---

### Get Tasks

```bash
curl http://localhost:8000/tasks
```

---

### Delete Task

```bash
curl -X DELETE http://localhost:8000/tasks/1
```

---

## 💾 Data Storage

All data is stored inside:

```
tasks.json
```

Example:

```json
[
  {
    "id": 1,
    "title": "Study Python",
    "description": "Backend Practice",
    "priority": "high",
    "status": "pending",
    "due_date": "10/05/2026",
    "created_at": "08/05/2026"
  }
]
```

---

## 🧠 Architecture Overview

```
CLI (api.py)
        │
        ▼
REST API (server.py)
        │
        ▼
Business Logic (resource.py)
        │
        ▼
JSON Storage (tasks.json)
```

### Separation of Concerns

* **api.py** → CLI Interface
* **server.py** → HTTP API
* **resource.py** → Core Logic
* **tasks.json** → Data Storage

---

## 🚀 Features

* Simple RESTful API
* CLI + API share same logic
* JSON database
* Beginner-friendly architecture
* No external dependencies
* Easy to extend
