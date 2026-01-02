"""
Module: task_manager.py
Purpose: Business logic and CRUD operations for tasks
Tasks: T-004, T-005, T-006, T-007, T-008, T-009
Spec References: specify §R1-5, plan §3
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from typing import List, Optional
from datetime import datetime
from models import Task
import storage


def add_task(title: str, description: Optional[str] = None) -> Task:
    """
    Add a new task to the task list.

    Args:
        title: The title of the task (1-200 characters)
        description: Optional description of the task (0-1000 characters)

    Returns:
        The created Task object

    Raises:
        ValueError: If title is invalid (empty or too long)

    # [Task]: T-004, [From]: specify §R1
    """
    # Validate title length (1-200 characters)
    if not title or len(title) < 1 or len(title) > 200:
        raise ValueError("Title must be between 1 and 200 characters")

    # Validate description length (0-1000 characters)
    if description and len(description) > 1000:
        raise ValueError("Description must be between 0 and 1000 characters")

    # Create new task with auto-incremented ID
    task = Task(
        id=storage.next_id,
        title=title,
        description=description,
        completed=False,  # Default to pending
        created_at=datetime.now()
    )

    # Add task to storage
    storage.tasks.append(task)

    # Increment ID for next task
    storage.next_id += 1

    return task


def get_all_tasks() -> List[Task]:
    """
    Get all tasks from storage, sorted by ID.
    
    Returns:
        A list of all tasks, sorted by ID (oldest first)
        
    # [Task]: T-005, [From]: specify §R2
    """
    # Return a sorted copy of the tasks list
    return sorted(storage.tasks, key=lambda t: t.id)


def get_task_by_id(task_id: int) -> Optional[Task]:
    """
    Find a task by its ID.
    
    Args:
        task_id: The ID of the task to find
        
    Returns:
        The Task object if found, None otherwise
        
    # [Task]: T-006, [From]: plan §3.get_task_by_id
    """
    for task in storage.tasks:
        if task.id == task_id:
            return task
    return None


def update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
    """
    Update an existing task's title and/or description.
    
    Args:
        task_id: The ID of the task to update
        title: New title (optional, keeps current if None)
        description: New description (optional, keeps current if None)
        
    Returns:
        True if the task was updated, False if task ID not found
        
    # [Task]: T-007, [From]: specify §R3
    """
    task = get_task_by_id(task_id)
    if task is None:
        return False
    
    # Update fields if provided
    if title is not None:
        if not title or len(title) < 1 or len(title) > 200:
            raise ValueError("Title must be between 1 and 200 characters")
        task.title = title
    
    if description is not None:
        if len(description) > 1000:
            raise ValueError("Description must be between 0 and 1000 characters")
        task.description = description
    
    return True


def toggle_complete(task_id: int) -> bool:
    """
    Toggle the completed status of a task.
    
    Args:
        task_id: The ID of the task to toggle
        
    Returns:
        True if the task status was toggled, False if task ID not found
        
    # [Task]: T-008, [From]: specify §R4
    """
    task = get_task_by_id(task_id)
    if task is None:
        return False
    
    # Toggle the completed status
    task.completed = not task.completed
    return True


def delete_task(task_id: int) -> bool:
    """
    Delete a task by its ID.

    Args:
        task_id: The ID of the task to delete

    Returns:
        True if the task was deleted, False if task ID not found

    # [Task]: T-009, [From]: specify §R5
    """
    task = get_task_by_id(task_id)
    if task is None:
        return False

    # Remove the task from the list
    storage.tasks = [t for t in storage.tasks if t.id != task_id]
    return True