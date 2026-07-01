from uuid import uuid4

from core.database import DatabaseManager
from services.account_service import AccountService
from services.entity_service import EntityService
from services.journal_service import JournalService


def test_journal_entry_balances_and_posts():
    database = DatabaseManager()
    database.initialize()

    unique = str(uuid4())[:8]

    entity_service = EntityService(database)
    account_service = AccountService(database)
    journal_service = JournalService(database)

    entity = entity_service.create_entity(
        name=f"Journal Test Entity {unique}",
        entity_type="LLC",
        tax_id="",
        status="Active",
        notes="",
    )

    cash = account_service.create_account(
        entity_id=entity.id,
        name=f"Journal Test Cash {unique}",
        account_type="Asset",
        normal_balance="Debit",
        balance=0,
        status="Active",
    )

    income = account_service.create_account(
        entity_id=entity.id,
        name=f"Journal Test Income {unique}",
        account_type="Income",
        normal_balance="Credit",
        balance=0,
        status="Active",
    )

    entry = journal_service.create_journal_entry(
        entity_id=entity.id,
        entry_date="2026-01-01",
        memo=f"Test balanced journal entry {unique}",
        reference=f"TEST-JE-{unique}",
        status="Draft",
        lines=[
            {
                "account_id": cash.id,
                "debit": 100,
                "credit": 0,
                "memo": "Cash received",
            },
            {
                "account_id": income.id,
                "debit": 0,
                "credit": 100,
                "memo": "Income earned",
            },
        ],
    )

    assert entry.is_balanced() is True
    assert entry.status == "Draft"

    posted = journal_service.post_journal_entry(entry.id)
    assert posted.status == "Posted"
