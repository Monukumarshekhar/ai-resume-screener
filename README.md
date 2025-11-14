# 🤖 AI-Powered Resume Screener

## 🚀 Live Demo

[**Click here to view the live web app!**](https://ai-resume-screener-5n2mu5dngawccaltz4dzty.streamlit.app/)

This is an advanced resume screening tool that goes beyond simple keyword matching. It's a Streamlit web app that uses a **Transformer (Sentence-BERT)** model to perform **semantic search**, ranking resumes based on their *conceptual meaning* against a job description.

---

## 🚀 The Core Problem This Solves

Traditional Applicant Tracking Systems (ATS) are "dumb." They just use keyword matching.
* **ATS Fails:** If a job asks for "ETL experience" and a great resume says "built data pipelines," the ATS sees 0% match and rejects the candidate.
* **My Solution:** My tool understands that "ETL" and "data pipelines" are semantically the same *concept*. It would correctly identify this candidate as a strong match.

---

## 🔬 Key Engineering Finding (The 80/20 Rule)

This project's key finding was not just the model, but debugging its "failures."
* **Test 1:** When I compared a **good Job Description** to my **fancy, two-column PDF resume**, the model gave a low **54%** score.
* **Test 2:** When I compared the *same* JD to a **simple, single-column text PDF** of my resume, the score jumped to **80%**.

**This proved:**
1.  The **semantic matching (Brain #2)** works perfectly.
2.  The **real-world bottleneck** is not the AI model, but the **PDF parser (Brain #1)**. Simple parsers (like the one I used) can't read "fancy" layouts, resulting in jumbled text and a bad score.

This highlights the critical difference between a simple parser and a true **Document AI** (`LayoutLM`) model, which would be the clear next step for a production-grade version.

---

## 🛠️ Tech Stack
* **AI / ML:** `sentence-transformers` (Sentence-BERT), `torch`, `scikit-learn` (for cosine similarity)
* **PDF Parsing:** `PyMuPDF`
* **Web App:** `Streamlit`
* **Deployment:** `Streamlit Community Cloud`, `Git`, `Git LFS` (for the model)

## 💻 How to Run Locally
1.  `git clone ...`
2.  `python -m venv venv`
3.  `.\venv\Scripts\activate`
4.  `pip install -r requirements.txt`
5.  `streamlit run app.py`
