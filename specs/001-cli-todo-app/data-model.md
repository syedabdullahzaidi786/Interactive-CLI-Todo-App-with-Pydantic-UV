# Data Model: CLI Todo Application

## Task Entity

### Fields
- **id**: `int` - Auto-incremented unique identifier for the task
- **title**: `str` - Required title of the task (validation: 1-100 characters)
- **description**: `str` - Optional description of the task (validation: 0-500 characters, default: empty string)
- **completed**: `bool` - Status indicator (default: False)

### Validation Rules
- ID must be a positive integer
- Title must be a non-empty string with 1-100 characters
- Description must be a string with 0-500 characters if provided
- Completed must be a boolean value

### State Transitions
- Default state: `completed = False`
- Transition to complete: `completed = True`
- Transition to incomplete: `completed = False`

## Task List (In-Memory Storage)

### Structure
- **tasks**: `List[Task]` - Collection of Task entities
- **next_id**: `int` - Counter for auto-incrementing task IDs, starts at 1

### Operations
- **add_task**: Creates a new Task with auto-incremented ID and adds to the collection
- **list_tasks**: Returns all tasks in the collection
- **update_task**: Modifies title and/or description of an existing Task by ID
- **delete_task**: Removes a Task from the collection by ID
- **mark_complete**: Sets completed status to True for a Task by ID
- **mark_incomplete**: Sets completed status to False for a Task by ID

### Error Handling
- Invalid ID operations return error message in "Error: [specific issue]" format
- Validation failures return error message in "Error: [specific issue]" format
- Empty task list handling returns appropriate message
- Empty title handling returns error message in "Error: [specific issue]" format