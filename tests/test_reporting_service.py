from uuid import uuid4

from core.database import DatabaseManager
from services.account_service import AccountService
from services.entity_service import EntityService
from services.journal_service import JournalService
from services.reporting_service import ReportingService


def test_reporting_service_generates_financial_reports():
    database = DatabaseManager()
    database.initialize()

    unique = str(uuid4())[:8]

    entity_service = EntityService(database)
    account_service = AccountService(database)
    journal_service = JournalService(database)
    reporting_service = ReportingService(database)

    entity = entity_service.create_entity(
        name=f"Reporting Test Entity {unique}",
        entity_type="LLC",
        tax_id="",
        status="Active",
        notes="",
    )

    cash = account_service.create_account(
        entity_id=entity.id,
        name=f"Reporting Cash {unique}",
        account_type="Asset",
        normal_balance="Debit",
        balance=0,
        status="Active",
    )

    income = account_service.create_account(
        entity_id=entity.id,
        name=f"Reporting Income {unique}",
        account_type="Income",
        normal_balance="Credit",
        balance=0,
        status="Active",
    )

    entry = journal_service.create_journal_entry(
        entity_id=entity.id,
        entry_date="2026-01-03",
        memo=f"Reporting test entry {unique}",
        reference=f"REPORT-{unique}",
        status="Draft",
        lines=[
            {"account_id": cash.id, "debit": 500, "credit": 0, "memo": "Cash received"},
            {"account_id": income.id, "debit": 0, "credit": 500, "memo": "Income earned"},
        ],
    )

    journal_service.post_journal_entry(entry.id)

    summary = reporting_service.financial_summary()
    income_statement = reporting_service.income_statement()

    assert summary["income"] >= 500
    assert income_statement["total_income"] >= 500
