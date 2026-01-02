# Todo CLI

A simple in-memory todo CLI application built with Python.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks with their status and creation date
- Update existing tasks
- Mark tasks as complete/incomplete
- Delete tasks
- Clean, intuitive command-line interface

## Setup

1. Make sure you have Python 3.13+ installed
2. Install the project dependencies: `uv sync`
3. Run the application: `uv run python src/main.py`

## Usage

The application provides a menu-driven interface:

1. Add Task - Create a new task
2. View Tasks - See all your tasks
3. Update Task - Modify an existing task
4. Mark Task Complete/Pending - Toggle task status
5. Delete Task - Remove a task
6. Exit - Quit the application

## Development

This project follows a layered architecture:
- `models.py` - Data models
- `storage.py` - In-memory storage
- `task_manager.py` - Business logic
- `main.py` - User interface"# Hackathon2Q4-Todolist" 
