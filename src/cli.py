"""
CLI command parsing and routing for the CLI Todo Application
"""
import shlex
from typing import List
from pydantic import ValidationError
from .storage import TaskStorage
from .utils import format_error


class TodoCLI:
    """
    Handles an interactive CLI command loop for managing tasks
    """
    def __init__(self, storage: TaskStorage):
        self.storage = storage
        self.running = True

    def run(self):
        """
        Main interactive loop
        """
        print("\n=== Interactive Todo CLI ===")
        print("Available commands: add, list, update, delete, complete, incomplete, help, exit")
        
        while self.running:
            try:
                user_input = input("\ntodo> ").strip()
                if not user_input:
                    continue
                
                parts = shlex.split(user_input)
                command = parts[0].lower()
                args = parts[1:]
                
                self._route_command(command, args)
                
            except EOFError:
                print("\nExiting...")
                self.running = False
            except Exception as e:
                print(format_error(str(e)))

    def _route_command(self, command: str, args: List[str]):
        """
        Routes the command to the appropriate handler
        """
        try:
            if command == 'add':
                self._handle_add(args)
            elif command == 'list':
                self._handle_list()
            elif command == 'update':
                self._handle_update(args)
            elif command == 'delete':
                self._handle_delete(args)
            elif command == 'complete':
                self._handle_complete(args)
            elif command == 'incomplete':
                self._handle_incomplete(args)
            elif command == 'help':
                self._handle_help()
            elif command == 'exit':
                print("Goodbye!")
                self.running = False
            else:
                print(format_error(f"Unknown command: {command}. Type 'help' for available commands."))
        except ValidationError as e:
            # Format Pydantic validation errors
            for error in e.errors():
                loc = " -> ".join(map(str, error['loc']))
                msg = error['msg']
                print(format_error(f"{loc}: {msg}"))
        except ValueError as e:
            print(format_error(str(e)))
        except Exception as e:
            print(format_error(f"Unexpected error: {str(e)}"))

    def _handle_add(self, args: List[str]):
        """Add a task: add <title> [description]"""
        if not args:
            print(format_error("Title is required. Usage: add \"title\" [\"description\"]"))
            return
        
        title = args[0]
        description = args[1] if len(args) > 1 else ""
        
        task = self.storage.add_task(title, description)
        print(f"Task {task.id} added successfully")

    def _handle_list(self):
        """List all tasks"""
        tasks = self.storage.list_tasks()
        if not tasks:
            print("No tasks found")
            return
        
        print("\nID  Status  Title")
        print("-" * 30)
        for task in tasks:
            status = "X" if task.completed else "O"
            print(f"{task.id:<3} [{status}]     {task.title}")
            if task.description:
                print(f"    Description: {task.description}")

    def _handle_update(self, args: List[str]):
        """Update a task: update <id> <title> [description]"""
        if len(args) < 2:
            print(format_error("ID and Title are required. Usage: update <id> \"title\" [\"description\"]"))
            return
        
        try:
            task_id = int(args[0])
        except ValueError:
            print(format_error("Task ID must be a number"))
            return
            
        title = args[1]
        description = args[2] if len(args) > 2 else None
        
        self.storage.update_task(task_id, title, description)
        print(f"Task {task_id} updated successfully")

    def _handle_delete(self, args: List[str]):
        """Delete a task: delete <id>"""
        if not args:
            print(format_error("Task ID is required. Usage: delete <id>"))
            return
        
        try:
            task_id = int(args[0])
        except ValueError:
            print(format_error("Task ID must be a number"))
            return
            
        self.storage.delete_task(task_id)
        print(f"Task {task_id} deleted successfully")

    def _handle_complete(self, args: List[str]):
        """Complete a task: complete <id>"""
        if not args:
            print(format_error("Task ID is required. Usage: complete <id>"))
            return
        
        try:
            task_id = int(args[0])
        except ValueError:
            print(format_error("Task ID must be a number"))
            return
            
        self.storage.mark_complete(task_id)
        print(f"Task {task_id} marked as complete")

    def _handle_incomplete(self, args: List[str]):
        """Incomplete a task: incomplete <id>"""
        if not args:
            print(format_error("Task ID is required. Usage: incomplete <id>"))
            return
        
        try:
            task_id = int(args[0])
        except ValueError:
            print(format_error("Task ID must be a number"))
            return
            
        self.storage.mark_incomplete(task_id)
        print(f"Task {task_id} marked as incomplete")

    def _handle_help(self):
        """Show help menu"""
        help_text = """
Commands:
  add "title" ["description"]    - Add a new task
  list                           - List all tasks
  update id "title" ["desc"]     - Update task title and/or description
  delete id                      - Delete a task
  complete id                    - Mark task as complete (X)
  incomplete id                  - Mark task as incomplete (O)
  help                           - Show this help menu
  exit                           - Quit the application

Note: Use quotes for titles or descriptions with spaces.
Task IDs auto-increment from 1.
Status: O = incomplete, X = complete
"""
        print(help_text)