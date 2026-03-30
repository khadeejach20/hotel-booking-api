from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

class Hotel(Base):
    __tablename__ = "hotels"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255))
    city = Column(String(255))
    price_per_night = Column(Integer)


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    hotel_id = Column(Integer, ForeignKey("hotels.id"))
    user_name = Column(String(255))
    nights = Column(Integer)