import google.genai as genai
from dotenv import load_dotenv
import os
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
def analyse_resume(resume_text,job_description):
    prompt=f"""You are an expert ATS (Applicant Tracking System) and ML-powered resume evaluator.

    Your task is to analyze a candidate's resume based on a given job description.

    Inputs:
    1. Resume Text: {resume_text}
    2. Job Description: {job_description}

    Instructions:
    - Compare the resume with the job description carefully.
    - Identify key skills, tools, and requirements mentioned in the job description.
    - Check how well the resume matches these requirements.

    Output Format:

    1. Match Score (out of 100):
    - Give a percentage score representing how well the resume matches the job description.

    2. Missing Keywords:
    - List important keywords/skills from the job description that are missing in the resume.

    3. Strengths:
    - Highlight strong points in the resume relevant to the job.

    4. Weaknesses:
    - Mention areas where the resume is lacking.

    5. Suggestions for Improvement:
    - Give specific, actionable suggestions to improve the resume.

    6. ATS Optimization Tips:
    - Suggest how to make the resume more ATS-friendly (formatting, keywords, structure).

    7. Final Verdict:
    - Short conclusion: (e.g., Strong Fit / Moderate Fit / Weak Fit)

    Important:
    - Be concise but informative.
    - Do not hallucinate skills not present in the resume.
    - Focus on practical improvements."""

    response = client.models.generate_content(
        model="gemma-3-1b-it",
        contents=prompt,
        config={
            "temperature": 0.5,
            "top_p": 0.50,
            "top_k": 10,
            "max_output_tokens": 200,
            "response_mime_type": "text/plain"
        }
    )
    return response.text