from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base
from app.models.mixins import TimestampMixin, TenantMixin

class Plan(Base, TimestampMixin, TenantMixin):
	__tablename__="plans"
	id=Column(Integer, primary_key=True, index=True)
	name=Column(String, nullable=False)
	description=Column(String)
	product_id=Column(Integer, ForeignKey("products.id"))
	product=relationship("Product")