"""
Module: main.py
Purpose: CLI interface and user interaction
Tasks: T-010, T-011, T-012, T-013, T-014, T-015, T-016, T-017, T-018, T-019
Spec References: specify §R6, plan §4
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from typing import List, Optional
from models import Task
import task_manager


def display_menu() -> None:
    """
    Display the main menu with all available options.
    
    # [Task]: T-010, [From]: specify §R6
    """
    print("\nTodo CLI - Main Menu")
    print("====================")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Mark Task Complete/Pending")
    print("5. Delete Task")
    print("6. Exit")
    print()


def display_tasks(tasks: List[Task]) -> None:
    """
    Display a formatted list of tasks.
    
    Args:
        tasks: List of tasks to display
        
    # [Task]: T-011, [From]: specify §R2
    """
    if not tasks:
        print("No tasks found")
        return
    
    print("\nAll Tasks")
    print("=========")
    print(f"{'ID':<3} | {'Title':<20} | {'Status':<10} | {'Created Date':<20}")
    print("-" * 60)
    
    for task in tasks:
        status = "✓ Complete" if task.completed else "⚬ Pending"
        print(f"{task.id:<3} | {task.title[:18]:<20} | {status:<10} | {task.created_at.strftime('%Y-%m-%d %H:%M'):<20}")


def get_user_choice() -> int:
    """
    Prompt user for menu selection and validate input.
    
    Returns:
        Integer choice between 1-6
        
    # [Task]: T-012, [From]: plan §4.get_user_choice
    """
    while True:
        try:
            choice = int(input("Enter your choice (1-6): "))
            if 1 <= choice <= 6:
                return choice
            else:
                print("Error: Invalid choice. Please enter a number between 1 and 6.")
        except ValueError:
            print("Error: Invalid input. Please enter a number between 1 and 6.")


def handle_add_task() -> None:
    """
    Handle the add task workflow.
    
    # [Task]: T-013, [From]: specify §Journey 1, §AC1
    """
    title = input("Title: ").strip()
    
    # Validate title
    if not title:
        print("Error: Title cannot be empty")
        return
    
    if len(title) > 200:
        print("Error: Title must be 1-200 characters")
        return
    
    description_input = input("Description (optional): ")
    description = description_input if description_input else None
    
    if description and len(description) > 1000:
        print("Error: Description must be 0-1000 characters")
        return
    
    try:
        task = task_manager.add_task(title, description)
        print(f"Task created successfully with ID: {task.id}")
    except ValueError as e:
        print(f"Error: {e}")


def handle_view_tasks() -> None:
    """
    Handle the view tasks workflow.
    
    # [Task]: T-014, [From]: specify §Journey 2, §AC2
    """
    tasks = task_manager.get_all_tasks()
    display_tasks(tasks)


def handle_update_task() -> None:
    """
    Handle the update task workflow.
    
    # [Task]: T-015, [From]: specify §Journey 3, §AC3
    """
    tasks = task_manager.get_all_tasks()
    display_tasks(tasks)
    
    if not tasks:
        return
    
    try:
        task_id = int(input("\nEnter task ID to update: "))
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return
    
    task = task_manager.get_task_by_id(task_id)
    if not task:
        print("Error: Task not found")
        return
    
    print(f"\nCurrent task details:")
    print(f"ID: {task.id}")
    print(f"Title: {task.title}")
    print(f"Description: {task.description or 'None'}")
    print(f"Status: {'Complete' if task.completed else 'Pending'}")
    
    new_title = input(f"Enter new title (or press Enter to keep '{task.title}'): ").strip()
    new_description = input(f"Enter new description (or press Enter to keep current): ")
    
    # Use current values if user pressed Enter
    title = new_title if new_title else task.title
    description = new_description if new_description != "" else task.description
    
    try:
        success = task_manager.update_task(task_id, title, description)
        if success:
            print("Task updated successfully")
        else:
            print("Error: Failed to update task")
    except ValueError as e:
        print(f"Error: {e}")


def handle_toggle_complete() -> None:
    """
    Handle the toggle task complete workflow.
    
    # [Task]: T-016, [From]: specify §Journey 4, §AC4
    """
    # Show only pending tasks
    all_tasks = task_manager.get_all_tasks()
    pending_tasks = [task for task in all_tasks if not task.completed]
    
    if not pending_tasks:
        print("No pending tasks found")
        return
    
    print("\nPending tasks:")
    print(f"{'ID':<3} | {'Title':<20} | {'Created Date':<20}")
    print("-" * 40)
    
    for task in pending_tasks:
        print(f"{task.id:<3} | {task.title[:18]:<20} | {task.created_at.strftime('%Y-%m-%d'):<20}")
    
    try:
        task_id = int(input("\nEnter task ID to mark as complete: "))
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return
    
    success = task_manager.toggle_complete(task_id)
    if success:
        task = task_manager.get_task_by_id(task_id)
        status = "complete" if task.completed else "pending"
        print(f"Task marked as {status}")
    else:
        print("Error: Task not found")


def handle_delete_task() -> None:
    """
    Handle the delete task workflow.
    
    # [Task]: T-017, [From]: specify §Journey 5, §AC5
    """
    tasks = task_manager.get_all_tasks()
    display_tasks(tasks)
    
    if not tasks:
        return
    
    try:
        task_id = int(input("\nEnter task ID to delete: "))
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return
    
    task = task_manager.get_task_by_id(task_id)
    if not task:
        print("Error: Task not found")
        return
    
    confirmation = input(f"Are you sure you want to delete task #{task.id} \"{task.title}\"? (Y/N): ")
    
    if confirmation.lower() in ['y', 'yes']:
        success = task_manager.delete_task(task_id)
        if success:
            print("Task deleted successfully")
        else:
            print("Error: Failed to delete task")
    else:
        print("Operation cancelled")


def main() -> None:
    """
    Main application loop.
    
    # [Task]: T-018, [From]: specify §R6, §AC8
    """
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 1:
            handle_add_task()
        elif choice == 2:
            handle_view_tasks()
        elif choice == 3:
            handle_update_task()
        elif choice == 4:
            handle_toggle_complete()
        elif choice == 5:
            handle_delete_task()
        elif choice == 6:
            print("Goodbye!")
            break
        else:
            print("Error: Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    """
    Entry point for the application.
    
    # [Task]: T-019, [From]: plan §4
    """
    main()