from pydantic import BaseModel, field_validator
from typing import Optional
from app.admin.models.job_detail import WorkModeEnum

class JobDetailBase(BaseModel):
    job_id: int
    description: Optional[str]
    key_responsibilities: Optional[str]
    required_skills: Optional[str]
    prefered_qualification: Optional[str]
    work_mode: WorkModeEnum

    @field_validator("work_mode", mode="before")
    def parse_work_mode(cls, v):
        if isinstance(v, str):
            try:
                return WorkModeEnum[v]  # "ONSITE" -> WorkModeEnum.ONSITE
            except KeyError:
                raise ValueError(f"Invalid work_mode: {v}")
        return v

class JobDetailCreate(JobDetailBase):
    pass

class JobDetailUpdate(BaseModel):
    description: Optional[str]
    key_responsibilities: Optional[str]
    required_skills: Optional[str]
    prefered_qualification: Optional[str]
    work_mode: Optional[WorkModeEnum]

class JobDetailResponse(JobDetailBase):
    id: int
    work_mode: str  # show enum name in response

    class Config:
        orm_mode = True

    @staticmethod
    def from_orm(obj):
        data = obj.__dict__.copy()
        data["work_mode"] = obj.work_mode.name
        return JobDetailResponse(**data)
