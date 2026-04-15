**AI Resume Intelligence Suite**



An AI-powered web application for instant resume scoring, feedback, and optimization.



**Project Overview**



This application allows users to upload a PDF resume and receive a deep, structured analysis. It evaluates the profile, provides a match score, identifies strengths/weaknesses, and offers a specialized "Bullet Point Enhancer" to improve the quality of job descriptions using result-oriented language.



🛠️ **Setup Instructions**



1. Prerequisites



Python 3.10



A Google Gemini API Key (Get one at Google AI Studio)



2. Installation



Install Dependencies:



Bash

pip install streamlit google-generativeai PyPDF2



Configure API Key:



I take the API key from the Google AI Studio using my Google account. Copy the API key and paste it in the app.py file.







3. Run the App



Bash

streamlit run app.py



**Architecture & Flow**



* User Layer: Streamlit-based web interface for file uploading and JD(Job Description) input.



* Extraction Layer: PyPDF2 parses the raw text from the uploaded PDF.



* Intelligence Layer: The text is sent to the Gemini 3 Flash model with a specific system-prompt (Role Prompting).



* Parsing Layer: The AI returns a JSON-formatted response which is validated and cleaned by the backend.



* Presentation Layer: Data is rendered into a visual dashboard using metrics, progress bars, and informative status boxes.



🤖 **AI Tools & Models Used**



Core Model: gemini-3-flash-preview (2026 Stable Release).



Why? It offers the best balance of speed (latency) and structured output reliability for real-time web applications.



Framework: Google Generative AI Python SDK.



✍️ **Prompts Used**



1. The Analysis Prompt (Role Prompting)

"You are a Senior Technical Recruiter and ATS Specialist. Analyze this resume [optionally against this JD]. You MUST respond ONLY with a valid JSON object. Structure: {overall_score, profile_summary, strengths, weaknesses, missing_keywords, improvement_suggestions}."



2. The Enhancer Prompt (Formula-based)

"Act as a professional resume writer. Rewrite the following resume bullet point to be high-impact and result-oriented. Use the 'Action Verb + Task + Result' formula."



🤖 **AI Collaboration Disclosure**



I utilized Gemini 3 Flash as an AI coding assistant to accelerate the development of this project. Below is the breakdown of the collaboration:



1. Where and How AI was used:



* AI was used to generate the initial structure of the Streamlit application and the integration logic for the Google Generative AI SDK.



* I collaborated with the AI to refine the "System Prompt" to ensure the model returned a consistent, structured JSON object instead of conversational text.



* The AI provided Streamlit metrics and to create the professional dashboard layout.



Feature Expansion: The "Bullet Point Enhancer" logic and the Job Description matching functionality were architected based on AI suggestions for adding "Nice-to-Have" value.



2. Manual Verification & Fixes:



Despite using AI, several parts required manual intervention and debugging:



* Model Versioning Fix (this is a Critical issue): The AI initially suggested using gemini-1.5-flash. However, this resulted in a 404 NotFound error because that model version had been retired. I had to manually research the current 2026 API documentation and update the model to gemini-3-flash-preview.



* JSON Parsing Logic: The AI-generated JSON occasionally included Markdown backticks (```json). I manually implemented a string-cleaning function (.replace()) to prevent the application from crashing during json.loads().



* Environment Security: The AI originally provided code with the API key hardcoded. I manually refactored the code to use python-dotenv and created a .gitignore file to ensure the API key was not leaked to GitHub.



UI Color Correction: The AI’s initial CSS resulted in white text on a white background for the score metrics. I had to manually inspect the Streamlit HTML components using browser dev tools and write specific CSS overrides to ensure high contrast and readability.



📈 **Evaluation & Insights**



✅ **What Worked Well**



* Structured Output: Forcing the AI to return JSON (and stripping markdown backticks) ensured the frontend never crashed due to text formatting issues.



* The AI successfully identified nuances like chronological inconsistencies (e.g., catching future-dated projects), which a standard keyword-based ATS would miss.



* Gemini 3 Flash provided analysis in under 3 seconds, making the app feel responsive.





📋 **Assumptions Made**



* Resume should be in PDF format
* This is a demo project (not production-ready security)
* Score is based on overall quality, not just keywords



Developed by: Balanantham S

Date: April 2026

