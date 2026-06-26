# SonierOS Master Blueprint

## 1. Project Mission

SonierOS is a private business operating system designed to help manage records, assets, documents, ledgers, trusts, entities, certificates, and tamper-evident audit trails from one desktop application.

The system is local-first, meaning the user's records remain on the user's machine unless cloud features are intentionally added later.

SonierOS is not designed to create legal tender or replace regulated banking systems. Its blockchain module is designed for private record integrity, audit trails, and verification.

---

## 2. Product Vision

SonierOS should become one integrated command center for:

- private asset registration
- blockchain-style audit records
- document hashing and verification
- trust and entity management
- accounting ledgers
- certificate generation
- reports and exports
- audit trails
- future AI-assisted workflows

The goal is to create software that feels organized, professional, and useful every day.

---

## 3. Core Principles

- Local-first
- Modular
- Plugin-based
- Easy to understand
- Professional interface
- Audit-friendly
- Data persistence through SQLite
- Clear separation between UI, services, and data
- Every milestone must leave the app runnable

---

## 4. Architecture Overview

SonierOS uses a plugin architecture.

Core application responsibilities:

- application startup
- global state
- logging
- configuration
- database connection
- plugin discovery
- main UI shell

Plugin responsibilities:

- feature-specific logic
- feature-specific UI
- feature-specific database models
- feature-specific services

Major planned plugins:

- blockchain
- assets
- documents
- accounting
- trusts
- certificates

---

## 5. Folder Structure

```text
SonierOS/
├── .github/
│   └── copilot-instructions.md
├── docs/
│   ├── SONIEROS.md
│   ├── ARCHITECTURE.md
│   ├── ROADMAP.md
│   ├── CHANGELOG.md
│   └── USER_GUIDE.md
├── core/
│   ├── app.py
│   ├── app_state.py
│   ├── database.py
│   ├── logger.py
│   └── plugin_manager.py
├── ui/
│   ├── dashboard.py
│   ├── sidebar.py
│   ├── statusbar.py
│   ├── theme.py
│   └── widgets/
├── plugins/
│   ├── blockchain/
│   ├── assets/
│   ├── documents/
│   ├── accounting/
│   ├── trusts/
│   └── certificates/
├── resources/
│   ├── icons/
│   ├── images/
│   └── themes/
├── data/
├── logs/
├── bootstrap.py
├── config.py
├── main.py
├── requirements.txt
├── README.md
└── LICENSE