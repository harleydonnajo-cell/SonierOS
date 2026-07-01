from repositories.account_repository import AccountRepository


class AccountService:
    ACCOUNT_TYPES = [
        "Asset",
        "Liability",
        "Equity",
        "Income",
        "Expense",
    ]

    NORMAL_BALANCES = [
        "Debit",
        "Credit",
    ]

    VALID_STATUSES = [
        "Active",
        "Inactive",
        "Archived",
    ]

    def __init__(self, database):
        self.database = database

    def list_accounts(
        self,
        query="",
        entity_id=None,
        account_type="All",
        status="All",
    ):
        session = self.database.get_session()
        try:
            repository = AccountRepository(session)
            return repository.search(
                query=query,
                entity_id=entity_id,
                account_type=account_type,
                status=status,
            )
        finally:
            session.close()

    def get_account(self, account_id):
        session = self.database.get_session()
        try:
            repository = AccountRepository(session)
            return repository.get_by_id(account_id)
        finally:
            session.close()

    def count_accounts(self):
        session = self.database.get_session()
        try:
            repository = AccountRepository(session)
            return repository.count()
        finally:
            session.close()

    def create_account(
        self,
        entity_id,
        name,
        account_type,
        normal_balance,
        balance=0,
        status="Active",
    ):
        self._validate(name, account_type, normal_balance, status)

        session = self.database.get_session()
        try:
            repository = AccountRepository(session)
            return repository.create(
                entity_id=entity_id,
                name=name.strip(),
                account_type=account_type,
                normal_balance=normal_balance,
                balance=balance,
                status=status,
            )
        finally:
            session.close()

    def update_account(
        self,
        account_id,
        entity_id,
        name,
        account_type,
        normal_balance,
        balance=0,
        status="Active",
    ):
        self._validate(name, account_type, normal_balance, status)

        session = self.database.get_session()
        try:
            repository = AccountRepository(session)
            return repository.update(
                account_id=account_id,
                entity_id=entity_id,
                name=name.strip(),
                account_type=account_type,
                normal_balance=normal_balance,
                balance=balance,
                status=status,
            )
        finally:
            session.close()

    def delete_account(self, account_id):
        session = self.database.get_session()
        try:
            repository = AccountRepository(session)
            return repository.delete(account_id)
        finally:
            session.close()

    def _validate(self, name, account_type, normal_balance, status):
        if not name.strip():
            raise ValueError("Account name is required.")

        if account_type not in self.ACCOUNT_TYPES:
            raise ValueError("Invalid account type.")

        if normal_balance not in self.NORMAL_BALANCES:
            raise ValueError("Invalid normal balance.")

        if status not in self.VALID_STATUSES:
            raise ValueError("Invalid status.")