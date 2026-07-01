from repositories.ledger_repository import LedgerRepository


class LedgerService:
    def __init__(self, database):
        self.database = database

    def get_general_ledger(self, account_id=None, entity_id=None):
        session = self.database.get_session()
        try:
            repository = LedgerRepository(session)
            rows = repository.posted_lines(account_id=account_id, entity_id=entity_id)

            ledger_rows = []
            running_balances = {}

            for journal_line, journal_entry, account in rows:
                account_key = account.id
                previous_balance = running_balances.get(account_key, 0.0)

                debit = float(journal_line.debit or 0)
                credit = float(journal_line.credit or 0)

                if account.normal_balance == "Debit":
                    running_balance = previous_balance + debit - credit
                else:
                    running_balance = previous_balance - debit + credit

                running_balances[account_key] = running_balance

                ledger_rows.append(
                    {
                        "date": journal_entry.entry_date,
                        "entity_id": journal_entry.entity_id,
                        "account_id": account.id,
                        "account_name": account.name,
                        "account_type": account.account_type,
                        "normal_balance": account.normal_balance,
                        "reference": journal_entry.reference or "",
                        "memo": journal_line.memo or journal_entry.memo or "",
                        "debit": debit,
                        "credit": credit,
                        "running_balance": running_balance,
                    }
                )

            return ledger_rows
        finally:
            session.close()

    def get_trial_balance(self, entity_id=None):
        session = self.database.get_session()
        try:
            repository = LedgerRepository(session)
            accounts = repository.accounts(entity_id=entity_id, status="Active")
            rows = repository.posted_lines(entity_id=entity_id)

            balances = {account.id: 0.0 for account in accounts}

            for journal_line, journal_entry, account in rows:
                debit = float(journal_line.debit or 0)
                credit = float(journal_line.credit or 0)

                if account.normal_balance == "Debit":
                    balances[account.id] = balances.get(account.id, 0.0) + debit - credit
                else:
                    balances[account.id] = balances.get(account.id, 0.0) - debit + credit

            trial_rows = []
            total_debits = 0.0
            total_credits = 0.0

            for account in accounts:
                balance = round(balances.get(account.id, 0.0), 2)

                debit_balance = 0.0
                credit_balance = 0.0

                if account.normal_balance == "Debit":
                    if balance >= 0:
                        debit_balance = balance
                    else:
                        credit_balance = abs(balance)
                else:
                    if balance >= 0:
                        credit_balance = balance
                    else:
                        debit_balance = abs(balance)

                total_debits += debit_balance
                total_credits += credit_balance

                trial_rows.append(
                    {
                        "account_id": account.id,
                        "account_name": account.name,
                        "account_type": account.account_type,
                        "normal_balance": account.normal_balance,
                        "debit_balance": debit_balance,
                        "credit_balance": credit_balance,
                    }
                )

            return {
                "rows": trial_rows,
                "total_debits": round(total_debits, 2),
                "total_credits": round(total_credits, 2),
                "balanced": round(total_debits, 2) == round(total_credits, 2),
            }
        finally:
            session.close()
