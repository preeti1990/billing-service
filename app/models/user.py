from sqlalchemy import Column, Integer, String,ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.mixins import TimestampMixin


class User(Base, TimestampMixin):
	__tablename__ = "users"
	id = Column(Integer, primary_key=True, index=True)
	username = Column(String, unique=True, index=False)
	password = Column(String, unique=True, index=False)
	phone = Column(String, unique=True, index=True)
	email = Column(String, unique=True, index=True)
	merchant_id=Column(Integer, ForeignKey("merchants.id"))
	merchant=relationship("Merchant", back_populates="users")