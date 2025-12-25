# QWEN CLI Usage Notes

This project uses QWEN CLI for implementation with Spec-Kit Plus.

## Project Structure

- `src/` - Source code files
  - `main.py` - Application entry point
  - `cli.py` - CLI command parsing and routing
  - `models.py` - Task model definition
  - `storage.py` - In-memory task storage and operations
- `specs-history/` - All spec files stored here
- `README.md` - Setup and usage instructions
- `QWEN.md` - This file, instructions for using Qwen CLI

## Implementation Notes

This CLI Todo Application was built using spec-driven development with the following features:
- Add tasks with required title and optional description
- View all tasks with ID, title, and status indicator
- Update task titles and/or descriptions
- Delete tasks by ID
- Mark tasks as complete or incomplete
- All data stored in-memory only (no persistence)
- Tasks have auto-incremented IDs
- Title length limited to 100 characters
- Description length limited to 500 characters
- Error messages in "Error: [specific issue]" format
- Case-sensitive commands

## Commands Available

- `add "title" ["description"]` - Add a new task
- `list` - View all tasks
- `update id "title" ["description"]` - Update a task
- `delete id` - Delete a task
- `complete id` - Mark task as complete
- `incomplete id` - Mark task as incomplete