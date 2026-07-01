from sqlalchemy import or_

from models.account import Account


class AccountRepository:
    def __init__(self, session):
        self.session = session

    def list_all(self):
        return self.session.query(Account).order_by(Account.name.asc()).all()

    def list_by_entity(self, entity_id):
        return (
            self.session.query(Account)
            .filter(Account.entity_id == entity_id)
            .order_by(Account.name.asc())
            .all()
        )

    def search(self, query="", entity_id=None, account_type=None, status=None):
        records = self.session.query(Account)

        if entity_id:
            records = records.filter(Account.entity_id == entity_id)

        if query:
            pattern = f"%{query}%"
            records = records.filter(
                or_(
                    Account.name.ilike(pattern),
                    Account.account_type.ilike(pattern),
                    Account.normal_balance.ilike(pattern),
                    Account.status.ilike(pattern),
                )
            )

        if account_type and account_type != "All":
            records = records.filter(Account.account_type == account_type)

        if status and status != "All":
            records = records.filter(Account.status == status)

        return records.order_by(Account.name.asc()).all()

    def get_by_id(self, account_id):
        return self.session.query(Account).filter(Account.id == account_id).first()

    def create(
        self,
        entity_id,
        name,
        account_type,
        normal_balance,
        balance=0,
        status="Active",
    ):
        account = Account(
            entity_id=entity_id,
            name=name,
            account_type=account_type,
            normal_balance=normal_balance,
            balance=balance,
            status=status,
        )
        self.session.add(account)
        self.session.commit()
        self.session.refresh(account)
        return account

    def update(
        self,
        account_id,
        entity_id,
        name,
        account_type,
        normal_balance,
        balance=0,
        status="Active",
    ):
        account = self.get_by_id(account_id)

        if not account:
            return None

        account.entity_id = entity_id
        account.name = name
        account.account_type = account_type
        account.normal_balance = normal_balance
        account.balance = balance
        account.status = status

        self.session.commit()
        self.session.refresh(account)
        return account

    def delete(self, account_id):
        account = self.get_by_id(account_id)

        if not account:
            return False

        self.session.delete(account)
        self.session.commit()
        return True

    def count(self):
        return self.session.query(Account).count()