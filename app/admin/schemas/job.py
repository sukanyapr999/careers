from enum import IntEnum
from pydantic import BaseModel, field_validator
from typing import Optional
from datetime import date

class JobTypeEnum(IntEnum):
    FULL_TIME = 1
    PART_TIME = 2
    CONTRACT = 3

class JobBase(BaseModel):
    title: str
    code: str
    country_id: Optional[int] = None
    job_type: JobTypeEnum
    location: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    currency_id: Optional[int] = None
    experience: Optional[str] = None
    last_date_to_apply: Optional[date] = None
    status: Optional[int] = 1

    # 👇 Add validator
    @field_validator("job_type", mode="before")
    def parse_job_type(cls, v):
        if isinstance(v, str):
            try:
                return JobTypeEnum[v]  # e.g. "FULL_TIME" -> JobTypeEnum.FULL_TIME
            except KeyError:
                raise ValueError(f"Invalid job_type: {v}")
        return v

class JobCreate(JobBase):
    pass

class JobUpdate(BaseModel):
    title: Optional[str] = None
    code: Optional[str] = None
    country_id: Optional[int] = None
    job_type: Optional[JobTypeEnum] = None
    location: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    currency_id: Optional[int] = None
    experience: Optional[str] = None
    last_date_to_apply: Optional[date] = None
    status: Optional[int] = None

class JobResponse(JobBase):
    id: int
    job_type: JobTypeEnum

    class Config:
        orm_mode = True
