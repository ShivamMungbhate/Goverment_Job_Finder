# SAHAYAK | सहायक — Government Jobs & Citizen Welfare Advisory Portal

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Render-046a38?style=for-the-badge&logo=render)](https://goverment-job-finder.onrender.com)
[![Python](https://img.shields.io/badge/Python-3.11+-134a8e?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Gemini AI](https://img.shields.io/badge/Gemini-AI%20Advisor-d95b16?style=for-the-badge)](https://ai.google.dev/)

> **Discover Government Jobs, Exams & Welfare Schemes You Deserve — All in One Place.**  
> *आपका हक, आपके द्वार • रोजगार और कल्याण एक स्थान पर*

**Live Deployment:** **https://goverment-job-finder.onrender.com**  
**GitHub Repository:** **https://github.com/ShivamMungbhate/Goverment_Job_Finder**

---

## Table of Contents

- [The Problem We Are Solving](#the-problem-we-are-solving)
- [Our Solution](#our-solution)
- [Key Features](#key-features)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [API Endpoints](#api-endpoints)
- [Environment Variables](#environment-variables)
- [Run Locally](#run-locally)
- [Deploy with Docker](#deploy-with-docker)
- [Deployment (Render & Custom `.in` Domain)](#deployment-render--custom-in-domain)
- [Security & Privacy](#security--privacy)
- [Disclaimer](#disclaimer)
- [Future Roadmap](#future-roadmap)
- [Author](#author)

---

## The Problem We Are Solving

Every year, millions of Indian citizens and job seekers miss out on government careers and welfare entitlements they legally qualify for because of five major barriers:

1. **Fragmented Portals:** Recruitment notices and welfare schemes are scattered across hundreds of Central and State websites (`ssc.gov.in`, `upsc.gov.in`, `ibps.in`, `rrbcdg.gov.in`, `myscheme.gov.in`, state PSCs, and e-District portals).
2. **Complex Eligibility & Age-Relaxation Rules:** Citizens struggle to calculate whether they qualify across OBC (`+3 yrs`), SC/ST (`+5 yrs`), EWS, PwBD, gender, income, land-holding, ration card, and state domicile criteria.
3. **Language & Jargon Barriers:** Official notifications use dense legal/administrative language that makes it hard for rural, student, and first-generation applicants to understand benefits, pay scales, documents, or application steps.
4. **Navigation Confusion:** First-time visitors often don't know *where* to start, *which* documents to prepare first, or *where* to download forms and check official links.
5. **Middlemen & Fake-Job Scams:** Applicants frequently lose money to fraudulent WhatsApp/SMS job offers, fake agents charging high fees for free government registrations, and OTP phishing.

---

## Our Solution

**Sahayak** is an AI-powered, **zero-login, zero-API-key-prompt**, GIGW-inspired web portal that acts as a unified **Government Jobs & Citizen Welfare Advisor**. A visitor enters their basic details once and gets:

- Personalized **Central & State government job/exam matches** with real category age relaxation, 7th CPC pay levels, selection stages, and official recruitment board links.
- Personalized **Central & State welfare scheme matches** with estimated monthly/annual benefit values, healthcare cover, required documents, and weekly action items.
- A built-in **floating Sahayak Guide chatbot** that solves *"Where is...?"* navigation queries with **clickable buttons** jumping straight to the right page, demo profile, language switch, or official portal.
- Downloadable **e-Sahayak Digital Benefits Card (PNG)**, printable advisory reports, `.md` exports, and an auto-compiled **Document Readiness Checklist**.

---

## Key Features

### 1. Government Jobs & Recruitment Finder
- Covers **10 recruitment sectors**: SSC, UPSC, Railways (RRB), Banking & Insurance, Defence Forces, State PSC & Clerical, Police & Paramilitary, Teaching & Research, PSU & Technical/Engg, and India Post & Apprenticeships.
- Applies real **category & PwBD age-relaxation rules** (`OBC`, `SC`, `ST`, `EWS`, `PwBD`) based on candidate age, gender, qualification, stream, and domicile state.
- Separates matches into **Central Government Exams**, **State Government Jobs**, and **Apprenticeships / India Post GDS / Immediate Entry**.
- Each job card displays: **7th CPC Pay Level & salary range**, eligibility/age-limit status, qualification match, selection process pipeline (`Tier-1 → Tier-2 → DV`), notification window, application fee, prep tip, **Save/Bookmark** (`localStorage`), direct **official board link**, and one-click **Ask AI Prep Plan & Syllabus**.
- Includes an interactive **90-Day Action & Exam Preparation Roadmap** checklist, **Fake Job Scam Alerts**, filter tabs & search, **Download `.md`**, **Print Job Plan**, and **3 quick job-seeker demo profiles** (`Graduate SSC/Bank`, `12th Pass Defence/RRB`, `10th Pass GDS/Police`).
- Supports **Sync from Citizen Profile** to avoid re-entering data.

### 2. 5-Step Welfare Scheme Eligibility Finder & Report
- Guided wizard covering **36 States & Union Territories**:
  1. **Personal & Demographics** (Age, Gender, Category, Religion, Disability, Marital Status)
  2. **Location & Ration** (State/UT, District, Rural/Urban/Tribal, BPL Card, Ration Card Type)
  3. **Financial & Housing** (Annual Income with quick slab chips, Land Ownership, Bank & Jan Dhan Account, Home Ownership)
  4. **Education & Employment** (Qualification, conditional **Student**, **Farmer**, and **MSME/Udyam** fields)
  5. **Household & Daily Life Needs** (Family count, children ages, pregnant woman, senior citizen, single parent, and 12 selectable daily life needs)
- Generates a structured **Scheme Advisory Report** with:
  - Reference ID & timestamp
  - **KPI Summary Strip**: Estimated Monthly Benefit, Annual Cash & Subsidies Value, Health/Insurance Cover, and Total Schemes Identified (Indian `₹` formatting)
  - **Central Schemes**, **State-Specific Schemes**, and **Worth Checking** cards with filter tabs, search, and Save/Bookmark
  - **Daily / Monthly Entitlements**, interactive **Urgent Action Checklist** with progress bar, **Common Mistakes & Scam Warnings**, **Official Apps & Portals**, **Download `.md`**, and **Print Official Report**
- Includes **3 instant citizen demo profiles** (`Ramesh Kumar — Farmer, UP`, `Sunita Devi — Widow, MH`, `Aarav Ansari — Student, Bihar`).

### 3. Floating Sahayak Guide (Site-Navigator Chatbot)
- Accessible from every page via the bottom-right **"Need Help? Ask Sahayak"** button.
- Solves **"Where is...?"** queries (e.g., *"Where are Govt Jobs?"*, *"Where do I download my e-Card?"*, *"Where can I switch to Hindi?"*, *"Where do I report a fake job scam?"*).
- Returns **validated clickable action buttons** inside the chat that jump directly to portal views, load demo profiles, switch languages (`English / हिन्दी`), toggle High-Contrast mode, or open official `.gov.in` portals.
- Features quick shortcut chips, typing indicator, conversation reset, `Escape` key support, and mobile-responsive drawer layout.

### 4. Applicant Profile & e-Sahayak Digital Benefits Card
- Live preview styled as a crisp digital pass with applicant name, Govt ID (`Aadhaar`, `PAN`, `Voter ID`, `Ration Card`, `Passport`, `Driving License`), mobile, email, state, and reference signature.
- **Client-side photo upload** (stays in the browser; never uploaded to a server).
- Deterministic **SVG barcode**, **Download Card (PNG)** via HTML5 Canvas, and **Print e-Card**.

### 5. Consolidated Document Readiness Checklist
- Automatically extracts and deduplicates every document required across your matched welfare schemes.
- Shows which schemes need each document, saves checked progress in `localStorage`, and includes quick guides for **Income/Caste/Residence certificates**, **Aadhaar DBT bank seeding**, and **UDID Disability Card**.

### 6. 24×7 Ask Sahayak (AI Desk)
- Full-page conversational assistant in **English, Hindi, or Hinglish**.
- Grounded in your active **citizen profile**, **matched schemes**, and **matched government jobs**.
- Includes one-click suggested prompts for OTT/OTR steps, Hindi explanations, DBT checks, CSC fees, and scam prevention.

### 7. National Helpline Directory, FAQs & Accessibility
- Built-in **Helpdesk** with click-to-call official numbers: **NCS (`1514`)**, **SSC**, **UPSC**, **PM-KISAN (`155261`)**, **Ayushman Bharat (`14555`)**, **Ration/PDS (`1967`)**, **NSP**, **Ujjwala (`1906`)**, **Elder Line (`14567`)**, **Women (`181`)**, **Cyber Fraud & Fake Jobs (`1930`)**, and **UIDAI (`1947`)**.
- **GIGW-inspired Accessibility Bar**: `Skip to Main Content`, font resize (`A-` / `A` / `A+`), **High-Contrast Mode**, live **English / हिन्दी** toggle, anti-scam advisory banner, and clean `@media print` layouts.

---

## Architecture

```mermaid
flowchart LR
    U["Citizen / Job Seeker (Browser)"] --> UI["Responsive Portal UI\n(HTML / CSS / Vanilla JS)"]
    UI -->|"GET /api/config\nGET /api/health"| API["FastAPI Backend\n(server.py)"]
    UI -->|"POST /api/find-jobs\nPOST /api/find-schemes"| API
    UI -->|"POST /api/site-chat\nPOST /api/ask-sahayak"| API
    UI -->|"POST /api/export-markdown\nPOST /api/export-jobs-markdown"| API
    API --> ENV[".env / Host Env Vars\n(GEMINI_API_KEY)"]
    API -->|"REST generateContent\n+ Model Fallback"| AI["Google Gemini API\n(gemini-3.5-flash-lite)"]
```

- **Zero frontend build step** — FastAPI serves `static/` directly for fast startup and simple deployment.
- **Automatic Gemini model fallback** — configured via `GEMINI_MODEL` (defaults to `gemini-3.5-flash-lite`, falling back to `gemini-flash-lite-latest` and `gemini-3.5-flash`).
- **Browser-local persistence** — saved jobs, saved schemes, checked action items, and document checklists persist in `localStorage`.

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| **Backend** | Python 3.11+, FastAPI, Uvicorn, Pydantic v2 |
| **AI Engine** | Google Gemini API (`generativelanguage.googleapis.com`) via `requests` |
| **Config & Secrets** | `python-dotenv` (`.env` locally, host env vars in production) |
| **Frontend** | Semantic HTML5, CSS3 (custom variables, responsive grid, print CSS), Vanilla JavaScript |
| **Typography** | Google Fonts — `Noto Sans` & `Noto Sans Devanagari` (English + हिन्दी) |
| **Card Export** | HTML5 Canvas (client-side PNG rendering) + deterministic inline SVG barcode |
| **Containerization** | Docker (`python:3.11-slim`) |
| **Hosting** | Render (live) — compatible with Railway & Google Cloud Run |

---

## Project Structure

```text
.
├── .env.example        # Environment variable template (safe to commit)
├── .gitignore          # Excludes .env, caches, virtualenvs, logs
├── Dockerfile          # Production container image
├── README.md           # Project documentation
├── requirements.txt    # Python dependencies
├── server.py           # FastAPI app, Gemini integration, API endpoints
└── static/
    ├── index.html      # Complete multi-view portal & floating chatbot markup
    ├── styles.css      # Government-portal design system, responsive & print CSS
    └── app.js          # All interactive views, i18n, e-Card PNG export, AI wiring
```

---

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Serves the main Sahayak web portal (`static/index.html`) |
| `GET` | `/api/health` | Health check returning service status, model, and whether AI is configured (never exposes the key) |
| `GET` | `/api/config` | Returns Indian states, job sectors, official portals, daily needs, demo presets, helplines, and FAQs |
| `POST` | `/api/find-jobs` | Matches candidate age, category relaxation, qualification & state against Central, State & Apprenticeship tracks |
| `POST` | `/api/export-jobs-markdown` | Exports the Government Jobs report as a downloadable `.md` file |
| `POST` | `/api/find-schemes` | Matches citizen household profile against Central & State welfare schemes with estimated ₹ benefits |
| `POST` | `/api/export-markdown` | Exports the Welfare Scheme report as a downloadable `.md` file |
| `POST` | `/api/ask-sahayak` | Multi-turn context-aware AI advisor for both jobs and welfare schemes |
| `POST` | `/api/site-chat` | Floating site-navigator chatbot returning `{ reply, actions[] }` with validated UI navigation buttons |

---

## Environment Variables

| Variable | Required | Default | Description |
| --- | --- | --- | --- |
| `GEMINI_API_KEY` | Yes | — | Google Gemini API key (server-side only; never exposed to users) |
| `GEMINI_MODEL` | No | `gemini-3.5-flash-lite` | Primary Gemini model name |
| `PORT` | No | `8000` | Port used when running `server.py` directly |

---

## Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ShivamMungbhate/Goverment_Job_Finder.git
   cd Goverment_Job_Finder
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables:**
   ```bash
   cp .env.example .env
   ```
   Open `.env` and add your Gemini API key:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   GEMINI_MODEL=gemini-3.5-flash-lite
   PORT=8000
   ```

4. **Start the server:**
   ```bash
   uvicorn server:app --host 0.0.0.0 --port 8000
   ```

5. **Open in browser:**  
   Visit **http://localhost:8000**

---

## Deploy with Docker

```bash
docker build -t sahayak-portal .
docker run -p 8000:8000 -e GEMINI_API_KEY=your_key -e GEMINI_MODEL=gemini-3.5-flash-lite sahayak-portal
```

---

## Deployment (Render & Custom `.in` Domain)

### Deployed on Render
- **Live URL:** **https://goverment-job-finder.onrender.com**
- **Root Directory:** *(leave blank — all files live at the repository root)*
- **Branch:** `main`
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `uvicorn server:app --host 0.0.0.0 --port $PORT`
- **Environment Variables:** `GEMINI_API_KEY`, `GEMINI_MODEL`

*(Note: On Render's free tier, the service sleeps after ~15 minutes of inactivity and may take ~30–50 seconds to wake up on the first request.)*

### Connecting a `.in` Custom Domain
1. Register a `.in` domain from a registrar (e.g., Hostinger, GoDaddy, BigRock, or Namecheap).
2. In **Render → Settings → Custom Domains**, add your domain.
3. Add the provided `CNAME` / `A` DNS records in your registrar's DNS panel.
4. Free HTTPS/SSL activates automatically.

---

## Security & Privacy

- **Server-Side Secrets Only:** `GEMINI_API_KEY` is loaded strictly from `.env` / host environment variables on the backend and is **never** sent to the browser or requested from users.
- **Git Protection:** `.env` and `*.env` are explicitly ignored in `.gitignore` (only `.env.example` is committed).
- **Local Photo Processing:** Uploaded e-Sahayak Card photographs are rendered strictly client-side via `FileReader` and HTML5 Canvas — never transmitted to or stored on the backend.
- **Output & Action Safety:** All AI-generated text is HTML-escaped against XSS, URLs are validated (`http(s)` only), and site-chatbot navigation buttons are strictly checked against server-side allowlists.

---

## Disclaimer

Sahayak is an **independent, AI-assisted informational portal** created to help citizens and job seekers discover relevant Indian government schemes and recruitment tracks more easily. It is **not** affiliated with any government ministry or recruitment board.  
Because official vacancy counts, exam dates, fees, and scheme eligibility thresholds change via government notifications, always verify final details and submit applications strictly on official **`.gov.in`**, **`.nic.in`**, or authorized recruitment board portals (or nearby Common Service Centres / CSCs). Report fake job offers or cyber fraud immediately to **1930** (`cybercrime.gov.in`).

---

## Future Roadmap

- Live official notification & RSS feed integration (Employment News / NCS / state boards)
- Regional Indian languages beyond English & हिन्दी (Marathi, Tamil, Telugu, Bengali, etc.)
- Voice input/output for low-literacy citizen accessibility
- Application deadline reminder calendar export (`.ics`)
- Saved user account sync across devices (optional)

---

## Author

**Shivam Mungbhate**  
GitHub: [@ShivamMungbhate](https://github.com/ShivamMungbhate)  
Project Repo: [Goverment_Job_Finder](https://github.com/ShivamMungbhate/Goverment_Job_Finder)
