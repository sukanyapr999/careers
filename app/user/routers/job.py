from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional

from app.database import get_db
from app.admin.models.job import Job
from app.admin.models.country import Country
from app.user.schemas.job import JobResponse

router = APIRouter(
    prefix="/jobs",
    tags=["Jobs (User)"]
)

# ---- Job List with search ----
@router.get("/", response_model=List[JobResponse])
def get_jobs(
    db: Session = Depends(get_db),
    title: Optional[str] = Query(None, description="Search by job title"),
    location: Optional[str] = Query(None, description="Search by location"),
):
    query = db.query(Job).options(joinedload(Job.country))  # eager load country

    if title:
        query = query.filter(Job.title.ilike(f"%{title}%"))
    if location:
        query = query.filter(Job.location.ilike(f"%{location}%"))

    jobs = query.all()

    # build response with country_name
    return [
        JobResponse(
            id=j.id,
            code=j.code,
            title=j.title,
            location=j.location,
            country_name=j.country.name if j.country else None
        )
        for j in jobs
    ]


# ---- Job Detail by CODE ----
@router.get("/code/{job_code}", response_model=JobResponse)
def get_job_by_code(job_code: str, db: Session = Depends(get_db)):
    job = db.query(Job).options(joinedload(Job.country)).filter(Job.code == job_code).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found with given code")

    return JobResponse(
        id=job.id,
        code=job.code,
        title=job.title,
        location=job.location,
        country_name=job.country.name if job.country else None
    )
