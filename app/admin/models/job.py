from sqlalchemy import Column, Integer, String, ForeignKey, SmallInteger, DateTime, Date, func
from sqlalchemy.orm import relationship
from app.database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    code = Column(String(50), unique=True, nullable=False)
    country_id = Column(Integer, ForeignKey("countries.id"), nullable=True)

    job_type = Column(
        SmallInteger,   # ✅ works in Postgres
        nullable=False,
        index=True,
        comment="1-Full-Time, 2-Part-Time, 3-Contract"
    )

    salary_min = Column(Integer, nullable=True)
    salary_max = Column(Integer, nullable=True)
    currency_id = Column(Integer, ForeignKey("currencies.id"), nullable=True)

    location = Column(String(200))
    experience = Column(String(100))
    last_date_to_apply = Column(Date)
    status = Column(Integer, default=1)  # 1-active, 0-inactive
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    country = relationship("Country")
    details = relationship("JobDetail", back_populates="job", cascade="all, delete-orphan")
    currency = relationship("Currency", back_populates="jobs")
