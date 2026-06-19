from sqlalchemy import Column, Integer, String
from sqlalchemy import ( column,Integer,String ,ForeignKey,Date)
from sqlalchemy.orm import relationship
from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    email = Column(String, unique=True)

    hashed_password = Column(String)
    
class JobApplication(Base):
    __tablename__ = "job_applications"

    id = Column(Integer, primary_key=True, index=True)

    company_name = Column(String, nullable=False)

    role = Column(String, nullable=False)

    status = Column(String, default="Applied")

    salary = Column(String)

    job_link = Column(String)

    notes = Column(String)

    applied_date = Column(Date)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    owner = relationship("User")

github_url = Column(String)