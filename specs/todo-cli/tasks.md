# Todo CLI - Atomic, Testable Tasks

## Task Breakdown

### T-001: Setup Project Structure
**Description:** Initialize Python project with UV and create folder structure
**Preconditions:** UV installed, Python 3.13+ available
**Outputs:** 
- pyproject.toml configured
- src/ folder with __init__.py
- specs/ folder created
- README.md created
- CLAUDE.md created
**Artifacts:** Project root files
**Reference:** Plan §Project Structure
**Test:** Project structure is created with all required files and folders

---

### T-002: Implement Task Data Model
**Description:** Create Task dataclass in models.py
**Preconditions:** T-001 complete
**Outputs:**
- models.py with Task dataclass
- Fields: id, title, description, completed, created_at
- Type hints included
**Artifacts:** src/models.py
**Reference:** Plan §1, Specify §R1
**Test:** Task object can be created with all fields

---

### T-003: Implement In-Memory Storage
**Description:** Create storage module with global task list
**Preconditions:** T-002 complete
**Outputs:**
- storage.py with tasks list and next_id counter
- Module-level variables for state
**Artifacts:** src/storage.py
**Reference:** Plan §2
**Test:** Can import and access tasks list

---

### T-004: Implement Add Task Function
**Description:** Create add_task() in task_manager.py
**Preconditions:** T-002, T-003 complete
**Outputs:**
- task_manager.py with add_task() function
- Title validation (1-200 chars)
- Auto-increment ID
- Append to storage
**Artifacts:** src/task_manager.py
**Reference:** Plan §3.add_task, Specify §R1, §Journey 1
**Test:** add_task("Test", "Desc") creates and returns Task

---

### T-005: Implement Get All Tasks Function
**Description:** Create get_all_tasks() in task_manager.py
**Preconditions:** T-003 complete
**Outputs:**
- get_all_tasks() returns sorted task list
**Artifacts:** src/task_manager.py
**Reference:** Plan §3.get_all_tasks, Specify §R2
**Test:** Returns empty list when no tasks, returns all tasks when populated

---

### T-006: Implement Get Task By ID Function
**Description:** Create get_task_by_id() in task_manager.py
**Preconditions:** T-003 complete
**Outputs:**
- get_task_by_id(id) returns Task or None
- Linear search implementation
**Artifacts:** src/task_manager.py
**Reference:** Plan §3.get_task_by_id
**Test:** Returns correct task for valid ID, None for invalid ID

---

### T-007: Implement Update Task Function
**Description:** Create update_task() in task_manager.py
**Preconditions:** T-006 complete
**Outputs:**
- update_task() updates title and/or description
- Returns success boolean
**Artifacts:** src/task_manager.py
**Reference:** Plan §3.update_task, Specify §R3, §Journey 3
**Test:** Updates task fields, returns False for invalid ID

---

### T-008: Implement Toggle Complete Function
**Description:** Create toggle_complete() in task_manager.py
**Preconditions:** T-006 complete
**Outputs:**
- toggle_complete() flips completed status
- Returns success boolean
**Artifacts:** src/task_manager.py
**Reference:** Plan §3.toggle_complete, Specify §R4, §Journey 4
**Test:** Toggles status, returns False for invalid ID

---

### T-009: Implement Delete Task Function
**Description:** Create delete_task() in task_manager.py
**Preconditions:** T-006 complete
**Outputs:**
- delete_task() removes task from list
- Returns success boolean
**Artifacts:** src/task_manager.py
**Reference:** Plan §3.delete_task, Specify §R5, §Journey 5
**Test:** Deletes task, returns False for invalid ID

---

### T-010: Implement Display Menu Function
**Description:** Create display_menu() in main.py
**Preconditions:** T-001 complete
**Outputs:**
- Prints formatted menu with options 1-6
**Artifacts:** src/main.py
**Reference:** Plan §4.display_menu, Specify §R6
**Test:** Output shows all 6 menu options

