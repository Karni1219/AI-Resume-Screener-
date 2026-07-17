"""
skills_list.py
---------------
A hand-curated list of common tech + soft skills used to spot which
skills a resume actually mentions vs. which ones a job description
is asking for. Beginner-friendly approach: plain keyword matching
instead of a heavy NLP model — easy to explain in a viva, easy to
extend by just adding more strings to this list.
"""

SKILLS = [
    # Programming languages
    "python", "java", "c++", "c", "javascript", "typescript", "sql", "r", "php", "go", "kotlin", "swift",

    # Web / backend
    "flask", "django", "fastapi", "react", "node.js", "node", "express", "rest api", "html", "css",
    "bootstrap", "tailwind",

    # Data / AI / ML
    "machine learning", "deep learning", "nlp", "natural language processing", "computer vision",
    "pandas", "numpy", "scikit-learn", "sklearn", "tensorflow", "pytorch", "keras", "data analysis",
    "data visualization", "matplotlib", "seaborn", "power bi", "tableau", "statistics",

    # Databases
    "mysql", "postgresql", "sqlite", "mongodb", "oracle", "firebase",

    # Tools / platforms
    "git", "github", "docker", "kubernetes", "aws", "azure", "gcp", "linux", "jira", "postman",

    # Networking / cybersecurity (kept since it's common on fresher resumes)
    "networking", "cybersecurity", "network security", "firewall", "cisco packet tracer", "wireshark",

    # Soft skills
    "communication", "teamwork", "leadership", "problem solving", "time management",
    "self-motivation", "adaptability", "critical thinking", "collaboration",
]
