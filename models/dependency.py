from sqlalchemy import Column, Integer, ForeignKey
from database import Base


class TaskDependency(Base):
    __tablename__ = "task_dependencies"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    task_id = Column(
        Integer,
        ForeignKey("tasks.id"),
        nullable=False
    )

    depends_on_task_id = Column(
        Integer,
        ForeignKey("tasks.id"),
        nullable=False
    )