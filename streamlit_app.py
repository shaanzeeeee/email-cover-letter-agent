

import streamlit as st
from openai import OpenAI

client = OpenAI(api_key=st.secrets.get("OPENAI_API_KEY"))

# ----------------------------
# YOUR PROFILE (Loaded as JSON)
# ----------------------------
USER_PROFILE = {
    "name": "Md. Mahinuzzaman Shaan",
    "contact": {
        "phone": "+8801775780238",
        "email": "mahinuzzaman.shaan@gmail.com",
        "location": "Dhaka, Bangladesh",
        "portfolio": "https://shaanzeeeee.vercel.app",
        "github": "https://github.com/shaanzeeeee",
        "linkedin": "https://www.linkedin.com/in/mahinuzzaman-shaan/"
    },
    "summary": "Aspiring full-stack developer with expertise in web technologies, AI systems, and NLP.",
    "skills": {
        "backend": ["Python", "Node.js", "MongoDB", "TypeScript", "Convex", "SQL", "Clerk"],
        "frontend_design": ["React", "Next.js", "Tailwind CSS", "Vite", "ShadCN", "Figma"],
        "cloud_devops": ["Vercel", "Render", "Git"],
        "management": ["Agile", "Scrum", "Jira", "Office", "Notion"]
    },
    "projects": [
        {
            "name": "Mock Bhai - Technical Interview Platform",
            "type": "Personal Project",
            "roles": ["Full-Stack Developer"],
            "links": {
                "demo": "https://mock-bhai.onrender.com/",
                "github": "https://github.com/shaanzeeeee/mock-bhai"
            },
            "description": [
                "Real-time interview platform with video calls, chat, and code editor.",
                "Clerk authentication, GetStream.io integration.",
                "APIs with Node.js + MongoDB, event-driven Inngest flows."
            ]
        },
        {
            "name": "Thik Achi - Fitness Tracking App",
            "type": "Personal Project",
            "roles": ["Full-Stack Developer"],
            "links": {
                "github": "https://github.com/shaanzeeeee/CSE470-Project"
            },
            "description": [
                "Fitness app with authentication and dashboard.",
                "REST API with Express.js and MongoDB."
            ]
        },
        {
            "name": "Uttor Dao - Bangla MCQ Generator",
            "type": "Thesis Project",
            "roles": ["ML Research & Development"],
            "links": {
                "demo": "https://uttordao.streamlit.app/"
            },
            "description": [
                "MCQ generator using T5 transformer.",
                "Custom Bangla SQuAD dataset.",
                "RAG-powered evaluation system."
            ]
        }
    ],
    "education": [
        {
            "degree": "BSc in Computer Science",
            "institution": "BRAC University",
            "cgpa": "3.56/4.00 (Distinction)",
            "year": 2025
        }
    ]
}


# ---------------------------------
# OPENAI CALL FOR LETTER GENERATION
# ---------------------------------
def generate_application(job_description):
    prompt = f"""
    You are a professional job application generator AI.

    Applicant Profile:
    {USER_PROFILE}

    Job Description:
    {job_description}

    Write:
    1. A short, formal job application email.
    2. A fully tailored cover letter matching the applicant’s skills and projects to the JD.

    Use a professional tone.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message["content"]


# ----------------------
# STREAMLIT UI BEGINS
# ----------------------
st.set_page_config(page_title="AI Cover Letter Generator", layout="centered")

st.title("📄 AI-Powered Cover Letter & Email Generator")
st.write("Paste any job description below and get a tailored email + cover letter.")

job_description = st.text_area("Job Description", height=300, placeholder="Paste the full job description here...")

if st.button("Generate Application"):
    if not job_description.strip():
        st.error("Please paste a job description first.")
    else:
        with st.spinner("Generating your application..."):
            result = generate_application(job_description)

        st.success("Done! 🎉")
        st.write("---")
        st.markdown("## ✉️ Application Email + Cover Letter")
        st.write(result)
