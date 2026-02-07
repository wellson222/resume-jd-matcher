import file_reader
from sentence_transformers import SentenceTransformer, util
import re
import nltk
from nltk.corpus import stopwords
import pandas as pd

# Download stopwords from natural language tool kit once
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

stop_words = set(stopwords.words('english'))

def extract_relevant_text(text, doc_type="resume"):
    # Clean text
    text = re.sub(r'\n+', ' ', text).lower()
    text = re.sub(r'[0-9]+', '', text)  # Remove numbers
    
    relevant_parts = []
    
    if doc_type == "resume":
        # Get relevant skills, experience, projects from resume using pre-defined patterns
        patterns = ['python', 'machine learning', 'ml', 'sql', 'data', 'analytics', 
                   'pytorch', 'tensorflow', 'scikit', 'model', 'project', 'experience' , 'ai', 'artificial intelligence']
        for line in text.split('.'):
            line_words = [w for w in line.split() if w not in stop_words and len(w) > 2]
            if any(p in line for p in patterns) and len(line_words) > 3:
                relevant_parts.append(' '.join(line_words))
    
    else:  # Job description
        # Extract requirements/duties/skills sections from job description
        jd_patterns = ['requirements', 'skills', 'duties', 'responsibilities', 'python', 
                      'pytorch', 'tensorflow', 'scikit', 'analytics', 'ai', 'artificial intelligence', 'data']
        for pattern in jd_patterns:
            start = text.find(pattern)
            if start != -1:
                chunk = text[start:start+800]  # Next 800 chars
                words = [w for w in chunk.split() if w not in stop_words and len(w) > 2]
                relevant_parts.append(' '.join(words[:50]))  # Top 50 words
    
    return ' '.join(relevant_parts[:200])  # Max 200 chars

# Load PDFs
resume_raw = file_reader.read_pdf("resume.pdf")
job_raw = file_reader.read_pdf("job_description.pdf")

# Extract relevant content
resume_key = extract_relevant_text(resume_raw, "resume")
job_key = extract_relevant_text(job_raw, "job_description")

# Original full text for comparison
model = SentenceTransformer('all-MiniLM-L6-v2')

# KEY SECTIONS ONLY
resume_emb_key = model.encode([resume_key])
job_emb_key = model.encode([job_key])
key_score = util.cos_sim(resume_emb_key, job_emb_key)[0][0]

# FULL TEXT
resume_emb_full = model.encode([resume_raw])
job_emb_full = model.encode([job_raw])
full_score = util.cos_sim(resume_emb_full, job_emb_full)[0][0]

# Results table
results = pd.DataFrame({
    'Method': ['Key Sections Only', 'Full Text', 'Final Weighted'],
    'Score': [f"{key_score:.3f}", f"{full_score:.3f}"],
    'Content Preview': [
        f"Resume: {resume_key[:100]}...", 
        f"JD: {job_key[:100]}..."
    ]
})

print(results)
#print(f"\nResume keys extracted: {resume_key}")
#print(f"JD keys extracted: {job_key}")
