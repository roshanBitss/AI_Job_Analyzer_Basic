import streamlit as st
from pipeline.resume_loader import FileLoader
from pipeline.jd_loader import JDLoder
from llm.client import LLMClient
from utils.helper import resume_loader_prompt,display_list
from langchain_core.prompts import ChatPromptTemplate
from models.analysis_schema import ResumeAnalyzer

# Page configuration
st.set_page_config(
    page_title="AI Job & Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# Application title
st.title("AI Job & Resume Analyzer")
st.write(
    "Upload your resume and provide a job description "
    "to analyze your profile against the role."
)


# Resume upload
resume_file = st.file_uploader(
    "Upload your Resume",
    type=["pdf"]
)


# Job Description input
jd_text = st.text_area(
    "Job Description",
    placeholder="Paste the job description here...",
    height=300
)


# Analyze button
if st.button("Analyze Resume"):

    if resume_file is None:
        st.warning("Please upload your resume.")

    elif not jd_text.strip():
        st.warning("Please provide the job description.")

    else:
        try:
            # Save uploaded resume temporarily
            with open("temp_resume.pdf", "wb") as f:
                f.write(resume_file.getbuffer())

            # Extract resume text
            resume_loader = FileLoader("temp_resume.pdf")
            resume_text = resume_loader.load_resume()

            # Process job description
            job_loader = JDLoder(jd_text)
            job_description = job_loader.load_jd(jd_text)

            # Initialize LLM
            llm_client = LLMClient()

            # Test LLM call
            prompt_template = resume_loader_prompt("prompts/resume_analyzer.md")
            prompt = ChatPromptTemplate.from_template(prompt_template)
            structured_llm = llm_client.model.with_structured_output(
                ResumeAnalyzer
            )

            chain = prompt | structured_llm

            with st.spinner("Analyzing resume..."):
                response = chain.invoke({"resume_text": resume_text, "job_description": job_description})

            # Display ATS Score
            # --------------------------------------------------

            st.divider()

            st.header("📊 Resume Analysis")

            st.metric(
                "ATS Match Score",
                f"{response.ats_score}/100"
            )


            # --------------------------------------------------
            # Display Matching Skills
            # --------------------------------------------------

            display_list(
                st,
                "✅ Matching Skills",
                response.matching_skills
            )


            # --------------------------------------------------
            # Display Missing Skills
            # --------------------------------------------------

            display_list(
                st,
                "❌ Missing Skills",
                response.missing_skills
            )


            # --------------------------------------------------
            # Experience Match
            # --------------------------------------------------

            st.subheader(
                "💼 Experience Match"
            )

            st.write(
                response.experience_match
            )


            # --------------------------------------------------
            # Strengths
            # --------------------------------------------------

            display_list(
                st,
                "💪 Strengths",
                response.strengths
            )


            # --------------------------------------------------
            # Weaknesses
            # --------------------------------------------------

            display_list(
                st,
                "⚠️ Areas for Improvement",
                response.weaknesses
            )


            # --------------------------------------------------
            # Recommendations
            # --------------------------------------------------

            display_list(
                st,
                "💡 Recommendations",
                response.recommendations
            )

        except Exception as e:
            st.error(f"An error occurred: {str(e)}")