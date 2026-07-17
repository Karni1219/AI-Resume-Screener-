# AI Resume Screener

A beginner-friendly Python + AI project: upload a resume (PDF) and paste a
job description — get an instant match score, plus which skills you have
and which ones you're missing for that role.

## How it works (good for viva explanation)

Two simple, well-known NLP techniques power this project:

1. **TF-IDF + Cosine Similarity** (`scikit-learn`)
   The resume text and job description text are converted into numeric
   vectors based on word importance (TF-IDF), then compared using cosine
   similarity — a standard way to measure how "close" two pieces of text
   are. This gives the overall match score (0–100%).

2. **Keyword matching against a curated skills list**
   A list of ~70 common tech + soft skills (`skills_list.py`) is searched
   for in both texts. This shows exactly *which* skills matched, which
   ones are missing, and which extra skills the resume has that the job
   description didn't ask for — much more actionable than a single score.

## Project structure

```
resume_screener/
├── app.py                     # Flask routes (upload form + result page)
├── screener.py                  # Core AI logic: PDF text extraction, cleaning, scoring
├── skills_list.py              # Master list of skills used for keyword matching
├── requirements.txt
├── sample_resume.txt          # Sample resume text (convert to PDF to test)
├── sample_job_description.txt # Sample JD to test against
├── templates/
│   ├── index.html                # Upload form
│   └── result.html                 # Score + skill comparison
└── static/
    └── style.css
```

## Running it locally

```bash
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5001`, upload a resume PDF, paste a job description,
and click **Analyze Match**.

### Testing with the sample files

`sample_resume.txt` and `sample_job_description.txt` are included so you
can test without your own files. Convert the sample resume to PDF first
(any "print to PDF" / online converter works), then upload it along with
the sample job description text.

## Example output

- **Score**: 0–100% overall match, based on TF-IDF similarity
- **Matched Skills**: skills present in both the resume and job description
- **Missing Skills**: skills the job description mentions but the resume doesn't
- **Extra Skills**: skills on the resume not explicitly asked for in the JD

## Possible future improvements (good viva talking points)

- Replace the fixed skills list with a proper Named Entity Recognition (NER) model
- Support multiple resume formats (DOCX, scanned PDFs via OCR)
- Weight skills by importance (e.g. "must-have" vs "nice-to-have" in the JD)
- Add a history/dashboard to track match scores across multiple job applications
- Use word embeddings (e.g. spaCy or sentence-transformers) instead of TF-IDF
  for a more semantic (not just keyword-based) match score
