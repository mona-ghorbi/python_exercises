# Smart Task Manager

#### CS50P Final Project

#### Video Demo:

#### Description:

Smart Task Manager is a command-line application developed in Python as my final project for Harvard University's CS50's Introduction to Programming with Python (CS50P).

## Introduction

The application helps users organize their daily tasks, track their progress, and manage deadlines. Users can create, edit, delete, filter, and sort tasks, as well as monitor their productivity through statistics and weekly reports.

It also includes a smart suggestion feature that highlights tasks that may require attention based on their deadlines.

Task information is stored in a JSON file, allowing data to persist between program sessions.

## Features

### 1. Task Management

- Add new tasks with a title, priority, category, and optional due date.
- Edit existing task details.
- Delete tasks after confirmation.
- Automatically assign a unique ID to each task.
- Validate user input before saving changes.

Default values are used when priority or category is not specified:

- **Priority:** Medium
- **Category:** Personal

### 2. Task Filtering and Sorting

Users can view and filter tasks by:

- Today's tasks
- Upcoming tasks
- Overdue tasks
- Tasks without a due date
- Priority
- Category

Tasks can also be sorted by due date and priority. When tasks have the same due date, higher-priority tasks appear first.

### 3. Task Status Tracking

Each task can have one of three statuses:

- To Do
- In Progress
- Done

When a task is marked as Done, the user must provide a completion date. The application validates the date and prevents future completion dates.

### 4. Task Statistics

The application displays useful productivity statistics, including:

- Total number of tasks
- Completed tasks
- Remaining tasks
- Task completion percentage

A progress bar provides a simple visual representation of overall task completion.

### 5. Weekly Report

The weekly report summarizes tasks completed during the most recent seven days, including the current day.

Completed tasks are grouped into Personal and Work categories to make recent progress easier to review.

### 6. Smart Task Suggestions

The application suggests up to three tasks that may need attention.

Suggestions follow this priority order:

1. Overdue tasks
2. Upcoming tasks
3. Tasks without a due date

This feature helps users identify tasks that may require attention first.

### 7. Data Persistence and Validation

Task information is stored in `tasks.json` using Python's built-in `json` module.

The application validates task information, including titles, priorities, categories, dates, statuses, and IDs. It also checks the structure of stored JSON data before using it.

If the task file cannot be accessed or contains invalid JSON data, the application displays an appropriate error message.

## Design and Implementation

The project is implemented in Python and uses built-in modules:

- **json:** For loading and saving task data.
- **datetime:** For date validation, deadline calculations, filtering, and weekly reports.

The application is organized into separate groups of functions:

- Data management
- Task management
- Filtering and sorting
- Statistics and reporting
- Command-line user interface

This structure separates the application's main logic from user interaction, making the code easier to understand, maintain, and test.
JSON was chosen for data storage because it is lightweight, easy to read, and supported by Python's built-in libraries. A command-line interface was selected to keep the application simple and allow users to interact with its features directly through the terminal.

## Project Files

- `project.py` — Contains the main application, task management functions, and command-line interface.
- `test_project.py` — Contains 29 automated tests written with pytest.
- `tasks.json` — Stores task information and is created automatically when needed.

## Conclusion

Smart Task Manager demonstrates the use of Python programming concepts to build a practical command-line application.

Through this project, I applied concepts such as functions, data structures, input validation, exception handling, file operations, JSON data storage, date handling, and automated testing.

Developing this application helped me understand how to organize a larger Python program into smaller, reusable functions and build a more structured and maintainable project.