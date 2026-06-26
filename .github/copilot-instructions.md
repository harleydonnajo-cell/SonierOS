# GitHub Copilot Instructions for SonierOS

## Project Identity

SonierOS is a private business operating system desktop application.

It is designed to manage:

- private asset records
- blockchain-style audit trails
- document hashing and verification
- trust and entity records
- accounting ledgers
- certificates
- reports

This project must be built as a serious, modular, maintainable Python application.

## Core Rules

- Use Python 3.13.
- Use CustomTkinter for the desktop UI.
- Use SQLite for local storage.
- Use SQLAlchemy for database work.
- Use a plugin architecture.
- Keep each module isolated.
- Do not hard-code business logic into UI files.
- Prefer full-file clarity over clever code.
- Keep code readable for a non-expert owner/operator.

## Folder Rules

- `core/` contains app engine, logging, state, database connection, and plugin manager.
- `ui/` contains visual interface files only.
- `plugins/` contains feature modules.
- `data/` contains local database files.
- `logs/` contains logs.
- `resources/` contains icons, images, and themes.
- `docs/` contains project documentation.
- `.github/` contains GitHub and Copilot instructions.

## Plugin Rules

Each plugin should eventually include:

- `plugin.py`
- `models.py`
- `service.py`
- `ui.py`
- `README.md`

Plugins must not directly control the whole application.

## UI Rules

- Use a left sidebar navigation layout.
- Use a dashboard card system.
- Keep styling consistent.
- Avoid clutter.
- Prefer professional financial-software style.
- Use clear labels.
- Do not use childish or gimmicky UI.

## Database Rules

- SQLite is the default local database.
- All persistent data must go through database/repository logic.
- Do not store permanent data only in memory.
- Use migrations once schema grows.

## Blockchain Rules

The blockchain module is for tamper-evident records, not legal tender.

It should support:

- genesis block
- SHA-256 hashing
- previous hash linking
- validation
- asset/document event recording
- exportable audit trail

Do not claim blockchain records are automatically legally binding or bank-recognized.

## Coding Style

- Favor explicit names.
- Add comments where helpful.
- Avoid unnecessary complexity.
- Handle errors clearly.
- Keep functions reasonably short.
- Prefer dataclasses or simple classes where appropriate.

## Development Workflow

- Build one working milestone at a time.
- After each working milestone, commit to Git.
- Do not add large features until the foundation is stable.
- Keep README and docs updated.

## Current Version Goal

SonierOS v0.1.0 foundation should include:

- app shell
- dashboard
- sidebar
- status bar
- config
- logging
- SQLite connection
- plugin loader