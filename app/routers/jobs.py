from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session
from typing import Optional

from ..database import get_db
from ..models import User, JobApplication
from ..schemas import (
    JobApplicationCreate,
    JobApplicationUpdate
)
from ..dependencies.auth import get_current_user

router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"]
)
@router.post("/")
def create_job(
    job: JobApplicationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    new_job = JobApplication(

        company_name=job.company_name,

        role=job.role,

        status=job.status,

        salary=job.salary,

        job_link=job.job_link,

        notes=job.notes,

        applied_date=job.applied_date,

        user_id=current_user.id
    )

    db.add(new_job)

    db.commit()

    return {
        "message": "Job Added Successfully"
    }
@router.get("/")
def get_my_jobs(
    search: Optional[str] = None,
    status: Optional[str] = None,
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    query = db.query(JobApplication).filter(
        JobApplication.user_id == current_user.id
    )

    if search:
        query = query.filter(
            JobApplication.company_name.ilike(
                f"%{search}%"
            )
        )

    if status:
        query = query.filter(
            JobApplication.status == status
        )

    skip = (page - 1) * limit

    jobs = query.offset(skip).limit(limit).all()

    return jobs
@router.get("/jobs/{job_id}")
def get_job(
    job_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    job = db.query(JobApplication).filter(
        JobApplication.id == job_id,
        JobApplication.user_id == current_user.id
    ).first()

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return job
@router.put("/jobs/{job_id}")
def update_job(
    job_id: int,
    updated_job: JobApplicationUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    job = db.query(JobApplication).filter(
        JobApplication.id == job_id,
        JobApplication.user_id == current_user.id
    ).first()

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    job.company_name = updated_job.company_name
    job.role = updated_job.role
    job.status = updated_job.status
    job.salary = updated_job.salary
    job.job_link = updated_job.job_link
    job.notes = updated_job.notes

    db.commit()
    db.refresh(job)

    return {
        "message": "Job updated successfully"
    }
@router.delete("/jobs/{job_id}")
def delete_job(
    job_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    job = db.query(JobApplication).filter(
        JobApplication.id == job_id,
        JobApplication.user_id == current_user.id
    ).first()

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    db.delete(job)
    db.commit()

    return {
        "message": "Job deleted successfully"
    }