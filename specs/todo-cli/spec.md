# Todo CLI - Basic Level Functionality Specification

## Project Overview
**Project Name:** Todo CLI (Phase 1)  
**Tech Stack:** Python 3.13+, UV package manager  
**Scope:** Basic todo list functionality with in-memory storage

## User Journeys

### Journey 1: Add a New Task
- User selects "Add Task" option from the main menu
- System prompts for task title (required)
- System prompts for task description (optional)
- System creates task with auto-generated ID and timestamp
- System confirms task creation with task ID
- User returns to main menu

### Journey 2: View All Tasks
- User selects "View Tasks" option from the main menu
- System displays all tasks in a formatted list showing:
  - Task ID, Title, Status (✓ Complete / ⚬ Pending), Created Date
- If no tasks exist, show "No tasks found"
- User returns to main menu

### Journey 3: Update a Task
- User selects "Update Task" option from the main menu
- System shows list of all tasks with IDs
- User enters task ID to update
- System shows current task details
- User enters new title (or press Enter to keep current)
- User enters new description (or press Enter to keep current)
- System confirms update
- User returns to main menu

### Journey 4: Mark Task as Complete
- User selects "Mark Complete" option from the main menu
- System shows pending tasks only
- User enters task ID
- System marks task as completed
- System confirms status change
- User returns to main menu

### Journey 5: Delete a Task
- User selects "Delete Task" option from the main menu
- System shows all tasks with IDs
- User enters task ID to delete
- System asks for confirmation (Y/N)
- System deletes task if confirmed
- System confirms deletion
- User returns to main menu

## Functional Requirements

### R1: Add Task Feature
- Must accept title (1-200 characters, required)
- Must accept description (0-1000 characters, optional)
- Must auto-generate unique ID (integer, starting from 1)
- Must set status to "pending" by default
- Must record created_at timestamp

### R2: View Tasks Feature
- Must display all tasks in readable format
- Must show task ID, title, status icon, created date
- Must handle empty task list gracefully
- Must sort by ID (oldest first)

### R3: Update Task Feature
- Must allow updating title and/or description
- Must validate task ID exists
- Must preserve other fields (ID, status, created_at)
- Must show current values before update

### R4: Mark Complete Feature
- Must toggle task status between pending/completed
- Must validate task ID exists
- Must allow marking completed tasks as pending again

### R5: Delete Task Feature
- Must ask for confirmation before deletion
- Must validate task ID exists
- Must remove task permanently from list

### R6: Main Menu
- Must display all 6 options clearly:
  1. Add Task
  2. View Tasks
  3. Update Task
  4. Mark Task Complete/Pending
  5. Delete Task
  6. Exit
- Must loop until user exits
- Must handle invalid menu choices

## Data Model

### Task
- `id`: Integer (auto-incrementing, unique)
- `title`: String (1-200 characters, required)
- `description`: String (0-1000 characters, optional)
- `status`: String ("pending" or "completed", default: "pending")
- `created_at`: DateTime (timestamp of creation)

## User Interface Design

### Main Menu
```
Todo CLI - Main Menu
====================
1. Add Task
2. View Tasks
3. Update Task
4. Mark Task Complete/Pending
5. Delete Task
6. Exit

Enter your choice (1-6):
```

### Add Task Flow
```
Add New Task
============
Title: [User input]
Description (optional): [User input]

Task created successfully with ID: [ID]
```

### View Tasks Flow
```
All Tasks
=========
ID | Title | Status | Created Date
---|-------|--------|-------------
1  | Buy groceries | ⚬ Pending | 2023-01-01
2  | Call mom | ✓ Completed | 2023-01-02

No tasks found
```

### Update Task Flow
```
Update Task
===========
Current task details:
ID: 1
Title: Buy groceries
Description: Groceries for the week
Status: Pending

Enter new title (or press Enter to keep current): [User input]
Enter new description (or press Enter to keep current): [User input]

Task updated successfully
```

### Mark Complete Flow
```
Mark Task Complete
==================
Pending tasks:
ID | Title | Created Date
---|-------|-------------
1  | Buy groceries | 2023-01-01
3  | Finish report | 2023-01-03

Enter task ID to mark as complete: [User input]

Task marked as complete
```

### Delete Task Flow
```
Delete Task
===========
All tasks:
ID | Title | Status
---|-------|-------
1  | Buy groceries | ⚬ Pending
2  | Call mom | ✓ Completed

Enter task ID to delete: [User input]
Are you sure you want to delete task #1 "Buy groceries"? (Y/N): [User input]

Task deleted successfully
```

## Error Handling

### Validation Errors
- Empty title: "Error: Title cannot be empty"
- Title too long: "Error: Title must be 1-200 characters"
- Description too long: "Error: Description must be 0-1000 characters"
- Invalid task ID: "Error: Task not found"
- Invalid menu choice: "Error: Invalid choice. Please enter 1-6"

### Confirmation Messages
- "Task created successfully with ID: [ID]"
- "Task updated successfully"
- "Task marked as complete"
- "Task deleted successfully"
- "Operation cancelled"

## Technical Constraints

### Architecture
- Use in-memory storage with Python lists/dicts
- Follow layered architecture: data layer, business logic, UI layer
- Use dataclasses for Task model
- Use match/case statements for command routing
- Use datetime for timestamps

### Performance
- Handle up to 100 tasks efficiently
- Instant response time for all operations
- No noticeable delay in UI interactions

### Dependencies
- Use only Python standard library
- No external packages or frameworks
- No database dependencies

## Acceptance Criteria

### AC1: User can create a task with title "Buy groceries" and see it in the list
- Given: User is on the main menu
- When: User selects "Add Task", enters "Buy groceries" as title, and views tasks
- Then: The task "Buy groceries" appears in the task list with pending status

### AC2: User can view an empty list and see "No tasks found"
- Given: No tasks exist in the system
- When: User selects "View Tasks"
- Then: The message "No tasks found" is displayed

### AC3: User can update task #1's title and confirm the change
- Given: Task #1 exists with a specific title
- When: User selects "Update Task", enters ID 1, and provides a new title
- Then: Task #1's title is updated and the change is confirmed

### AC4: User can mark task #2 as complete and see ✓ icon
- Given: Task #2 exists with pending status
- When: User selects "Mark Complete" and enters ID 2
- Then: Task #2's status changes to complete and displays the ✓ icon

### AC5: User can delete task #3 after confirmation
- Given: Task #3 exists in the system
- When: User selects "Delete Task", enters ID 3, and confirms deletion
- Then: Task #3 is removed from the system and confirmation is shown

### AC6: Invalid task IDs show "Task not found" error
- Given: User is using any task-related feature
- When: User enters an invalid task ID that doesn't exist
- Then: The error message "Task not found" is displayed

### AC7: Empty titles are rejected with error message
- Given: User is adding or updating a task
- When: User enters an empty title
- Then: The error message "Error: Title cannot be empty" is displayed

### AC8: Application exits cleanly when user selects Exit
- Given: User is on the main menu
- When: User selects "Exit" option
- Then: The application terminates without errors