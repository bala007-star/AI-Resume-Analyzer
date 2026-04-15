import streamlit as st
import google.generativeai as genai
import PyPDF2 as pdf
import json
import os

import os
from dotenv import load_dotenv

# --- Configuration & API Setup ---
load_dotenv() # This loads the variables from .env
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=GOOGLE_API_KEY)



# --- Core Logic Functions ---

def get_ai_analysis(resume_text, jd_text=""):
    """Analyzes the resume (optionally against a JD) and returns structured JSON."""
    model = genai.GenerativeModel('gemini-3-flash-preview')
    
    analysis_context = "Analyze this resume."
    if jd_text:
        analysis_context = f"Analyze this resume specifically against this Job Description: {jd_text}"

    prompt = f"""
    You are a Senior Technical Recruiter and ATS Specialist. {analysis_context}
    
    You MUST respond ONLY with a valid JSON object. Do not include markdown backticks or the word 'json'.
    
    Required JSON Structure:
    {{
        "overall_score": (int 1-100),
        "profile_summary": "A 2-sentence professional overview",
        "strengths": ["list of 3-4 key strengths"],
        "weaknesses": ["list of 2-3 areas needing growth"],
        "missing_keywords": ["specific skills or tools mentioned in JD but missing in resume"],
        "improvement_suggestions": ["actionable steps to improve the resume"]
    }}

    Resume Content: {resume_text}
    """
    
    response = model.generate_content(prompt)
    return response.text

def get_optimized_bullet(weak_bullet):
    """Rewrites a boring bullet point into a high-impact achievement."""
    model = genai.GenerativeModel('gemini-3-flash-preview')
    prompt = f"""
    Rewrite the following resume bullet point to be high-impact and result-oriented. 
    Use the 'Action Verb + Task + Result' formula.
    
    Original: {weak_bullet}
    
    Provide the response as:
    Enhanced: [The new bullet]
    Impact: [Briefly explain why this is better]
    """
    response = model.generate_content(prompt)
    return response.text

def extract_text_from_pdf(uploaded_file):
    """Parses PDF and handles basic text extraction."""
    try:
        reader = pdf.PdfReader(uploaded_file)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        st.error(f"Error reading PDF: {e}")
        return None

# --- Streamlit UI Layout ---

st.set_page_config(page_title="AI Resume Intelligence", page_icon="📄", layout="wide")

# Custom Styling
st.markdown("""
    <style>
    /* Fixes the white-on-white text in metrics */
    [data-testid="stMetricValue"] { color: #1f77b4 !important; }
    [data-testid="stMetricLabel"] { color: #31333F !important; }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #e6e9ef;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("📄 AI Resume Intelligence Suite")
st.markdown("Elevate your professional profile with AI-driven insights.")

# Navigation Tabs
tab1, tab2 = st.tabs(["📊 Comprehensive Analysis", "✍️ Bullet Point Enhancer"])

# --- TAB 1: RESUME ANALYZER ---
with tab1:
    col_input, col_output = st.columns([1, 2], gap="large")

    with col_input:
        st.subheader("Upload & Context")
        uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
        jd_input = st.text_area("Job Description (Optional)", height=200, placeholder="Paste the target JD here for a match score...")
        
        analyze_btn = st.button("Run Full Analysis", use_container_width=True, type="primary")

    with col_output:
        if analyze_btn and uploaded_file:
            with st.spinner('🔍 AI is scanning and scoring your resume...'):
                # 1. Extraction
                resume_text = extract_text_from_pdf(uploaded_file)
                
                if resume_text:
                    # 2. AI Processing
                    raw_ai_output = get_ai_analysis(resume_text, jd_input)
                    
                    try:
                        # 3. JSON Cleaning & Parsing
                        clean_json = raw_ai_output.replace("```json", "").replace("```", "").strip()
                        data = json.loads(clean_json)
                        
                        # 4. Visualization
                        st.subheader("Analysis Results")
                        
                        # Top Metrics
                        m1, m2 = st.columns(2)
                        with m1:
                            st.metric("Overall Match Score", f"{data['overall_score']}%")
                        with m2:
                            st.progress(data['overall_score'] / 100)

                        st.markdown(f"**Profile Summary:** {data['profile_summary']}")
                        
                        # Detailed Breakdown
                        st.divider()
                        d_col1, d_col2 = st.columns(2)
                        
                        with d_col1:
                            st.write("### ✅ Strengths")
                            for s in data['strengths']: st.write(f"- {s}")
                            
                            st.write("### 💡 Suggestions")
                            for sug in data['improvement_suggestions']: st.write(f"- {sug}")

                        with d_col2:
                            st.write("### ⚠️ Weaknesses")
                            for w in data['weaknesses']: st.write(f"- {w}")

                            st.write("### 🔍 Missing Keywords")
                            if data['missing_keywords']:
                                for m in data['missing_keywords']: st.info(f"Missing: {m}")
                            else:
                                st.success("No major keywords missing!")
                        

                        st.divider()
                        st.subheader("📥 Download Analysis Report")
                    
                    # Prepare the text for the download
                        report_content = f"""
                        RESUME ANALYSIS REPORT
                        -----------------------
                        Overall Score: {data['overall_score']}%
                    
                        Profile Summary:
                        {data['profile_summary']}
                    
                        Strengths:
                        {', '.join(data['strengths'])}
                    
                        Weaknesses:
                        {', '.join(data['weaknesses'])}
                    
                        Suggestions:
                        {', '.join(data['improvement_suggestions'])}
                        """
                    
                        st.download_button(
                        label="Download Analysis as TXT",
                        data=report_content,
                        file_name=f"Resume_Report_{data['overall_score']}.txt",
                        mime="text/plain",
                    )

                    except Exception as e:
                        st.error("There was an error parsing the AI response. Please try again.")
                        with st.expander("Show Raw Output"):
                            st.text(raw_ai_output)
        elif analyze_btn and not uploaded_file:
            st.warning("Please upload a PDF file first.")
        else:
            st.info("Waiting for upload and analysis...")

# --- TAB 2: BULLET POINT ENHANCER ---
with tab2:
    st.header("Action Verb & Impact Optimizer")
    st.write("Transform generic responsibilities into quantifiable achievements.")
    
    weak_bullet = st.text_input("Enter a resume bullet point:", placeholder="e.g., Handled customer complaints.")
    
    if st.button("Enhance Achievement"):
        if weak_bullet:
            with st.spinner('Polishing...'):
                enhanced_text = get_optimized_bullet(weak_bullet)
                st.subheader("Optimized Result")
                st.success(enhanced_text)
        else:
            st.warning("Please enter a bullet point to optimize.")

# Footer
st.divider()
st.caption("Developed for [AI-Resume Analyzer] | Powered by BN's AI Expertise")