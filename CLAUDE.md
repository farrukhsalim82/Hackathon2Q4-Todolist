# Todo CLI - AI Agent Instructions

This document provides instructions for AI agents working on the Todo CLI project.

## Project Overview

Todo CLI is a simple in-memory todo command-line application built with Python 3.13+. It follows a layered architecture with clear separation of concerns.

## Architecture

The application consists of four main modules:

1. `models.py` - Contains the Task dataclass
2. `storage.py` - Handles in-memory storage of tasks
3. `task_manager.py` - Implements business logic for task operations
4. `main.py` - Provides the command-line interface

## Development Guidelines

- Follow PEP 8 style guidelines
- Use type hints for all function signatures
- Include docstrings for all functions and classes
- Implement proper error handling
- Validate all user inputs
- Follow the layered architecture pattern
- Maintain clean separation of concerns

## Task Implementation

When implementing new features or fixing bugs:

1. Refer to the specification document (specs/todo-cli/spec.md)
2. Follow the technical plan (specs/todo-cli/plan.md)
3. Update the tasks document if needed (specs/todo-cli/tasks.md)
4. Maintain the constitution principles (specify/memory/constitution.md)

## Testing

After implementing changes:
1. Test all 6 menu options manually
2. Verify all acceptance criteria still pass
3. Ensure the application runs without errors
4. Confirm proper error handling for invalid inputs