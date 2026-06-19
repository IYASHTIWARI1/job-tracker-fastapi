from pydantic import BaseModel, EmailStr
from datetime import date
from enum import Enum


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class JobApplicationCreate(BaseModel):
    company_name: str
    role: str
    status: str 
    salary: str 
    job_link: str 
    notes: str 
    applied_date: date

class UserLogin(BaseModel):
    email: EmailStr
    password: str
    
class JobApplication(BaseModel):
    id: int
    company_name: str
    role: str
    status: str 
    salary: str 
    job_link: str 
    notes: str 

class JobApplicationUpdate(BaseModel):
    company_name: str | None = None
    role: str | None = None
    status: str | None = None
    salary: int | None = None
    job_link: str | None = None
    notes: str | None = None
class JobStatus(str, Enum):
    applied = "applied"
    interviewing = "interviewing"
    offer = "offer"
    rejected = "rejected" 

class JobDescriptionRequest(BaseModel):
    description: str

class ResumematchRequest(BaseModel):
    resume: str
    job_description: str    