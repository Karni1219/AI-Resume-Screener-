"""
screener.py
------------
Core logic for the AI Resume Screener.

Two beginner-friendly NLP ideas power this project:

1. TF-IDF + Cosine Similarity (scikit-learn)
   -> Turns the resume and job description into numeric vectors based
      on word importance, then measures how "close" those vectors are.
      This gives an overall match score (0-100%).

2. Keyword matching against a curated skills list
   -> Simple but effective way to show exactly WHICH skills matched
      and which ones are missing, so the result is actually useful
      to a student (not just a mystery percentage).
"""

import re
import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from skills_list import SKILLS

# A small built-in stopword list -- avoids needing an nltk download,
# keeps the project fully self-contained for a quick demo/viva.
STOPWORDS = set("""
a an the and or but if while is are was were be been being to of in on for
with at by from up about into over after under again further then once here
there all any both each few more most other some such no nor not only own
same so than too very s t can will just don should now this that these those
i you he she it we they what which who whom as it's
""".split())


def extract_text_from_pdf(file_stream):
    """Reads a PDF (given as a file-like object) and returns plain text."""
    reader = PyPDF2.PdfReader(file_stream)
    text = ""
    for page in reader.pages:
        text += (page.extract_text() or "") + " "
    return text


def clean_text(text):
    """Lowercase, strip punctuation/numbers, remove stopwords."""
    text = text.lower()
    text = re.sub(r"[^a-z\s+#.]", " ", text)  # keep letters and a few symbols used in skills like c++, c#
    words = [w for w in text.split() if w not in STOPWORDS and len(w) > 1]
    return " ".join(words)


def calculate_match_score(resume_text, jd_text):
    """
    Returns a 0-100 match score using TF-IDF vectors + cosine similarity.
    This is the standard beginner-level approach for text similarity in ML.
    """
    documents = [clean_text(resume_text), clean_text(jd_text)]
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    return round(similarity * 100, 1)


def find_skills_in_text(text):
    """Returns the subset of SKILLS that appear in the given text."""
    text_lower = text.lower()
    found = []
    for skill in SKILLS:
        # word-boundary-ish check so "r" doesn't match inside "for", etc.
        pattern = r"(?<![a-zA-Z0-9])" + re.escape(skill) + r"(?![a-zA-Z0-9])"
        if re.search(pattern, text_lower):
            found.append(skill)
    return sorted(set(found))


def analyze(resume_text, jd_text):
    """
    Main entry point used by the Flask app.
    Returns a dict with the match score, matched skills, and missing skills.
    """
    score = calculate_match_score(resume_text, jd_text)

    resume_skills = set(find_skills_in_text(resume_text))
    jd_skills = set(find_skills_in_text(jd_text))

    matched_skills = sorted(resume_skills & jd_skills)
    missing_skills = sorted(jd_skills - resume_skills)
    extra_skills = sorted(resume_skills - jd_skills)

    if score >= 75:
        verdict = "Great match! Your resume aligns strongly with this job description."
    elif score >= 50:
        verdict = "Decent match — a few tweaks could make your resume stronger for this role."
    else:
        verdict = "Low match — consider adding more relevant skills/keywords from the job description."

    return {
        "score": score,
        "verdict": verdict,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "extra_skills": extra_skills,
    }
