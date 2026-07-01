# SonierOS Architecture

## Stack

- Python
- CustomTkinter
- SQLAlchemy
- SQLite
- Pytest
- GitHub

## Pattern

Model -> Repository -> Service -> UI Page/Dialog -> Tests

## Rules

- UI does not query database directly.
- Services hold business rules.
- Repositories hold database access.
- Tests verify services and core workflows.