---

### T-011: Implement Display Tasks Function
**Description:** Create display_tasks() in main.py
**Preconditions:** T-002 complete
**Outputs:**
- Formatted task list display
- Uses ✓ and ⚬ symbols
- Shows "No tasks found" when empty
**Artifacts:** src/main.py
**Reference:** Plan §4.display_tasks, Specify §R2, §Journey 2
**Test:** Displays tasks correctly, handles empty list

---

### T-012: Implement Get User Choice Function
**Description:** Create get_user_choice() in main.py
**Preconditions:** T-010 complete
**Outputs:**
- Prompts for menu selection
- Validates input 1-6
- Returns integer choice
**Artifacts:** src/main.py
**Reference:** Plan §4.get_user_choice
**Test:** Returns valid choice, rejects invalid input

---

### T-013: Implement Add Task Handler
**Description:** Create handle_add_task() in main.py
**Preconditions:** T-004 complete
**Outputs:**
- Prompts for title and description
- Calls task_manager.add_task()
- Shows confirmation message
**Artifacts:** src/main.py
**Reference:** Plan §4.handle_add_task, Specify §Journey 1, §AC1
**Test:** User can add task through CLI

---

### T-014: Implement View Tasks Handler
**Description:** Create handle_view_tasks() in main.py
**Preconditions:** T-005, T-011 complete
**Outputs:**
- Calls get_all_tasks()
- Calls display_tasks()
**Artifacts:** src/main.py
**Reference:** Plan §4.handle_view_tasks, Specify §Journey 2, §AC2
**Test:** Displays all tasks or "No tasks found"

---

### T-015: Implement Update Task Handler
**Description:** Create handle_update_task() in main.py
**Preconditions:** T-007, T-011 complete
**Outputs:**
- Shows tasks, prompts for ID
- Prompts for new values
- Shows current values
- Calls update_task()
**Artifacts:** src/main.py
**Reference:** Plan §4.handle_update_task, Specify §Journey 3, §AC3
**Test:** User can update task through CLI

---

### T-016: Implement Toggle Complete Handler
**Description:** Create handle_toggle_complete() in main.py
**Preconditions:** T-008, T-011 complete
**Outputs:**
- Shows tasks, prompts for ID
- Calls toggle_complete()
- Shows confirmation
**Artifacts:** src/main.py
**Reference:** Plan §4.handle_toggle_complete, Specify §Journey 4, §AC4
**Test:** User can mark task complete/pending

---

### T-017: Implement Delete Task Handler
**Description:** Create handle_delete_task() in main.py
**Preconditions:** T-009, T-011 complete
**Outputs:**
- Shows tasks, prompts for ID
- Asks for confirmation (Y/N)
- Calls delete_task()
- Shows result
**Artifacts:** src/main.py
**Reference:** Plan §4.handle_delete_task, Specify §Journey 5, §AC5
**Test:** User can delete task with confirmation

---

### T-018: Implement Main Loop
**Description:** Create main() function with menu loop
**Preconditions:** T-010 through T-017 complete
**Outputs:**
- Infinite loop with menu display
- Route user choice to handlers
- Exit on choice 6
- Handle invalid choices
**Artifacts:** src/main.py
**Reference:** Plan §4.main, Specify §R6, §AC8
**Test:** Application runs, loops until exit

---

### T-019: Add Entry Point
**Description:** Add if __name__ == "__main__" block
**Preconditions:** T-018 complete
**Outputs:**
- Entry point calls main()
**Artifacts:** src/main.py
**Reference:** Plan §4
**Test:** python src/main.py runs application

---

### T-020: Write Documentation
**Description:** Complete README.md and CLAUDE.md
**Preconditions:** All other tasks complete
**Outputs:**
- README.md with setup instructions, features, usage
- CLAUDE.md with AI agent instructions
**Artifacts:** README.md, CLAUDE.md
**Reference:** Hackathon requirements
**Test:** Documentation is clear and complete