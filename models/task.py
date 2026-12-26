from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from database import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)

    title = Column(String(200), nullable=False)
    deadline = Column(DateTime, nullable=False)
    importance = Column(Integer, nullable=False)
    estimated_hours = Column(Float, nullable=False)
    status = Column(String(30), default="Pending")