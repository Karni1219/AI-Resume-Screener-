"""
app.py
------
Flask backend for the AI Resume Screener.

Flow:
    1. User uploads a resume PDF and pastes a job description.
    2. Backend extracts text from the PDF (PyPDF2), then runs it
       through screener.analyze() -> TF-IDF match score + skill comparison.
    3. Result page shows the score, a verdict, and matched/missing skills.
"""

from flask import Flask, render_template, request

import screener

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # 5 MB upload limit


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    resume_file = request.files.get("resume")
    jd_text = request.form.get("job_description", "").strip()

    if not resume_file or resume_file.filename == "":
        return render_template("index.html", error="Please upload a resume PDF.")
    if not jd_text:
        return render_template("index.html", error="Please paste a job description.")

    try:
        resume_text = screener.extract_text_from_pdf(resume_file.stream)
    except Exception:
        return render_template("index.html", error="Couldn't read that PDF — try a different file.")

    if not resume_text.strip():
        return render_template("index.html", error="No readable text found in that PDF (is it a scanned image?).")

    result = screener.analyze(resume_text, jd_text)
    return render_template("result.html", result=result)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5001)
