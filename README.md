# SAHAYAK — Citizen Welfare & Government Scheme Advisory Portal

An AI-powered Indian government welfare scheme discovery portal built with **FastAPI** and a clean, GIGW-inspired responsive web interface (no Streamlit, no user-entered API keys).

## Features
- **Authentic Citizen Portal UI:** Utility accessibility bar (`A- / A / A+`, High-Contrast toggle, `English / हिन्दी` switch), civic emblem, tricolor header, sticky navigation, official advisory strip, and structured print-ready footer.
- **Applicant Profile & e-Sahayak Digital Benefits Card:** Live preview with client-side photo upload, deterministic SVG barcode, PNG download, and print support.
- **5-Step Eligibility Finder:** Demographics, location & ration card, financial/housing slabs, conditional Student/Farmer/MSME fields, household composition, and 12 priority daily needs.
- **Personalized Scheme Advisory Report:** Structured Central & State scheme cards, estimated monthly/annual/insurance KPIs, filtering & search, save/bookmark support, daily entitlements, interactive weekly action checklist, scam warnings, and Markdown export.
- **Consolidated Document Checklist:** Automatically aggregates unique required documents across matched schemes with browser-saved progress tracking.
- **24×7 Ask Sahayak (AI):** Context-aware citizen assistant supporting English, Hindi, and Hinglish.
- **Helplines & FAQs:** National toll-free helpline directory and expandable FAQ accordion.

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
