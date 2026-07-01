from datetime import date, datetime

from repositories.journal_repository import JournalRepository


class JournalService:
    VALID_STATUSES = ["Draft", "Posted"]

    def __init__(self, database):
        self.database = database

    def list_journal_entries(self, query="", entity_id=None, status="All"):
        session = self.database.get_session()
        try:
            repository = JournalRepository(session)
            return repository.search(query=query, entity_id=entity_id, status=status)
        finally:
            session.close()

    def get_journal_entry(self, journal_entry_id):
        session = self.database.get_session()
        try:
            repository = JournalRepository(session)
            return repository.get_by_id(journal_entry_id)
        finally:
            session.close()

    def count_journal_entries(self):
        session = self.database.get_session()
        try:
            repository = JournalRepository(session)
            return repository.count()
        finally:
            session.close()

    def create_journal_entry(self, entity_id, entry_date, memo="", reference="", status="Draft", lines=None):
        parsed_date = self._parse_date(entry_date)
        clean_lines = self._clean_lines(lines or [])
        self._validate(entity_id, parsed_date, status, clean_lines)

        session = self.database.get_session()
        try:
            repository = JournalRepository(session)
            return repository.create(
                entity_id=entity_id,
                entry_date=parsed_date,
                memo=memo.strip(),
                reference=reference.strip(),
                status=status,
                lines=clean_lines,
            )
        finally:
            session.close()

    def update_journal_entry(self, journal_entry_id, entity_id, entry_date, memo="", reference="", status="Draft", lines=None):
        parsed_date = self._parse_date(entry_date)
        clean_lines = self._clean_lines(lines or [])
        self._validate(entity_id, parsed_date, status, clean_lines)

        session = self.database.get_session()
        try:
            repository = JournalRepository(session)
            return repository.update(
                journal_entry_id=journal_entry_id,
                entity_id=entity_id,
                entry_date=parsed_date,
                memo=memo.strip(),
                reference=reference.strip(),
                status=status,
                lines=clean_lines,
            )
        finally:
            session.close()

    def delete_journal_entry(self, journal_entry_id):
        session = self.database.get_session()
        try:
            repository = JournalRepository(session)
            return repository.delete(journal_entry_id)
        finally:
            session.close()

    def post_journal_entry(self, journal_entry_id):
        session = self.database.get_session()
        try:
            repository = JournalRepository(session)
            entry = repository.get_by_id(journal_entry_id)

            if not entry:
                return None

            if entry.status == "Posted":
                raise ValueError("Journal entry is already posted.")

            if not entry.is_balanced():
                raise ValueError("Journal entry must balance before posting.")

            return repository.post(journal_entry_id)
        finally:
            session.close()

    def _parse_date(self, entry_date):
        if isinstance(entry_date, date):
            return entry_date

        if isinstance(entry_date, str):
            return datetime.strptime(entry_date, "%Y-%m-%d").date()

        raise ValueError("Invalid entry date.")

    def _clean_lines(self, lines):
        clean_lines = []

        for line in lines:
            account_id = line.get("account_id")
            debit = float(line.get("debit") or 0)
            credit = float(line.get("credit") or 0)
            memo = line.get("memo", "")

            clean_lines.append(
                {
                    "account_id": account_id,
                    "debit": debit,
                    "credit": credit,
                    "memo": memo.strip(),
                }
            )

        return clean_lines

    def _validate(self, entity_id, entry_date, status, lines):
        if not entity_id:
            raise ValueError("Entity is required.")

        if not entry_date:
            raise ValueError("Entry date is required.")

        if status not in self.VALID_STATUSES:
            raise ValueError("Invalid journal status.")

        if len(lines) < 2:
            raise ValueError("Journal entry requires at least two lines.")

        total_debits = round(sum(line["debit"] for line in lines), 2)
        total_credits = round(sum(line["credit"] for line in lines), 2)

        if total_debits <= 0 or total_credits <= 0:
            raise ValueError("Journal entry must contain debits and credits.")

        if total_debits != total_credits:
            raise ValueError("Journal entry must balance.")
