from services.ledger_service import LedgerService


class ReportingService:
    def __init__(self, database):
        self.database = database
        self.ledger_service = LedgerService(database)

    def financial_summary(self, entity_id=None):
        trial_balance = self.ledger_service.get_trial_balance(entity_id=entity_id)

        totals = {
            "assets": 0.0,
            "liabilities": 0.0,
            "equity": 0.0,
            "income": 0.0,
            "expenses": 0.0,
        }

        for row in trial_balance["rows"]:
            account_type = row["account_type"]
            debit_balance = float(row["debit_balance"] or 0)
            credit_balance = float(row["credit_balance"] or 0)

            if account_type == "Asset":
                totals["assets"] += debit_balance - credit_balance
            elif account_type == "Liability":
                totals["liabilities"] += credit_balance - debit_balance
            elif account_type == "Equity":
                totals["equity"] += credit_balance - debit_balance
            elif account_type == "Income":
                totals["income"] += credit_balance - debit_balance
            elif account_type == "Expense":
                totals["expenses"] += debit_balance - credit_balance

        net_income = totals["income"] - totals["expenses"]

        return {
            "assets": round(totals["assets"], 2),
            "liabilities": round(totals["liabilities"], 2),
            "equity": round(totals["equity"], 2),
            "income": round(totals["income"], 2),
            "expenses": round(totals["expenses"], 2),
            "net_income": round(net_income, 2),
            "trial_balance": trial_balance,
        }

    def balance_sheet(self, entity_id=None):
        trial_balance = self.ledger_service.get_trial_balance(entity_id=entity_id)

        assets = []
        liabilities = []
        equity = []

        for row in trial_balance["rows"]:
            amount = self._statement_amount(row)

            if row["account_type"] == "Asset":
                assets.append({**row, "amount": amount})
            elif row["account_type"] == "Liability":
                liabilities.append({**row, "amount": amount})
            elif row["account_type"] == "Equity":
                equity.append({**row, "amount": amount})

        total_assets = round(sum(row["amount"] for row in assets), 2)
        total_liabilities = round(sum(row["amount"] for row in liabilities), 2)
        total_equity = round(sum(row["amount"] for row in equity), 2)

        return {
            "assets": assets,
            "liabilities": liabilities,
            "equity": equity,
            "total_assets": total_assets,
            "total_liabilities": total_liabilities,
            "total_equity": total_equity,
            "balanced": round(total_assets, 2) == round(total_liabilities + total_equity, 2),
        }

    def income_statement(self, entity_id=None):
        trial_balance = self.ledger_service.get_trial_balance(entity_id=entity_id)

        income = []
        expenses = []

        for row in trial_balance["rows"]:
            amount = self._statement_amount(row)

            if row["account_type"] == "Income":
                income.append({**row, "amount": amount})
            elif row["account_type"] == "Expense":
                expenses.append({**row, "amount": amount})

        total_income = round(sum(row["amount"] for row in income), 2)
        total_expenses = round(sum(row["amount"] for row in expenses), 2)

        return {
            "income": income,
            "expenses": expenses,
            "total_income": total_income,
            "total_expenses": total_expenses,
            "net_income": round(total_income - total_expenses, 2),
        }

    def _statement_amount(self, row):
        debit_balance = float(row["debit_balance"] or 0)
        credit_balance = float(row["credit_balance"] or 0)

        if row["normal_balance"] == "Debit":
            return round(debit_balance - credit_balance, 2)

        return round(credit_balance - debit_balance, 2)
