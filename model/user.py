from sqlalchemy import Column, String, Integer, TIMESTAMP, func
from database.connect import Base

print(Base, type(Base))
class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone_number = Column(String, nullable=False)
    hotel_id = Column(String, nullable=False, unique=True, index=True)
    time_created = Column(TIMESTAMP(timezone=True), server_default=func.now())