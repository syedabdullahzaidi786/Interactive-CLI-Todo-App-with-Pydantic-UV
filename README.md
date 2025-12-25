# CLI Todo Application

An **interactive command-line Todo application** built in **Python 3.13+** using **Pydantic** for Universal Validation (UV).
The app allows you to manage tasks in a single interactive session with full CRUD and task completion tracking.

---

## 🔹 Features

* **Interactive CLI Loop**: Single-session interface for all commands.
* **Task Management**:

  * Add tasks with title and optional description.
  * Update tasks by ID.
  * Delete tasks by ID.
  * Mark tasks as complete or incomplete.
  * List all tasks with status indicators (`[O]` = incomplete, `[X]` = complete).
* **Validation with Pydantic (UV)**:

  * Title: Required, 1–100 characters, cannot be empty or whitespace.
  * Description: Optional, 0–500 characters.
  * Task IDs must exist for update/delete/complete/incomplete commands.
* **Error Handling**:

  * All errors formatted as `Error: <specific issue>`.
* **Auto-incrementing Task IDs** starting from 1.
* **Clean Modular Code**: Structured into `main.py`, `cli.py`, `models.py`, `storage.py`.

---

## 🔹 Installation

1. **Clone the repository**

```bash
git clone <your-repo-url>
cd Command-line-Todo-Application
```

2. **Install dependencies using UV (uv sync)**

```bash
uv sync
```

> This will create a virtual environment and install **Pydantic**.

---

## 🔹 Usage

Run the interactive CLI:

```bash
python -m src.main
```

You will see the CLI prompt:

```
todo>
```

---

### 🔹 Commands

| Command                                     | Description                                            |
| ------------------------------------------- | ------------------------------------------------------ |
| `add "title" ["description"]`               | Add a new task                                         |
| `list`                                      | List all tasks with ID, title, description, and status |
| `update ID "new title" ["new description"]` | Update task by ID                                      |
| `delete ID`                                 | Delete task by ID                                      |
| `complete ID`                               | Mark task as complete                                  |
| `incomplete ID`                             | Mark task as incomplete                                |
| `help`                                      | Show available commands                                |
| `exit`                                      | Quit the application                                   |

---

### 🔹 Examples

**Add a task:**

```
todo> add "Buy Groceries" "Milk, Eggs"
Task 1 added successfully
```

**List tasks:**

```
todo> list
ID  Status  Title
------------------------------
1   [O]     Buy Groceries
    Description: Milk, Eggs
```

**Mark task as complete:**

```
todo> complete 1
Task 1 marked as complete
```

**Update task:**

```
todo> update 1 "Buy Milk and Bread"
Task 1 updated successfully
```

**Delete task:**

```
todo> delete 1
Task 1 deleted successfully
```

---

### 🔹 Validation Examples

* Empty title:

```
todo> add "" "Description"
Error: title: String should have at least 1 character
```

* Whitespace-only title:

```
todo> add "   " "Description"
Error: title: Title cannot be empty or whitespace
```

* Non-existent ID:

```
todo> complete 99
Error: Task with ID 99 not found
```

---

## 🔹 Project Structure

```
Command-line-Todo-Application/
├── src/
│   ├── main.py          # CLI entry point
│   ├── cli.py           # Interactive command loop
│   ├── models.py        # Pydantic models (Task, TaskCreate, TaskUpdate)
│   ├── storage.py       # In-memory task storage and operations
│   └── utils.py         # Optional utility functions
├── specs-history/       # Specification files
├── README.md
├── QWEN.md              # Implementation notes for Spec-Kit Plus
├── pyproject.toml       # Dependency management
└── .gitignore
```

---

## 🔹 Testing & Verification

* Add, update, delete, complete/incomplete commands manually via CLI.
* Edge case checks:

  * Title length >100 chars
  * Empty/whitespace-only titles
  * Description >500 chars
  * Invalid/non-existent IDs

---

## 🔹 Notes

* **In-memory storage**: Tasks are lost when the session exits.
* Designed for **hackathon/demo purposes**, fully interactive in a single Python session.
* Can be extended later with **JSON/SQLite persistence** if required.

---