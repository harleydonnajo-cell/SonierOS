from models.account import Account
from models.journal import JournalEntry, JournalLine


class LedgerRepository:
    def __init__(self, session):
        self.session = session

    def posted_lines(self, account_id=None, entity_id=None):
        records = (
            self.session.query(JournalLine, JournalEntry, Account)
            .join(JournalEntry, JournalLine.journal_entry_id == JournalEntry.id)
            .join(Account, JournalLine.account_id == Account.id)
            .filter(JournalEntry.status == "Posted")
        )

        if account_id:
            records = records.filter(Account.id == account_id)

        if entity_id:
            records = records.filter(JournalEntry.entity_id == entity_id)

        return (
            records
            .order_by(JournalEntry.entry_date.asc(), JournalEntry.created_at.asc())
            .all()
        )

    def accounts(self, entity_id=None, status="Active"):
        records = self.session.query(Account)

        if entity_id:
            records = records.filter(Account.entity_id == entity_id)

        if status and status != "All":
            records = records.filter(Account.status == status)

        return records.order_by(Account.name.asc()).all()
