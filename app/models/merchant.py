from sqlalchemy import Column, Integer, String,Boolean, JSON, DateTime
from sqlalchemy.orm import relationship
from app.database import Base 
from app.models.mixins import TimestampMixin

class Merchant(Base, TimestampMixin):
	__tablename__ = 'merchants'
	id=Column(Integer, primary_key=True, index=True)
	canonical_name=Column(String, unique=True, nullable=False)
	gst_details=Column(JSON)
	address=Column(JSON)
	users=relationship("User", back_populates="merchant")