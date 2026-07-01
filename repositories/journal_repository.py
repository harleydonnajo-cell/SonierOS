from sqlalchemy.orm import selectinload

from models.account import Account
from models.journal import JournalEntry, JournalLine


class JournalRepository:
    def __init__(self, session):
        self.session = session

    def list_all(self):
        return (
            self.session.query(JournalEntry)
            .options(selectinload(JournalEntry.lines))
            .order_by(JournalEntry.entry_date.desc(), JournalEntry.created_at.desc())
            .all()
        )

    def search(self, query="", entity_id=None, status=None):
        records = self.session.query(JournalEntry).options(selectinload(JournalEntry.lines))

        if entity_id:
            records = records.filter(JournalEntry.entity_id == entity_id)

        if status and status != "All":
            records = records.filter(JournalEntry.status == status)

        if query:
            pattern = f"%{query}%"
            records = records.filter(
                (JournalEntry.memo.ilike(pattern))
                | (JournalEntry.reference.ilike(pattern))
                | (JournalEntry.status.ilike(pattern))
            )

        return records.order_by(JournalEntry.entry_date.desc(), JournalEntry.created_at.desc()).all()

    def get_by_id(self, journal_entry_id):
        return (
            self.session.query(JournalEntry)
            .options(selectinload(JournalEntry.lines))
            .filter(JournalEntry.id == journal_entry_id)
            .first()
        )

    def create(self, entity_id, entry_date, memo="", reference="", status="Draft", lines=None):
        journal_entry = JournalEntry(
            entity_id=entity_id,
            entry_date=entry_date,
            memo=memo,
            reference=reference,
            status=status,
        )

        for line in lines or []:
            journal_entry.lines.append(
                JournalLine(
                    account_id=line["account_id"],
                    debit=line.get("debit", 0),
                    credit=line.get("credit", 0),
                    memo=line.get("memo", ""),
                )
            )

        self.session.add(journal_entry)
        self.session.commit()

        return self.get_by_id(journal_entry.id)

    def update(self, journal_entry_id, entity_id, entry_date, memo="", reference="", status="Draft", lines=None):
        journal_entry = self.get_by_id(journal_entry_id)

        if not journal_entry:
            return None

        journal_entry.entity_id = entity_id
        journal_entry.entry_date = entry_date
        journal_entry.memo = memo
        journal_entry.reference = reference
        journal_entry.status = status

        journal_entry.lines.clear()

        for line in lines or []:
            journal_entry.lines.append(
                JournalLine(
                    account_id=line["account_id"],
                    debit=line.get("debit", 0),
                    credit=line.get("credit", 0),
                    memo=line.get("memo", ""),
                )
            )

        self.session.commit()

        return self.get_by_id(journal_entry.id)

    def delete(self, journal_entry_id):
        journal_entry = self.get_by_id(journal_entry_id)

        if not journal_entry:
            return False

        self.session.delete(journal_entry)
        self.session.commit()
        return True

    def count(self):
        return self.session.query(JournalEntry).count()

    def post(self, journal_entry_id):
        journal_entry = self.get_by_id(journal_entry_id)

        if not journal_entry:
            return None

        journal_entry.status = "Posted"

        for line in journal_entry.lines:
            account = self.session.query(Account).filter(Account.id == line.account_id).first()

            if not account:
                continue

            debit = float(line.debit or 0)
            credit = float(line.credit or 0)
            balance = float(account.balance or 0)

            if account.normal_balance == "Debit":
                balance = balance + debit - credit
            else:
                balance = balance - debit + credit

            account.balance = balance

        self.session.commit()

        return self.get_by_id(journal_entry.id)
