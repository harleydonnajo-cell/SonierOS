from datetime import datetime
from uuid import uuid4

from sqlalchemy import Column, DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import relationship

from models.base import Base


class Account(Base):
    __tablename__ = "accounts"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    entity_id = Column(String, ForeignKey("entities.id"), nullable=False, index=True)
    name = Column(String, nullable=False, index=True)
    account_type = Column(String, nullable=False, index=True)
    normal_balance = Column(String, nullable=False)
    balance = Column(Numeric(14, 2), nullable=False, default=0)
    status = Column(String, nullable=False, default="Active")
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    entity = relationship("Entity", back_populates="accounts")
    journal_lines = relationship("JournalLine", back_populates="account")

    def __repr__(self):
        return f"<Account name={self.name!r} type={self.account_type!r}>"
