from sqlalchemy import Column, DateTime, ForeignKey, Integer
from sqlalchemy.sql import func
from sqlalchemy.orm import declared_attr


class TimestampMixin():
	created_at=Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
	updated_at=Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

class TenantMixin():
	@declared_attr
	def tenant_id(cls):
         return Column(Integer, ForeignKey("merchants.id"), index=True)

   