from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.admin.models.job import Job
from app.admin.models.job_detail import JobDetail
from app.admin.schemas.job_detail import JobDetailCreate, JobDetailUpdate, JobDetailResponse

router = APIRouter(
    prefix="/admin/job-details",
    tags=["Job Details"]
)

# Create Job Detail
@router.post("/", response_model=JobDetailResponse)
def create_job_detail(detail: JobDetailCreate, db: Session = Depends(get_db)):
    try:
        db_job = db.query(Job).filter(Job.id == detail.job_id).first()
        if not db_job:
            raise HTTPException(status_code=404, detail="Job not found")

        db_detail = JobDetail(**detail.dict())
        db.add(db_detail)
        db.commit()
        db.refresh(db_detail)
        return db_detail

    except Exception as e:
        db.rollback()
        print("❌ ERROR in create_job_detail:", e)
        raise HTTPException(status_code=500, detail=str(e))


# Get All Job Details
@router.get("/", response_model=List[JobDetailResponse])
def get_job_details(db: Session = Depends(get_db)):
    try:
        return db.query(JobDetail).all()
    except Exception as e:
        print("❌ ERROR in get_job_details:", e)
        raise HTTPException(status_code=500, detail=str(e))


# Get Job Detail by ID
@router.get("/{detail_id}", response_model=JobDetailResponse)
def get_job_detail(detail_id: int, db: Session = Depends(get_db)):
    detail = db.query(JobDetail).filter(JobDetail.id == detail_id).first()
    if not detail:
        raise HTTPException(status_code=404, detail="Job Detail not found")
    return detail


# Update Job Detail
@router.put("/{detail_id}", response_model=JobDetailResponse)
def update_job_detail(detail_id: int, detail_data: JobDetailUpdate, db: Session = Depends(get_db)):
    detail = db.query(JobDetail).filter(JobDetail.id == detail_id).first()
    if not detail:
        raise HTTPException(status_code=404, detail="Job Detail not found")

    for key, value in detail_data.dict(exclude_unset=True).items():
        setattr(detail, key, value)

    db.commit()
    db.refresh(detail)
    return detail


# Delete Job Detail
@router.delete("/{detail_id}")
def delete_job_detail(detail_id: int, db: Session = Depends(get_db)):
    detail = db.query(JobDetail).filter(JobDetail.id == detail_id).first()
    if not detail:
        raise HTTPException(status_code=404, detail="Job Detail not found")

    db.delete(detail)
    db.commit()
    return {"message": "Job Detail deleted successfully"}
