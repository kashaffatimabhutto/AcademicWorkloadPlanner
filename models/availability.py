from sqlalchemy import Column, Integer, Float, ForeignKey
from database import Base


class Availability(Base):
    __tablename__ = "availability"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    day_of_week = Column(
        Integer,
        nullable=False
    )

    available_hours = Column(
        Float,
        nullable=False
    )