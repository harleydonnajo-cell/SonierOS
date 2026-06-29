from datetime import datetime
from uuid import uuid4

from sqlalchemy import Column, DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import relationship

from models.base import Base


class Asset(Base):
    __tablename__ = "assets"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    entity_id = Column(String, ForeignKey("entities.id"), nullable=True, index=True)
    name = Column(String, nullable=False, index=True)
    asset_type = Column(String, nullable=False, index=True)
    value = Column(Numeric(14, 2), nullable=False, default=0)
    status = Column(String, nullable=False, default="Active")
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    entity = relationship("Entity", back_populates="assets")
