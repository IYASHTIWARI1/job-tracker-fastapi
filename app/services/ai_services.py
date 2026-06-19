import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

def analyze_job_description(description):

    prompt = f"""
    Analyze this job description.

    Return:
    - job title
    - required skills
    - experience level
    - short summary

    Job Description:
    {description}
    """

    response = model.generate_content(prompt)

    return response.text