import io
import fitz  # PyMuPDF
from sentence_transformers import SentenceTransformer, util
import torch

# --- 1. Function to Load the AI Model ---
# This will be called ONCE by app.py and cached.
def load_model():
    """Loads the SentenceTransformer model."""
    print("Loading AI model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    print("Model loaded successfully.")
    return model

# --- 2. Function to Read Text from a PDF ---
def extract_text_from_pdf(pdf_file):
    """Extracts text from an uploaded PDF file."""
    try:
        # Open the PDF file directly from the in-memory bytes
        pdf_document = fitz.open(stream=pdf_file.read(), filetype="pdf")
        full_text = ""
        # Iterate through each page and extract text
        for page_num in range(len(pdf_document)):
            page = pdf_document.load_page(page_num)
            full_text += page.get_text()
            
        pdf_document.close()
        return full_text
    except Exception as e:
        print(f"Error reading PDF {pdf_file.name}: {e}")
        return None # Return None if reading fails

# --- 3. Function to Calculate Similarity ---
# IMPORTANT: It now takes the 'model' as an argument
def calculate_similarity(model, job_description, resume_text):
    """Calculates the cosine similarity score."""
    if not job_description or not resume_text:
        return 0.0
    try:
        # A) Convert text to "Embeddings" (the number lists)
        jd_embedding = model.encode(job_description, convert_to_tensor=True)
        resume_embedding = model.encode(resume_text, convert_to_tensor=True)
    
        # B) Calculate the similarity score
        cosine_score = util.cos_sim(jd_embedding, resume_embedding)
        
        # We'll return the score as a simple float (e.g., 0.88)
        return cosine_score.item()
    
    except Exception as e:
        print(f"Error calculating similarity: {e}")
        return 0.0

# --- 4. Main Function to Rank Resumes ---
# IMPORTANT: It now takes the 'model' as an argument
def rank_resumes(model, job_description, resume_files):
    """
    Takes the model, JD, and a list of uploaded resume files.
    Returns a sorted list of dictionaries with resume names and scores.
    """
    print("Starting resume ranking...")
    ranked_results = []
    
    for resume_file in resume_files:
        # 1. Read the text from the PDF
        resume_text = extract_text_from_pdf(resume_file)
        
        if resume_text:
            # 2. Calculate the match score
            score = calculate_similarity(model, job_description, resume_text)
            
            # 3. Save the result
            ranked_results.append({
                'name': resume_file.name,
                'score': score
            })
    
    # Sort the list of dictionaries by 'score' in descending order
    ranked_results.sort(key=lambda x: x['score'], reverse=True)
    
    print("Ranking complete.")
    return ranked_results