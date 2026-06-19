from fastapi import FastAPI,Depends,HTTPException,UploadFile,File
import shutil
from .database import engine,get_db
from .models import Base,User,JobApplication
from sqlalchemy import func
from sqlalchemy.orm import Session
from .schemas import UserCreate,UserLogin,JobApplicationCreate,JobApplicationUpdate,JobDescriptionRequest 
from .security import hash_password
from .services.ai_services import analyze_job_description
from .security import (verify_password,create_access_token)
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from .security import (verify_password,create_access_token,verify_access_token)
from typing import Optional
from .services.resume_parser import (extract_text_from_pdf)
from .services.resume_matcher import (match_resume)
from .dependencies.auth import get_current_user
from .routers import ai,jobs,auth,dashboard 



app = FastAPI()
app.include_router(ai.router)
app.include_router(jobs.router)
app.include_router(auth.router)
app.include_router(dashboard.router)


@app.get("/")
def root():
    return {"message": "Job Tracker API Running"}







