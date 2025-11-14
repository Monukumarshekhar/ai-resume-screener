import streamlit as st
import io
# Import our "brain" functions from model.py
from model import load_model, rank_resumes 

# --- Page Setup ---
st.set_page_config(
    page_title="AI Resume Screener",
    page_icon="🤖",
    layout="wide"
)

# --- Model Caching ---
# We use @st.cache_resource to load the AI model only ONCE.
# This makes the app much faster.
@st.cache_resource
def get_model():
    return load_model()

# Load the model (this will only run the first time)
model = get_model()

st.title("🤖 AI-Powered Resume Screener")
st.write("Upload a job description and resumes to find the best-matched candidates.")

# --- Layout ---
col1, col2 = st.columns(2)

# --- Column 1: Job Description ---
with col1:
    st.header("1. Paste Job Description")
    jd_text = st.text_area("Job Description:", height=400, placeholder="Paste the job description text here...")

# --- Column 2: Upload Resumes ---
with col2:
    st.header("2. Upload Resumes")
    uploaded_resumes = st.file_uploader(
        "Upload candidate resumes (PDF files only):",
        type="pdf",
        accept_multiple_files=True
    )
    
    if uploaded_resumes:
        st.success(f"{len(uploaded_resumes)} resume(s) uploaded successfully!")
        for resume in uploaded_resumes:
            st.write(resume.name)

# --- Analyze Button & Results ---
st.header("3. Analyze and Rank")
analyze_button = st.button("Find Best Matches", type="primary")

if analyze_button:
    if jd_text and uploaded_resumes:
        # Show a "loading" spinner while it works
        with st.spinner("Analyzing resumes... This may take a moment."):
            
            # === THIS IS THE REAL CODE ===
            # This is where we call our AI "brain"
            ranked_results = rank_resumes(model, jd_text, uploaded_resumes)
            
            st.success("Analysis Complete!")
            
            st.subheader("Top Matches:")
            
            # Display the REAL ranked list
            for i, result in enumerate(ranked_results):
                # Format the score as a percentage
                score_percentage = result['score'] * 100
                # Display the file name and the real score
                st.write(f"**{i+1}. {result['name']}** - {score_percentage:.2f}% Match")

    else:
        st.error("Please paste a job description AND upload at least one resume.")