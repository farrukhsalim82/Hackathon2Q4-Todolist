# Todo CLI Constitution

## Project Overview
**Project Name:** Todo CLI (Phase 1)  
**Tech Stack:** Python 3.13+, UV package manager

## Core Principles

### 1. Clean Code
- Follow PEP 8 style guidelines
- Use type hints for all function signatures
- Maintain clear, descriptive function and variable names
- Write concise, single-purpose functions

### 2. Architecture
- Implement simple, in-memory storage using Python lists/dicts
- Design a layered architecture with clear separation of concerns
- Maintain a lightweight codebase without unnecessary complexity

### 3. No External Dependencies
- Use only Python standard library (no databases, no frameworks)
- Avoid adding any third-party packages
- Keep the application self-contained and portable

### 4. User Experience
- Provide clear command prompts with numbered menu options
- Implement helpful error messages that guide users
- Create an intuitive and easy-to-use interface
- Ensure consistent behavior across all commands

### 5. Data Structure
- Each task must have: id (auto-increment), title, description, status (pending/completed), created_at
- Implement proper data validation for all task fields
- Maintain data integrity throughout all operations

### 6. Code Organization
- Separate concerns into distinct layers: data layer, business logic, UI layer
- Use modules to organize related functionality
- Maintain clear interfaces between different components

### 7. Input Validation
- Validate all user inputs before processing
- Implement proper error handling for invalid inputs
- Provide clear feedback when validation fails

### 8. Error Handling
- Implement graceful error handling throughout the application
- Never allow the application to crash due to user input
- Log errors appropriately for debugging purposes

## Technical Architecture Decisions

### Data Model
- Use dataclasses for Task model to provide structure and type safety
- Implement proper initialization and validation within dataclasses

### Command Routing
- Use match/case statements for command routing (Python 3.10+)
- Implement a clear command pattern for all user interactions

### Data Storage
- Store tasks in a global list (in-memory)
- Implement proper synchronization if needed for future multi-threading

### Timestamps
- Use datetime for timestamps to track task creation and modification
- Store timestamps in UTC for consistency

### CLI Interface
- Implement a menu-driven interface with numbered options
- Provide clear navigation and command options
- Support both interactive and command-line argument modes

## Data Structure Requirements

### Task Model
Each task must contain:
- `id`: Auto-incrementing integer identifier
- `title`: String representing the task title (required)
- `description`: Optional string with task details
- `status`: Enum with values "pending" or "completed"
- `created_at`: Datetime object with timestamp of creation

### Validation Rules
- Title must not be empty
- ID must be unique within the application
- Status must be one of the allowed values
- Created timestamp must be set at task creation

## Code Organization Principles

### Layered Architecture
1. **Data Layer**: Handle data structures, storage, and persistence
2. **Business Logic Layer**: Implement core functionality and validation
3. **UI Layer**: Manage user interactions and command processing

### Module Structure
- `models.py`: Define dataclasses and data structures
- `storage.py`: Handle in-memory storage operations
- `business.py`: Implement business logic and validation
- `ui.py`: Manage user interface and command routing
- `main.py`: Entry point and application orchestration

### Naming Conventions
- Use descriptive names for functions, variables, and classes
- Follow PEP 8 naming conventions
- Use consistent prefixes for related functionality

## Performance Requirements

### Response Time
- Achieve instant response time for all in-memory operations
- Ensure UI updates are immediate and responsive
- Optimize for minimal latency in all user interactions

### Scalability
- Handle up to 100 tasks efficiently without performance degradation
- Maintain consistent performance as task count increases
- Optimize data access patterns for common operations

### Resource Usage
- Minimize memory consumption for in-memory storage
- Optimize CPU usage for all operations
- Maintain efficient data structures for common operations

## Development Constraints

### Coding Standards
- No manual coding allowed - use AI-assisted development tools
- Follow spec-driven development methodology
- Generate all code from specifications and requirements

### Quality Assurance
- Implement comprehensive error handling
- Include proper type hints throughout the codebase
- Follow established Python best practices

### Documentation
- Maintain clear documentation for all components
- Include usage examples and command references
- Document all architectural decisions and trade-offs

## Acceptance Criteria

### Functional Requirements
- [ ] Users can add new tasks with title and optional description
- [ ] Users can view all tasks with their status and creation time
- [ ] Users can mark tasks as completed
- [ ] Users can delete tasks
- [ ] Users can clear all completed tasks
- [ ] Application provides clear menu navigation

### Non-Functional Requirements
- [ ] Application follows all specified principles and constraints
- [ ] Code is properly organized according to architecture
- [ ] All user inputs are validated
- [ ] Error handling is implemented throughout
- [ ] Performance requirements are met
- [ ] Application does not crash under normal usage

This constitution serves as the foundational document for the Todo CLI application, guiding all development decisions and ensuring consistency in implementation.