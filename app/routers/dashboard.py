from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..dependencies.auth import get_current_user
from ..models import JobApplication, User

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)
@router.get("/")
def dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    jobs = db.query(JobApplication).filter(
        JobApplication.user_id == current_user.id
    ).all()

    total = len(jobs)

    applied = len([
        j for j in jobs
        if j.status == "Applied"
    ])

    interview = len([
        j for j in jobs
        if j.status == "Interview"
    ])

    offer = len([
        j for j in jobs
        if j.status == "Offer"
    ])

    rejected = len([
        j for j in jobs
        if j.status == "Rejected"
    ])

    accepted = len([
        j for j in jobs
        if j.status == "Accepted"
    ])

    return {
        "total": total,
        "applied": applied,
        "interview": interview,
        "offer": offer,
        "rejected": rejected,
        "accepted": accepted
    }