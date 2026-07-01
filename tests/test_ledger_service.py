from uuid import uuid4

from core.database import DatabaseManager
from services.account_service import AccountService
from services.entity_service import EntityService
from services.journal_service import JournalService
from services.ledger_service import LedgerService


def test_ledger_and_trial_balance_from_posted_entry():
    database = DatabaseManager()
    database.initialize()

    unique = str(uuid4())[:8]
    reference = f"LEDGER-{unique}"

    entity_service = EntityService(database)
    account_service = AccountService(database)
    journal_service = JournalService(database)
    ledger_service = LedgerService(database)

    entity = entity_service.create_entity(
        name=f"Ledger Test Entity {unique}",
        entity_type="LLC",
        tax_id="",
        status="Active",
        notes="",
    )

    cash = account_service.create_account(
        entity_id=entity.id,
        name=f"Ledger Test Cash {unique}",
        account_type="Asset",
        normal_balance="Debit",
        balance=0,
        status="Active",
    )

    income = account_service.create_account(
        entity_id=entity.id,
        name=f"Ledger Test Income {unique}",
        account_type="Income",
        normal_balance="Credit",
        balance=0,
        status="Active",
    )

    entry = journal_service.create_journal_entry(
        entity_id=entity.id,
        entry_date="2026-01-02",
        memo=f"Ledger test entry {unique}",
        reference=reference,
        status="Draft",
        lines=[
            {"account_id": cash.id, "debit": 250, "credit": 0, "memo": "Cash received"},
            {"account_id": income.id, "debit": 0, "credit": 250, "memo": "Income earned"},
        ],
    )

    journal_service.post_journal_entry(entry.id)

    ledger_rows = ledger_service.get_general_ledger()
    matching_rows = [row for row in ledger_rows if row["reference"] == reference]

    assert len(matching_rows) == 2

    trial_balance = ledger_service.get_trial_balance()

    assert trial_balance["balanced"] is True
    assert trial_balance["total_debits"] == trial_balance["total_credits"]
