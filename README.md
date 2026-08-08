# 📄 AI Job & Resume Analyzer

A modern web application built with **Streamlit** and **LangChain** that leverages Google Gemini models to evaluate candidate resumes against specific job descriptions. It provides detailed, structured feedback, including an ATS match score, matching/missing skills, strengths, areas for improvement, and actionable recommendations.

---

## ✨ Features

- **📄 PDF Resume Parsing**: Automatically extracts and prepares text from uploaded PDF resumes using `pypdf`.
- **💼 Job Description Processing**: Cleans and structures raw job descriptions for analysis.
- **🧠 Structured AI Evaluation**: Uses Google Gemini (`gemini-2.5-flash`) via LangChain to guarantee a strictly typed, reliable JSON analysis output conforming to a Pydantic model.
- **📊 Interactive Dashboard**: Displays key analysis metrics:
  - **ATS Match Score** (0–100%)
  - **Matching Skills** vs. **Missing Skills**
  - **Experience Alignment** evaluation
  - **Strengths** & **Areas for Improvement**
  - **Actionable Recommendations** to improve the resume

---

## 📂 Project Structure

```text
├── config/
│   └── settings.py          # Configuration settings and API key loader
├── llm/
│   └── client.py            # Initialization of the LangChain Gemini client
├── models/
│   └── analysis_schema.py   # Pydantic data schemas for structured outputs
├── pipeline/
│   ├── jd_loader.py         # Job description input processing
│   └── resume_loader.py     # PDF reader and parser
├── prompts/
│   └── resume_analyzer.md   # Prompt template for the LLM analysis
├── utils/
│   └── helper.py            # Formatting helpers and file readers
├── .env                     # Environment variables (API keys)
├── main.py                  # Main Streamlit application entry point
├── requirements.txt         # Project package dependencies
└── README.md                # Project documentation
```

---

## 🛠️ Setup & Installation

### 1. Prerequisites
Ensure you have Python 3.10+ installed on your system.

### 2. Install Dependencies
Initialize a virtual environment and install the required dependencies:

```bash
# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1
# On macOS/Linux:
source .venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### 3. Configure the Environment
Create a `.env` file in the root directory (or update the existing one) with your Google Gemini API Key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

---

## 🚀 Running the Application

Start the Streamlit development server by running:

```bash
streamlit run main.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser to interact with the application.

---

## 💡 Usage

1. **Upload Resume**: Upload your resume in **PDF** format.
2. **Provide Job Description**: Paste the target job description into the text area.
3. **Analyze**: Click the **Analyze Resume** button.
4. **Review Results**: View the generated profile analysis report, strengths, and recommendations.
