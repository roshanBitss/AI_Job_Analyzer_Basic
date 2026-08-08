from pydantic import BaseModel, Field
from typing import List

class ResumeAnalyzer(BaseModel):
    ats_score: int = Field(..., description="ATS Score between 0 to 100")
    matching_skills: List[str] = Field(..., description="List of matching skills")
    missing_skills: List[str] = Field(..., description="List of missing skills")
    experience_match: str = Field(..., description="Assessment of how well the candidate's experience matches the job requirements.")
    strengths: List[str] = Field(..., description="Strong points in the candidate's resume relevant to the job.")
    weaknesses: List[str] = Field(..., description="Areas of the resume that could be improved for this job.")
    recommendations: List[str] = Field(..., description="Specific recommendations to improve the resume for this job.")
def validate_output(response:dict)-> ResumeAnalyzer:
    """ Validate and return structured ResumeAnalyzer Output Model
    If validation fails, raise a clear error."""
    try:
        return ResumeAnalyzer(**response)
    except Exception as e:
        raise ValueError(f"Validation Failed: {str(e)}")