import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

def match_resume(
    resume_text,
    job_description
):

    prompt = f"""
Return ONLY valid JSON.

{{
    "match_score": 0,
    "matching_skills": [],
    "missing_skills": [],
    "recommendations": []
}}

Resume:

{resume_text}

Job Description:

{job_description}
"""

    response = model.generate_content(
        prompt
    )

    return response.text