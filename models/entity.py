from datetime import datetime
from uuid import uuid4

from sqlalchemy import Column, DateTime, String, Text
from sqlalchemy.orm import relationship

from models.base import Base


class Entity(Base):
    __tablename__ = "entities"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    name = Column(String, nullable=False, index=True)
    entity_type = Column(String, nullable=False, index=True)
    tax_id = Column(String, nullable=True)
    status = Column(String, nullable=False, default="Active", index=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    accounts = relationship("Account", back_populates="entity", cascade="all, delete-orphan")
    documents = relationship("Document", back_populates="entity", cascade="all, delete-orphan")
    assets = relationship("Asset", back_populates="entity", cascade="all, delete-orphan")
    journal_entries = relationship("JournalEntry", back_populates="entity", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Entity name={self.name!r} type={self.entity_type!r}>"
