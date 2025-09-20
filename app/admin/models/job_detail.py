from sqlalchemy import Column, Integer, String, ForeignKey, Enum, DateTime, func
from sqlalchemy.orm import relationship
from app.database import Base
from enum import Enum as PyEnum

class WorkModeEnum(PyEnum):
    ONSITE = "ONSITE"
    HYBRID = "HYBRID"

class JobDetail(Base):
    __tablename__ = "job_details"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)
    description = Column(String(500))
    key_responsibilities = Column(String(500))
    required_skills = Column(String(500))
    prefered_qualification = Column(String(500))
    
    work_mode = Column(
        Enum(WorkModeEnum, name="workmode"),
        nullable=False,
        index=True
    )

    job = relationship("Job", back_populates="details")
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
