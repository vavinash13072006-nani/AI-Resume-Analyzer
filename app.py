from flask import Flask, render_template, request
import pdfplumber
from waitress import serve

app = Flask(__name__)

# Skills Database
skills_db = [
    "python",
    "java",
    "c",
    "c++",
    "html",
    "css",
    "javascript",
    "react",
    "node.js",
    "flask",
    "sql",
    "mysql",
    "mongodb",
    "machine learning",
    "data analysis",
    "pandas",
    "numpy",
    "git",
    "github",
    "ai",
    "deep learning",
    "nlp"
]

# Recommended Skills
recommended_skills = [
    "react",
    "node.js",
    "mongodb",
    "git",
    "github",
    "machine learning",
    "sql"
]

# Extract Text From PDF
def extract_text(pdf_file):

    text = ""

    with pdfplumber.open(pdf_file) as pdf:

        for page in pdf.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted.lower()

    return text

# Extract Skills
def extract_skills(text):

    found_skills = []

    for skill in skills_db:

        if skill in text:
            found_skills.append(skill)

    return list(set(found_skills))

# Calculate ATS Score
def calculate_ats_score(skills):

    score = len(skills) * 8

    if score > 100:
        score = 100

    return score

# Missing Skills
def missing_skills(found_skills):

    missing = []

    for skill in recommended_skills:

        if skill not in found_skills:
            missing.append(skill)

    return missing

# Home Route
@app.route("/", methods=["GET", "POST"])
def index():

    skills = []
    score = 0
    missing = []

    if request.method == "POST":

        pdf_file = request.files["resume"]

        if pdf_file:

            text = extract_text(pdf_file)

            skills = extract_skills(text)

            score = calculate_ats_score(skills)

            missing = missing_skills(skills)

    return render_template(
        "index.html",
        skills=skills,
        score=score,
        missing=missing
    )

# Run Server
if __name__ == "__main__":

    print("Server running at: http://127.0.0.1:5000")

    serve(app, host="127.0.0.1", port=5000)