from sqlalchemy import Column, Integer, String, ForeignKey, JSON
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.mixins import TimestampMixin, TenantMixin

class InvoicePayment(Base, TimestampMixin, TenantMixin):
    __tablename__ = "invoice_payments"
    id = Column(Integer, primary_key=True, index=True)
    status = Column(String, nullable=False)
    payment_gateway_name=Column(String, nullable=False)
    gateway_payload=Column(JSON, nullable=False)
    customer_invoice_id = Column(Integer, ForeignKey("invoices.id"), nullable=False)
    amount = Column(Integer, nullable=False)
    payment_method = Column(String, nullable=False)
    customer_id = Column(Integer, nullable=False)
    invoice_id = Column(Integer, ForeignKey("invoices.id"), nullable=False)
    invoice = relationship("Invoice", back_populates="invoice_payments")
    customer = relationship("Customer", back_populates="invoice_payments")