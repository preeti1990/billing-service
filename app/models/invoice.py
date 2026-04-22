from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.mixins import TimestampMixin, TenantMixin


class Invoice(Base, TimestampMixin, TenantMixin):
    __tablename__ = "invoices"
    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Integer, nullable=False)
    status = Column(String, nullable=False)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    customer = relationship("Customer", back_populates="invoices")
    subscription_id = Column(Integer, ForeignKey("subscriptions.id"), nullable=False)
    subscription = relationship("Subscription", back_populates="invoices")
    raised_at=Column(DateTime, nullable=False)
    invoice_file_url=Column(String, nullable=True)
    invoice_sent_at=Column(DateTime, nullable=True)
    tax_details=Column(JSON, nullable=True)
    due_date=Column(DateTime, nullable=True)