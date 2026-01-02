"""
Simple test script to verify Todo CLI functionality
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.task_manager import add_task, get_all_tasks, get_task_by_id, update_task, toggle_complete, delete_task
from src.models import Task

def test_functionality():
    print("Testing Todo CLI functionality...")
    
    # Test adding a task
    print("\n1. Testing add_task:")
    try:
        task = add_task("Test Task", "This is a test task")
        print(f"   Created task: ID={task.id}, Title='{task.title}', Description='{task.description}'")
    except Exception as e:
        print(f"   Error adding task: {e}")
    
    # Test getting all tasks
    print("\n2. Testing get_all_tasks:")
    try:
        tasks = get_all_tasks()
        print(f"   Total tasks: {len(tasks)}")
        for task in tasks:
            print(f"   - ID={task.id}, Title='{task.title}', Completed={task.completed}")
    except Exception as e:
        print(f"   Error getting tasks: {e}")
    
    # Test getting task by ID
    print("\n3. Testing get_task_by_id:")
    try:
        task = get_task_by_id(1)
        if task:
            print(f"   Found task: ID={task.id}, Title='{task.title}'")
        else:
            print("   Task not found")
    except Exception as e:
        print(f"   Error getting task by ID: {e}")
    
    # Test updating task
    print("\n4. Testing update_task:")
    try:
        success = update_task(1, "Updated Test Task", "Updated description")
        if success:
            print("   Task updated successfully")
            updated_task = get_task_by_id(1)
            print(f"   Updated task: ID={updated_task.id}, Title='{updated_task.title}', Description='{updated_task.description}'")
        else:
            print("   Failed to update task")
    except Exception as e:
        print(f"   Error updating task: {e}")
    
    # Test toggling complete
    print("\n5. Testing toggle_complete:")
    try:
        success = toggle_complete(1)
        if success:
            print("   Task completion toggled successfully")
            toggled_task = get_task_by_id(1)
            print(f"   Task status: Completed={toggled_task.completed}")
        else:
            print("   Failed to toggle task completion")
    except Exception as e:
        print(f"   Error toggling task completion: {e}")
    
    # Test deleting task
    print("\n6. Testing delete_task:")
    try:
        success = delete_task(1)
        if success:
            print("   Task deleted successfully")
            tasks_after_delete = get_all_tasks()
            print(f"   Total tasks after deletion: {len(tasks_after_delete)}")
        else:
            print("   Failed to delete task")
    except Exception as e:
        print(f"   Error deleting task: {e}")
    
    print("\nTest completed!")

if __name__ == "__main__":
    test_functionality()