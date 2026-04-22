from sqlalchemy import Column, Integer, DateTime, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.mixins import TimestampMixin

class UserToken(Base, TimestampMixin):
	__tablename__ = 'user_tokens'
	id=Column(Integer, primary_key=True)
	token=Column(String, nullable=False)
	valid_till=Column(DateTime, nullable=False)
	user_id=Column(Integer, ForeignKey("users.id"))
	user=relationship("User")
