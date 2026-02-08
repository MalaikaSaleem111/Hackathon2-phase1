<!--
Sync Impact Report:
- Version change: N/A → 1.0.0 (initial project constitution)
- Added sections: All principles specific to Todo In-Memory Console Application
- Templates requiring updates: N/A (this is the initial constitution)
- Follow-up TODOs: None
-->
# Todo In-Memory Console Application Constitution

## Core Principles

### Spec-Driven Development (Mandatory)
All functionality must originate from written specifications. No feature may be implemented without a corresponding spec. If behavior is incorrect or incomplete, the spec must be refined, not the code.

### No Manual Code Writing
Claude Code is the only allowed mechanism for generating application code. Human involvement is limited to writing and refining the Constitution and specifications.

### Simplicity First
The system must remain intentionally simple. Over-engineering is strictly prohibited. No abstractions beyond what is required for clarity and correctness are allowed.

### Console Application Only
The application must be a command-line (console) application. No graphical UI, web interface, API server, or background service is allowed.

### In-Memory Storage Only
All tasks must be stored in memory only. No database, file storage, caching system, or external storage is allowed. All data is lost when the application exits.

### Python 3.13+ with uv Package Manager
Python 3.13 or newer must be used. The uv package manager is mandatory for Python environment management, dependency installation, and virtual environment handling. The use of pip, pipenv, poetry, conda, or any other package manager is strictly prohibited.

## Feature Scope Constraints
Only Basic Level Todo features are permitted: Add Task, View Task List, Update Task, Delete Task, Mark Task as Complete/Incomplete. No additional features are allowed.

## Code Quality and User Interaction Rules
Core business logic must be separated from CLI input/output handling. Code must prioritize clarity over cleverness. Functions, variables, and modules must have meaningful and self-explanatory names. The application must handle invalid user input gracefully. Each task must have a unique identifier, and users must interact with tasks using these identifiers. Output must be human-readable, beginner-friendly, and consistent.

## Governance
Constitution supersedes all other practices. All implementation must follow Spec-Driven Development. Amendments require documentation and approval.

**Version**: 1.0.0 | **Ratified**: 2026-01-08 | **Last Amended**: 2026-01-08