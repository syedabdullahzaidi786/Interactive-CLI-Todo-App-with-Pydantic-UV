"""
Task storage manager for the CLI Todo Application
"""
from typing import List, Optional
from .models import Task, TaskCreate, TaskUpdate


class TaskStorage:
    """
    In-memory storage and operations for tasks
    """
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1
    
    def add_task(self, title: str, description: str = "") -> Task:
        """
        Creates a new Task with auto-incremented ID and adds to the collection.
        Uses TaskCreate for validation.
        """
        # Validate input using TaskCreate schema
        task_data = TaskCreate(title=title, description=description)
        
        # Create full task object
        task = Task(
            id=self._next_id,
            title=task_data.title,
            description=task_data.description,
            completed=False
        )
        
        self._tasks.append(task)
        self._next_id += 1
        return task
    
    def list_tasks(self) -> List[Task]:
        """
        Returns all tasks in the collection
        """
        return self._tasks
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        """
        Modifies title and/or description of an existing Task by ID.
        Uses TaskUpdate for validation.
        """
        task = self.get_task_by_id(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} not found")
        
        # Validate update data
        update_data = TaskUpdate(title=title, description=description)
        
        # Update task fields if they were provided (and validated)
        if update_data.title is not None:
            task.title = update_data.title
        
        if update_data.description is not None:
            task.description = update_data.description
            
        return task
    
    def delete_task(self, task_id: int) -> bool:
        """
        Removes a Task from the collection by ID
        """
        task = self.get_task_by_id(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} not found")
        
        self._tasks.remove(task)
        return True
    
    def mark_complete(self, task_id: int) -> bool:
        """
        Sets completed status to True for a Task by ID
        """
        task = self.get_task_by_id(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} not found")
        
        task.completed = True
        return True
    
    def mark_incomplete(self, task_id: int) -> bool:
        """
        Sets completed status to False for a Task by ID
        """
        task = self.get_task_by_id(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} not found")
        
        task.completed = False
        return True
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Gets a task by its ID
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None