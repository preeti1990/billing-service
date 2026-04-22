from sqlalchemy import Column, Integer, String
from app.database import Base
from app.models.mixins import TimestampMixin, TenantMixin
from sqlalchemy.orm import relationship

class UsageEvent(Base, TimestampMixin, TenantMixin):
    __tablename__ = "usage_events"
    id = Column(Integer, primary_key=True, index=True)
    event_type = Column(String, nullable=False)
    value = Column(Integer, nullable=False)
    usage_count=Column(Integer, nullable=False)
    customer_id = Column(Integer, nullable=False)
    customer = relationship("Customer", back_populates="usage_events")