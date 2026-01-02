"""
Module: storage.py
Purpose: In-memory data storage for tasks
Tasks: T-003
Spec References: specify §R1, plan §2
"""
from typing import List
# Note: We can't import Task here due to circular import, so we use forward reference as string
# The actual import happens in task_manager.py where it's needed


# Global list to store tasks in memory
tasks: List['Task'] = []

# Global counter for auto-incrementing task IDs
next_id: int = 1