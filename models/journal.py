from datetime import date, datetime
from uuid import uuid4

from sqlalchemy import Column, Date, DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import relationship

from models.base import Base


class JournalEntry(Base):
    __tablename__ = "journal_entries"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    entity_id = Column(String, ForeignKey("entities.id"), nullable=False, index=True)
    entry_date = Column(Date, nullable=False, default=date.today)
    memo = Column(Text, nullable=True)
    reference = Column(String, nullable=True)
    status = Column(String, nullable=False, default="Draft", index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    entity = relationship("Entity", back_populates="journal_entries")
    lines = relationship("JournalLine", back_populates="journal_entry", cascade="all, delete-orphan")

    def total_debits(self):
        return sum(float(line.debit or 0) for line in self.lines)

    def total_credits(self):
        return sum(float(line.credit or 0) for line in self.lines)

    def is_balanced(self):
        return round(self.total_debits(), 2) == round(self.total_credits(), 2)


class JournalLine(Base):
    __tablename__ = "journal_lines"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    journal_entry_id = Column(String, ForeignKey("journal_entries.id"), nullable=False, index=True)
    account_id = Column(String, ForeignKey("accounts.id"), nullable=False, index=True)
    debit = Column(Numeric(14, 2), nullable=False, default=0)
    credit = Column(Numeric(14, 2), nullable=False, default=0)
    memo = Column(Text, nullable=True)

    journal_entry = relationship("JournalEntry", back_populates="lines")
    account = relationship("Account", back_populates="journal_lines")
