from fastapi import APIRouter
from fastapi import Depends
from fastapi import UploadFile
from fastapi import File

import shutil

from ..schemas import JobDescriptionRequest
from ..models import User
from ..dependencies.auth import get_current_user
from ..services.ai_services import analyze_job_description
from ..services.resume_parser import extract_text_from_pdf
from ..services.resume_matcher import match_resume

router = APIRouter(
    tags=["AI"]
)
@router.post("/jobs/analyze")
def analyze_job(
    data: JobDescriptionRequest,
    current_user: User = Depends(get_current_user)
):

    result = analyze_job_description(
        data.description
    )

    return {
        "analysis": result
    }
@router.post("/resume-match")
async def resume_match(
    job_description: str,
    resume: UploadFile = File(...),
    current_user: User = Depends(get_current_user)
):

    file_path = f"uploads/{resume.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            resume.file,
            buffer
        )

    resume_text = extract_text_from_pdf(
        file_path
    )

    result = match_resume(
        resume_text,
        job_description
    )

    return {
        "analysis": result
    }