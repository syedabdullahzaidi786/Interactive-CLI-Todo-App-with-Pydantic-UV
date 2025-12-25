# API Contract: CLI Todo Application

## Command Interface

### Add Task
- **Command**: `add "title" ["description"]`
- **Parameters**:
  - `title` (required): String, 1-100 characters
  - `description` (optional): String, 0-500 characters
- **Success Response**: Task created with auto-incremented ID
- **Error Response**: 
  - If title is empty or exceeds 100 chars: "Error: Title must be 1-100 characters"
  - If description exceeds 500 chars: "Error: Description must be 0-500 characters"
  - If invalid arguments: "Error: Invalid arguments"

### List Tasks
- **Command**: `list`
- **Parameters**: None
- **Success Response**: 
  - If tasks exist: List of tasks with ID, title, and status indicator (✔/✖)
  - If no tasks: "No tasks found"
- **Error Response**: None

### Update Task
- **Command**: `update id "title" ["description"]`
- **Parameters**:
  - `id` (required): Integer, valid task ID
  - `title` (required): String, 1-100 characters
  - `description` (optional): String, 0-500 characters
- **Success Response**: Task updated successfully
- **Error Response**:
  - If ID not found: "Error: Task with ID {id} not found"
  - If title is empty or exceeds 100 chars: "Error: Title must be 1-100 characters"
  - If description exceeds 500 chars: "Error: Description must be 0-500 characters"
  - If invalid arguments: "Error: Invalid arguments"

### Delete Task
- **Command**: `delete id`
- **Parameters**:
  - `id` (required): Integer, valid task ID
- **Success Response**: Task deleted successfully
- **Error Response**:
  - If ID not found: "Error: Task with ID {id} not found"
  - If invalid arguments: "Error: Invalid arguments"

### Complete Task
- **Command**: `complete id`
- **Parameters**:
  - `id` (required): Integer, valid task ID
- **Success Response**: Task marked as complete
- **Error Response**:
  - If ID not found: "Error: Task with ID {id} not found"
  - If invalid arguments: "Error: Invalid arguments"

### Incomplete Task
- **Command**: `incomplete id`
- **Parameters**:
  - `id` (required): Integer, valid task ID
- **Success Response**: Task marked as incomplete
- **Error Response**:
  - If ID not found: "Error: Task with ID {id} not found"
  - If invalid arguments: "Error: Invalid arguments"