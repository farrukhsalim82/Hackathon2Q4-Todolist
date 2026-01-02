# Todo CLI - Technical Implementation Plan

## Project Overview
**Project Name:** Todo CLI (Phase 1)  
**Tech Stack:** Python 3.13+, UV package manager  
**Architecture:** Layered architecture with separation of concerns

## Architecture Overview

```
┌─────────────────────────────────────────┐
│           Todo CLI Application          │
├─────────────────────────────────────────┤
│  main.py (Entry Point & Menu Loop)      │
├─────────────────────────────────────────┤
│  task_manager.py (Business Logic)       │
│  - add_task()                           │
│  - get_all_tasks()                      │
│  - get_task_by_id()                     │
│  - update_task()                        │
│  - toggle_complete()                    │
│  - delete_task()                        │
├─────────────────────────────────────────┤
│  models.py (Data Models)                │
│  - Task (dataclass)                     │
├─────────────────────────────────────────┤
│  storage.py (In-Memory Storage)         │
│  - tasks: List[Task]                    │
│  - next_id: int                         │
└─────────────────────────────────────────┘
```

## Component Breakdown

### 1. models.py
**Purpose:** Define Task data structure

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime
```

### 2. storage.py
**Purpose:** In-memory data storage
- Global list: `tasks = []`
- Global counter: `next_id = 1`
- Thread-safety: Not required (single-user CLI)

### 3. task_manager.py
**Purpose:** Business logic and CRUD operations

**Functions:**
- `add_task(title: str, description: Optional[str]) -> Task`
  - Validates title length (1-200)
  - Generates new ID
  - Creates Task object
  - Appends to tasks list
  - Returns created task

- `get_all_tasks() -> List[Task]`
  - Returns copy of tasks list
  - Sorted by ID

- `get_task_by_id(task_id: int) -> Optional[Task]`
  - Linear search through tasks
  - Returns Task or None

- `update_task(task_id: int, title: Optional[str], description: Optional[str]) -> bool`
  - Finds task by ID
  - Updates non-None fields
  - Returns success status

- `toggle_complete(task_id: int) -> bool`
  - Finds task by ID
  - Toggles completed field
  - Returns success status

- `delete_task(task_id: int) -> bool`
  - Finds task by ID
  - Removes from list
  - Returns success status

### 4. main.py
**Purpose:** CLI interface and user interaction

**Functions:**
- `display_menu() -> None`
  - Prints menu options 1-6

- `display_tasks(tasks: List[Task]) -> None`
  - Formats and prints task list
  - Uses ✓ for completed, ⚬ for pending

- `get_user_choice() -> int`
  - Prompts for menu selection
  - Validates input (1-6)

- `handle_add_task() -> None`
  - Prompts for title and description
  - Calls task_manager.add_task()
  - Shows confirmation

- `handle_view_tasks() -> None`
  - Calls task_manager.get_all_tasks()
  - Calls display_tasks()

- `handle_update_task() -> None`
  - Shows tasks, prompts for ID
  - Prompts for new values
  - Calls task_manager.update_task()

- `handle_toggle_complete() -> None`
  - Shows tasks, prompts for ID
  - Calls task_manager.toggle_complete()

- `handle_delete_task() -> None`
  - Shows tasks, prompts for ID
  - Asks confirmation
  - Calls task_manager.delete_task()

- `main() -> None`
  - Main loop: display menu → get choice → handle choice
  - Loops until user exits

## Project Structure

```
todo-cli/
├── src/
│   ├── __init__.py
│   ├── models.py
│   ├── storage.py
│   ├── task_manager.py
│   └── main.py
├── specs/
│   ├── constitution.md
│   ├── spec.md
│   ├── plan.md
│   └── tasks.md
├── README.md
├── .specify/
│   └── memory/
│       └── constitution.md
├── .gitignore
├── pyproject.toml (for uv)
└── HISTORY.md
```

## Error Handling Strategy

- Validate all inputs before processing
- Return Optional/bool for operations that can fail
- Print user-friendly error messages
- Never crash - always return to menu
- Handle edge cases like empty task lists gracefully
- Provide clear feedback for all operations

## Data Flow Examples

### Add Task Flow:
```
User Input → main.handle_add_task()
→ task_manager.add_task()
→ storage.tasks.append()
→ Return confirmation to User
```

### View Tasks Flow:
```
User Input → main.handle_view_tasks()
→ task_manager.get_all_tasks()
→ main.display_tasks()
→ Display formatted list to User
```

### Update Task Flow:
```
User Input → main.handle_update_task()
→ task_manager.update_task()
→ storage.tasks (modified)
→ Return confirmation to User
```

### Toggle Complete Flow:
```
User Input → main.handle_toggle_complete()
→ task_manager.toggle_complete()
→ storage.tasks (modified)
→ Return confirmation to User
```

### Delete Task Flow:
```
User Input → main.handle_delete_task()
→ task_manager.delete_task()
→ storage.tasks (modified)
→ Return confirmation to User
```

## Implementation Phases

### Phase 1: Core Data Layer
- Implement `models.py` with Task dataclass
- Implement `storage.py` with in-memory storage
- Write unit tests for data layer

### Phase 2: Business Logic Layer
- Implement `task_manager.py` with all CRUD operations
- Add input validation and error handling
- Write unit tests for business logic

### Phase 3: User Interface Layer
- Implement `main.py` with CLI interface
- Create menu system and user interaction flows
- Integrate all components together

### Phase 4: Testing and Refinement
- Perform end-to-end testing
- Refine error handling and user experience
- Document any architectural decisions

## Dependencies

- Python 3.13+ (no external dependencies)
- Standard library only (dataclasses, datetime, typing, etc.)
- UV package manager for project setup

## Performance Considerations

- In-memory operations for instant response
- Efficient search algorithms for task retrieval
- Optimized data structures for common operations
- Memory usage optimized for up to 100 tasks

## Security Considerations

- Input validation to prevent injection attacks
- Sanitize user inputs before processing
- No external data sources to prevent XSS
- Secure data handling in memory