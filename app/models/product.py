from sqlalchemy import Column, String, Integer
from app.database import Base
from app.models.mixins import TenantMixin, TimestampMixin

class Product(Base, TenantMixin, TimestampMixin):
	__tablename__ = 'products'
	id=Column(Integer, primary_key=True, index=True)
	name=Column(String)
	description=Column(String)
	