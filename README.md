# SAHAYAK — Government Jobs & Citizen Welfare Advisory Portal

An AI-powered Indian **Government Jobs, Recruitment & Citizen Welfare Scheme** portal built with **FastAPI** and a GIGW-inspired responsive web interface (no Streamlit, no user-entered API keys).

## Features
- **Government Jobs & Recruitment Finder:** Matches age (with automatic OBC, SC/ST, EWS, and PwBD relaxation rules), qualification, stream, and state against Central exams (`SSC`, `UPSC`, `Railways RRB`, `Banking`, `Defence`, `PSU`), State PSC/Police/Teaching vacancies, and Apprenticeships / India Post GDS. Includes 7th CPC pay levels, selection stages, official board links, save/bookmark support, 90-day preparation roadmap checklist, fake job scam alerts, and `.md` export.
- **Floating Sahayak Guide Chatbot:** Always-available bottom-right website navigator chatbot that answers *"Where is...?"* queries and general job/scheme questions in English, Hindi, or Hinglish—with clickable in-chat action buttons that jump straight to the right page, demo profile, language switch, or official portal.
- **Authentic Citizen Portal UI:** Utility accessibility bar (`A- / A / A+`, High-Contrast toggle, `English / हिन्दी` switch), civic emblem, tricolor header, sticky navigation, anti-scam advisory strip, and structured print-ready footer.
- **Applicant Profile & e-Sahayak Digital Benefits Card:** Live preview with client-side photo upload, deterministic SVG barcode, PNG download, and print support.
- **5-Step Welfare Scheme Finder & Advisory Report:** Demographics, location & ration card, financial/housing slabs, conditional Student/Farmer/MSME fields, household composition, 12 daily life needs, structured scheme cards, estimated benefit KPIs, weekly action checklist, and `.md` export.
- **Consolidated Document Checklist & 24×7 AI Desk:** Auto-aggregated document readiness tracker with saved progress, deep Q&A desk aware of both active job & scheme reports, national toll-free helpline directory (`1514`, `14555`, `155261`, `1967`, `1930`), and FAQ accordion.

## Setup & Run
1. Copy `.env.example` to `.env` and set your `GEMINI_API_KEY`.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the portal:
   ```bash
   uvicorn server:app --host 0.0.0.0 --port 8000
   ```
4. Open `http://localhost:8000`.
