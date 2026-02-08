---
id: 1
title: "Update constitution for Todo application"
stage: constitution
date: 2026-01-08
surface: agent
model: claude-sonnet-4-5-20250929
feature: "none"
branch: master
user: user
command: "/sp.constitution"
labels: ["constitution", "todo", "spec-driven-development"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - ".specify/memory/constitution.md"
tests: []
---

# PHR: Update constitution for Todo application

## Outcome
The project constitution has been updated to reflect the specific requirements for the Todo In-Memory Console Application as defined in Phase I. The generic template has been replaced with project-specific principles and constraints.

## Evaluation
The constitution now properly defines:
- Spec-Driven Development as mandatory
- No manual code writing requirement
- Simplicity-first approach
- Console application only constraint
- In-memory storage only requirement
- Python 3.13+ and uv package manager mandate
- Feature scope constraints
- Code quality and user interaction rules

## Prompt Text
```
# Phase I Constitution – Todo In-Memory Console Application

## 1. Purpose
The purpose of Phase I is to build a simple, reliable, and clean **in-memory Python console-based Todo application** using **Spec-Driven Development**.
This phase establishes the architectural and behavioral foundation for all future phases of the project.

---

## 2. Core Principles

### 2.1 Spec-Driven Development (Mandatory)
- All functionality **must originate from written specifications**.
- No feature may be implemented without a corresponding spec.
- If behavior is incorrect or incomplete, the **spec must be refined**, not the code.

### 2.2 No Manual Code Writing
- Claude Code is the only allowed mechanism for generating application code.
- Human involvement is limited to writing and refining the Constitution and specifications.

### 2.3 Simplicity First
- The system must remain intentionally simple.
- Over-engineering is strictly prohibited.
- No abstractions beyond what is required for clarity and correctness are allowed.

---

## 3. Scope Constraints (Strict)

### 3.1 Application Type
- The application **must be a command-line (console) application**.
- No graphical UI, web interface, API server, or background service is allowed.

### 3.2 Data Storage
- All tasks must be stored **in memory only**.
- No database, file storage, caching system, or external storage is allowed.
- All data is lost when the application exits.

### 3.3 Feature Scope
Only the following **Basic Level Todo features** are permitted in Phase I:

1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task as Complete / Incomplete

No additional features are allowed.

---

## 4. Technology Constraints

### 4.1 Programming Language
- Python **3.13 or newer** must be used.

### 4.2 Package and Environment Management
- The **`uv` package manager is mandatory** for:
  - Python environment management
  - Dependency installation
  - Virtual environment handling
- The use of `pip`, `pipenv`, `poetry`, `conda`, or any other package manager is **strictly prohibited**.

### 4.3 Tooling
- Claude Code must be used for all implementation work.
- Spec-Kit Plus conventions must be followed for all specifications.

---

## 5. Code Quality Rules

### 5.1 Project Structure
- The project must follow a clean and readable Python project structure.
- Core business logic must be separated from CLI input/output handling.

### 5.2 Readability
- Code must prioritize clarity over cleverness.
- Functions, variables, and modules must have meaningful and self-explanatory names.

### 5.3 Error Handling
- The application must handle invalid user input gracefully.
- The program must not crash due to incorrect or unexpected input.

---

## 6. User Interaction Rules

### 6.1 Task Identification
- Each task must have a unique identifier.
- Users must interact with tasks using these identifiers.

### 6.2 Console Behavior
- The application must clearly display available actions.
- Output must be human-readable, beginner-friendly, and consistent.

---

## 7. Testing Philosoph
```

## Response Text
The constitution template has been successfully updated with the specific details for the Todo In-Memory Console Application. The new constitution includes all required principles and constraints from the Phase I specification, with proper governance information including version 1.0.0 and today's date.