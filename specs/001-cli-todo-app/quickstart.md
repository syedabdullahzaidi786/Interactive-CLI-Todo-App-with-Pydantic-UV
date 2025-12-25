# Quickstart Guide: CLI Todo Application

## Setup

1. Ensure Python 3.13+ is installed on your system
2. Install UV for environment management:
   ```bash
   # Follow installation instructions from https://github.com/astral-sh/uv
   ```

3. Clone or create the project structure:
   ```
   src/
   ├── main.py
   ├── cli.py
   ├── models.py
   └── storage.py
   specs-history/
   README.md
   QWEN.md
   ```

## Environment Setup

1. Create a new UV project:
   ```bash
   uv init
   ```

2. Set Python version to 3.13+:
   ```bash
   uv python pin 3.13
   ```

## Running the Application

1. Navigate to the project directory
2. Execute the main module:
   ```bash
   python -m src.main
   ```

## Available Commands

- `add "title" ["description"]` - Add a new task with optional description (title max 100 chars, description max 500 chars)
- `list` - View all tasks with their ID, title, and status
- `update id "title" ["description"]` - Update an existing task (title max 100 chars, description max 500 chars)
- `delete id` - Delete a task by ID
- `complete id` - Mark a task as complete
- `incomplete id` - Mark a task as incomplete

## Example Usage

```bash
# Add a task
python -m src.main add "Buy groceries" "Milk, eggs, bread"

# List all tasks
python -m src.main list

# Mark task 1 as complete
python -m src.main complete 1

# Update task 1
python -m src.main update 1 "Buy groceries and cook dinner" "Milk, eggs, bread, chicken"

# Delete task 1
python -m src.main delete 1
```

## Development

1. The application follows a clean architecture:
   - `models.py`: Contains the Task data model with validation
   - `storage.py`: Handles in-memory storage operations with error handling
   - `cli.py`: Parses CLI commands (case-sensitive) and routes to storage
   - `main.py`: Entry point that connects CLI and storage

2. All functions use type hints and follow PEP 8 standards
3. Error messages follow the format "Error: [specific issue]"
4. Title length is limited to 100 characters, description to 500 characters