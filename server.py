import json
import os
import random
import re
import string
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

import requests
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
PRIMARY_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip() or "gemini-3.5-flash-lite"
MODEL_CANDIDATES = []
for m in [PRIMARY_MODEL, "gemini-3.5-flash-lite", "gemini-flash-lite-latest", "gemini-3.5-flash"]:
    if m and m not in MODEL_CANDIDATES:
        MODEL_CANDIDATES.append(m)

GEMINI_ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

INDIAN_STATES = [
    "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh", "Goa", "Gujarat",
    "Haryana", "Himachal Pradesh", "Jharkhand", "Karnataka", "Kerala", "Madhya Pradesh", "Maharashtra",
    "Manipur", "Meghalaya", "Mizoram", "Nagaland", "Odisha", "Punjab", "Rajasthan", "Sikkim", "Tamil Nadu",
    "Telangana", "Tripura", "Uttar Pradesh", "Uttarakhand", "West Bengal", "Andaman and Nicobar Islands",
    "Chandigarh", "Dadra and Nagar Haveli and Daman and Diu", "Delhi", "Jammu and Kashmir", "Ladakh",
    "Lakshadweep", "Puducherry"
]

DAILY_NEEDS_OPTIONS = [
    {"id": "housing", "label": "Need housing support", "hi": "आवास सहायता"},
    {"id": "food", "label": "Need food security", "hi": "खाद्य सुरक्षा / राशन"},
    {"id": "healthcare", "label": "Need healthcare", "hi": "स्वास्थ्य बीमा / इलाज"},
    {"id": "skill", "label": "Need skill training / employment", "hi": "कौशल प्रशिक्षण / रोजगार"},
    {"id": "business", "label": "Need business loan", "hi": "व्यापार / मुद्रा ऋण"},
    {"id": "education", "label": "Need education support for children", "hi": "बच्चों की शिक्षा सहायता"},
    {"id": "pension", "label": "Need pension", "hi": "पेंशन सहायता"},
    {"id": "insurance", "label": "Need insurance", "hi": "बीमा सुरक्षा"},
    {"id": "utilities", "label": "Need electricity / water connection", "hi": "बिजली / पानी कनेक्शन"},
    {"id": "sanitation", "label": "Need toilet / sanitation", "hi": "शौचालय / स्वच्छता"},
    {"id": "lpg", "label": "Need cooking gas (LPG)", "hi": "रसोई गैस (उज्ज्वला)"},
    {"id": "financial", "label": "Need financial support", "hi": "प्रत्यक्ष वित्तीय सहायता"}
]

PRESETS = {
    "ramesh_farmer": {
        "label": "Ramesh Kumar (Rural Farmer, UP)",
        "applier_name": "Ramesh Kumar",
        "applier_email": "ramesh.farmer@gmail.com",
        "applier_mobile": "9876543210",
        "applier_govt_id_type": "Aadhaar Card",
        "applier_govt_id_val": "1234-5678-9012",
        "age": 45,
        "gender": "Male",
        "category": "OBC",
        "religion": "Hinduism",
        "disability": "None",
        "marital_status": "Married",
        "state": "Uttar Pradesh",
        "district": "Gorakhpur",
        "area_type": "Rural",
        "bpl_card": "Yes",
        "ration_card": "Yellow",
        "income": 48000,
        "land": "1-5 acres",
        "bank_account": "Yes",
        "jan_dhan": "Yes",
        "home_ownership": "Owned",
        "education": "Below Matric",
        "currently_studying": "No",
        "study_class": "",
        "study_inst_type": "Govt",
        "children_edu": "All studying",
        "employment": "Farmer",
        "farmer_type": "Small (1-2 hectares)",
        "farmer_land": "2 acres",
        "farmer_crops": "Rice, Wheat",
        "msme_reg": "Not Applicable",
        "msme_turnover": 0,
        "family_members": 5,
        "children_count": 3,
        "children_ages": "12, 10, 8",
        "pregnant_woman": "No",
        "senior_citizen": "Yes",
        "senior_citizen_age": 68,
        "single_parent": "No",
        "needs": [
            "Need food security",
            "Need healthcare",
            "Need electricity / water connection",
            "Need toilet / sanitation",
            "Need cooking gas (LPG)",
            "Need financial support"
        ]
    },
    "sunita_widow": {
        "label": "Sunita Devi (Urban Widow, Maharashtra)",
        "applier_name": "Sunita Devi",
        "applier_email": "sunita.d@yahoo.com",
        "applier_mobile": "8123456789",
        "applier_govt_id_type": "Ration Card",
        "applier_govt_id_val": "MH/PUN/2023/8971",
        "age": 38,
        "gender": "Female",
        "category": "SC",
        "religion": "Hinduism",
        "disability": "None",
        "marital_status": "Widow",
        "state": "Maharashtra",
        "district": "Pune",
        "area_type": "Urban",
        "bpl_card": "Yes",
        "ration_card": "Antyodaya",
        "income": 36000,
        "land": "None",
        "bank_account": "Yes",
        "jan_dhan": "Yes",
        "home_ownership": "Rented",
        "education": "Matric (10th)",
        "currently_studying": "No",
        "study_class": "",
        "study_inst_type": "Govt",
        "children_edu": "All studying",
        "employment": "Daily wage worker",
        "farmer_type": "Not Applicable",
        "farmer_land": "",
        "farmer_crops": "",
        "msme_reg": "Not Applicable",
        "msme_turnover": 0,
        "family_members": 3,
        "children_count": 2,
        "children_ages": "14, 11",
        "pregnant_woman": "No",
        "senior_citizen": "No",
        "senior_citizen_age": 60,
        "single_parent": "Yes",
        "needs": [
            "Need housing support",
            "Need food security",
            "Need healthcare",
            "Need education support for children",
            "Need financial support",
            "Need skill training / employment"
        ]
    },
    "aarav_student": {
        "label": "Aarav Ansari (Minority Student, Bihar)",
        "applier_name": "Aarav Ansari",
        "applier_email": "aarav.ansari@gmail.com",
        "applier_mobile": "7004123456",
        "applier_govt_id_type": "Aadhaar Card",
        "applier_govt_id_val": "9876-5432-1098",
        "age": 19,
        "gender": "Male",
        "category": "Minority",
        "religion": "Islam",
        "disability": "Physical",
        "marital_status": "Single",
        "state": "Bihar",
        "district": "Darbhanga",
        "area_type": "Rural",
        "bpl_card": "No",
        "ration_card": "Orange",
        "income": 95000,
        "land": "None",
        "bank_account": "Yes",
        "jan_dhan": "No",
        "home_ownership": "Owned",
        "education": "Higher Secondary (12th)",
        "currently_studying": "Yes",
        "study_class": "B.Sc Physics (1st Year)",
        "study_inst_type": "Govt",
        "children_edu": "Not Applicable",
        "employment": "Student",
        "farmer_type": "Not Applicable",
        "farmer_land": "",
        "farmer_crops": "",
        "msme_reg": "Not Applicable",
        "msme_turnover": 0,
        "family_members": 6,
        "children_count": 0,
        "children_ages": "",
        "pregnant_woman": "No",
        "senior_citizen": "Yes",
        "senior_citizen_age": 72,
        "single_parent": "No",
        "needs": [
            "Need healthcare",
            "Need education support for children",
            "Need skill training / employment",
            "Need financial support",
            "Need insurance"
        ]
    }
}

SCHEME_CATEGORIES = [
    {"id": "agriculture", "title": "Agriculture & Farmers", "hi": "कृषि एवं किसान", "count": "PM-KISAN, KCC, PMFBY", "employment": "Farmer", "need": "Need financial support"},
    {"id": "education", "title": "Education & Scholarships", "hi": "शिक्षा एवं छात्रवृत्ति", "count": "NSP, Post-Matric, Vidyalaxmi", "employment": "Student", "need": "Need education support for children"},
    {"id": "health", "title": "Healthcare & Insurance", "hi": "स्वास्थ्य एवं बीमा", "count": "Ayushman Bharat, PMJJBY, PMSBY", "need": "Need healthcare"},
    {"id": "women", "title": "Women & Child Welfare", "hi": "महिला एवं बाल कल्याण", "count": "PMMVY, Sukanya, Widow Pension", "gender": "Female", "need": "Need financial support"},
    {"id": "housing", "title": "Housing & Sanitation", "hi": "आवास एवं स्वच्छता", "count": "PMAY-G/U, Swachh Bharat, Jal Jeevan", "need": "Need housing support"},
    {"id": "business", "title": "MSME & Self-Employment", "hi": "व्यापार एवं स्वरोजगार", "count": "MUDRA, PM SVANidhi, Stand-Up India", "employment": "MSME owner", "need": "Need business loan"},
    {"id": "skills", "title": "Skill & Employment", "hi": "कौशल एवं रोजगार", "count": "PMKVY, MGNREGA, NCS Portal", "employment": "Unemployed", "need": "Need skill training / employment"},
    {"id": "pension", "title": "Senior Citizens & Pension", "hi": "वरिष्ठ नागरिक एवं पेंशन", "count": "IGNOAPS, APY, Vaya Vandana", "need": "Need pension"}
]

HELPLINES = [
    {"service": "National Career Service (NCS) Jobs", "ministry": "Labour & Employment", "number": "1514", "portal": "https://www.ncs.gov.in", "hours": "Tue–Sun, 8:00 AM – 8:00 PM"},
    {"service": "SSC (Staff Selection Commission)", "ministry": "DoPT / Central Govt", "number": "011-24363343", "portal": "https://ssc.gov.in", "hours": "Mon–Fri, 10:00 AM – 5:00 PM"},
    {"service": "UPSC Candidate Facilitation Counter", "ministry": "Union Public Service Commission", "number": "011-23385271 / 23381125", "portal": "https://upsc.gov.in", "hours": "Working Days, 10:00 AM – 5:00 PM"},
    {"service": "PM-KISAN Samman Nidhi", "ministry": "Agriculture & Farmers Welfare", "number": "155261 / 1800-115-526", "portal": "https://pmkisan.gov.in", "hours": "Mon–Sat, 9:30 AM – 6:00 PM"},
    {"service": "Ayushman Bharat (PM-JAY)", "ministry": "Health & Family Welfare", "number": "14555", "portal": "https://beneficiary.nha.gov.in", "hours": "24 × 7 Toll-Free"},
    {"service": "One Nation One Ration Card (PDS)", "ministry": "Consumer Affairs & Food", "number": "1967 / 14445", "portal": "https://nfsa.gov.in", "hours": "24 × 7 Toll-Free"},
    {"service": "National Scholarship Portal (NSP)", "ministry": "Education & Minority Affairs", "number": "0120-6619540", "portal": "https://scholarships.gov.in", "hours": "Mon–Fri, 8:00 AM – 8:00 PM"},
    {"service": "PM Ujjwala Yojana (LPG)", "ministry": "Petroleum & Natural Gas", "number": "1906 / 1800-266-0300", "portal": "https://pmuy.gov.in", "hours": "24 × 7 Toll-Free"},
    {"service": "Senior Citizen Helpline (Elder Line)", "ministry": "Social Justice & Empowerment", "number": "14567", "portal": "https://socialjustice.gov.in", "hours": "8:00 AM – 8:00 PM Daily"},
    {"service": "Women Helpline (All India)", "ministry": "Women & Child Development", "number": "181", "portal": "https://wcd.nic.in", "hours": "24 × 7 Toll-Free"},
    {"service": "Cyber Fraud & Fake Job Scam Reporting", "ministry": "Home Affairs (I4C)", "number": "1930", "portal": "https://cybercrime.gov.in", "hours": "24 × 7 Emergency"},
    {"service": "UIDAI (Aadhaar Services)", "ministry": "MeitY", "number": "1947", "portal": "https://myaadhaar.uidai.gov.in", "hours": "24 × 7 IVR / Support"}
]

JOB_SECTORS = [
    {"id": "ssc", "title": "SSC Exams", "hi": "कर्मचारी चयन आयोग", "examples": "CGL, CHSL, MTS, GD, CPO"},
    {"id": "upsc", "title": "UPSC & Civil Services", "hi": "संघ लोक सेवा आयोग", "examples": "CSE (IAS/IPS), CDS, NDA, CAPF"},
    {"id": "railways", "title": "Railways (RRB)", "hi": "भारतीय रेलवे भर्ती", "examples": "NTPC, ALP, Group D, JE"},
    {"id": "banking", "title": "Banking & Insurance", "hi": "बैंकिंग एवं बीमा", "examples": "IBPS PO/Clerk, SBI, RBI, LIC"},
    {"id": "defence", "title": "Defence Forces", "hi": "रक्षा सेवाएं", "examples": "Agniveer, AFCAT, Navy, Coast Guard"},
    {"id": "state_psc", "title": "State PSC & Clerical", "hi": "राज्य लोक सेवा आयोग", "examples": "State PCS, Patwari, Lekhpal, RO/ARO"},
    {"id": "police", "title": "Police & Paramilitary", "hi": "पुलिस एवं अर्धसैनिक बल", "examples": "Constable, SI, BSF, CRPF, CISF"},
    {"id": "teaching", "title": "Teaching & Research", "hi": "शिक्षण एवं अनुसंधान", "examples": "CTET, KVS, NVS, DSSSB, UGC NET"},
    {"id": "psu", "title": "PSU & Technical / Engg", "hi": "पी.एस.यू. एवं तकनीकी", "examples": "ISRO, DRDO, GATE PSUs, BHEL, NTPC"},
    {"id": "postal", "title": "India Post & Apprentices", "hi": "डाक विभाग एवं अप्रेंटिस", "examples": "GDS, Postman, Railway/PSU Apprentice"}
]

OFFICIAL_JOB_PORTALS = [
    {"name": "National Career Service (NCS)", "type": "Govt Job Portal", "description": "Central portal for govt & private vacancies, job fairs", "url": "https://www.ncs.gov.in"},
    {"name": "Staff Selection Commission (SSC)", "type": "Official Board", "description": "OTR registration, CGL, CHSL, MTS & GD notifications", "url": "https://ssc.gov.in"},
    {"name": "UPSC Official Portal", "type": "Official Board", "description": "Civil Services, NDA, CDS, CAPF & IES recruitment", "url": "https://upsc.gov.in"},
    {"name": "Employment News (Rozgar Samachar)", "type": "Weekly Gazette", "description": "Official weekly central government vacancy publication", "url": "https://employmentnews.gov.in"},
    {"name": "IBPS Recruitment Portal", "type": "Banking Board", "description": "Public sector bank PO, Clerk, SO & RRB exams", "url": "https://www.ibps.in"},
    {"name": "Railway Recruitment Board (RRB)", "type": "Railways Board", "description": "Official CEN notifications, NTPC, ALP & Group D", "url": "https://www.rrbcdg.gov.in"},
    {"name": "India Post GDS Online", "type": "Postal Jobs", "description": "Gramin Dak Sevak merit-based 10th pass recruitment", "url": "https://indiapostgdsonline.gov.in"},
    {"name": "Join Indian Army", "type": "Defence Portal", "description": "Agniveer, NDA, TES & officer entry notifications", "url": "https://joinindianarmy.nic.in"}
]

JOB_PRESETS = {
    "grad_ssc": {
        "label": "Graduate Aspirant (SSC / Bank / UPSC, UP)",
        "name": "Priya Verma",
        "age": 24,
        "gender": "Female",
        "category": "OBC",
        "disability": "None",
        "state": "Uttar Pradesh",
        "qualification": "Graduate",
        "stream": "B.Sc / B.A / B.Com (Any Graduate)",
        "job_scope": "Both Central & State",
        "sectors": ["SSC Exams", "Banking & Insurance", "State PSC & Clerical", "Railways (RRB)"],
        "extra_info": "Good at Quantitative Aptitude & English; preparing full-time."
    },
    "twelfth_defence": {
        "label": "12th Pass Aspirant (Defence / SSC CHSL / Railways, Bihar)",
        "name": "Rohit Yadav",
        "age": 20,
        "gender": "Male",
        "category": "OBC",
        "disability": "None",
        "state": "Bihar",
        "qualification": "Higher Secondary (12th)",
        "stream": "Science (PCM)",
        "job_scope": "Central Govt",
        "sectors": ["Defence Forces", "SSC Exams", "Railways (RRB)", "Police & Paramilitary"],
        "extra_info": "Physically fit, runs 5km daily, typing speed 35 WPM."
    },
    "tenth_gds": {
        "label": "10th Pass Aspirant (India Post / Police / Group D, MH)",
        "name": "Akash Kamble",
        "age": 19,
        "gender": "Male",
        "category": "SC",
        "disability": "None",
        "state": "Maharashtra",
        "qualification": "Matric (10th)",
        "stream": "General / ITI",
        "job_scope": "Both Central & State",
        "sectors": ["India Post & Apprentices", "Police & Paramilitary", "Railways (RRB)", "SSC Exams"],
        "extra_info": "Looking for quick-entry stable government post or apprenticeship."
    }
}

FAQS = [
    {
        "q": "Is Sahayak completely free to use for citizens?",
        "a": "Yes. Checking your eligibility, generating the e-Sahayak Pass, creating a document checklist, and chatting with the AI advisor are completely free. Never pay middlemen for information or online government forms."
    },
    {
        "q": "How accurate are the recommended schemes and benefit amounts?",
        "a": "Sahayak matches your profile details against Central and State welfare criteria using AI policy guidance. However, eligibility thresholds and deadlines can change via government notifications. Always confirm final terms on the linked official .gov.in portal or at a nearby Common Service Centre (CSC)."
    },
    {
        "q": "Do I need to enter an API key or create an account?",
        "a": "No. Sahayak is pre-configured for citizens and requires no API key, password, or paid registration. Your profile data stays in your browser session unless you choose to clear or export it."
    },
    {
        "q": "Can I ask questions in Hindi or Hinglish?",
        "a": "Yes! Open the Ask Sahayak (AI) desk at any time and type your question in English, Hindi, or Hinglish. The assistant understands your active profile and matched schemes."
    },
    {
        "q": "How do I apply offline if I do not have a smartphone or computer?",
        "a": "Print your Sahayak Advisory Report and Document Checklist, and carry the originals plus photocopies to your nearest Common Service Centre (CSC), Tehsil/Block Office, Gram Panchayat Sevak, or Municipal Ward Office. Official CSC fees are nominal (typically ₹30–₹50 per service)."
    },
    {
        "q": "What should I do if someone asks for bribes or suspicious OTPs?",
        "a": "Never share Aadhaar OTP, ATM PIN, or UPI PIN with anyone claiming to approve a scheme. Immediately report fraud to the National Cybercrime Helpline at 1930 (cybercrime.gov.in) or file a grievance on CPGRAMS (pgportal.gov.in)."
    }
]


class ProfileRequest(BaseModel):
    applier_name: str = ""
    applier_email: str = ""
    applier_mobile: str = ""
    applier_govt_id_type: str = "Aadhaar Card"
    applier_govt_id_val: str = ""
    age: int = Field(default=18, ge=0, le=120)
    gender: str = "Male"
    category: str = "General"
    religion: str = "Hinduism"
    disability: str = "None"
    marital_status: str = "Single"
    state: str = "Uttar Pradesh"
    district: str = ""
    area_type: str = "Rural"
    bpl_card: str = "No"
    ration_card: str = "None"
    income: int = Field(default=120000, ge=0)
    land: str = "None"
    bank_account: str = "Yes"
    jan_dhan: str = "No"
    home_ownership: str = "Owned"
    education: str = "Graduate"
    currently_studying: str = "No"
    study_class: str = ""
    study_inst_type: str = "Govt"
    children_edu: str = "Not Applicable"
    employment: str = "Student"
    farmer_type: str = "Not Applicable"
    farmer_land: str = ""
    farmer_crops: str = ""
    msme_reg: str = "Not Applicable"
    msme_turnover: int = Field(default=0, ge=0)
    family_members: int = Field(default=4, ge=1, le=30)
    children_count: int = Field(default=0, ge=0, le=15)
    children_ages: str = ""
    pregnant_woman: str = "No"
    senior_citizen: str = "No"
    senior_citizen_age: int = 60
    single_parent: str = "No"
    needs: List[str] = Field(default_factory=list)
    language: str = "en"


class ChatRequest(BaseModel):
    message: str
    profile: Optional[Dict[str, Any]] = None
    report: Optional[Dict[str, Any]] = None
    job_report: Optional[Dict[str, Any]] = None
    history: List[Dict[str, str]] = Field(default_factory=list)
    language: str = "en"


class JobProfileRequest(BaseModel):
    name: str = ""
    age: int = Field(default=22, ge=14, le=65)
    gender: str = "Male"
    category: str = "General"
    disability: str = "None"
    state: str = "Uttar Pradesh"
    qualification: str = "Graduate"
    stream: str = ""
    job_scope: str = "Both Central & State"
    sectors: List[str] = Field(default_factory=list)
    extra_info: str = ""
    language: str = "en"


class ExportJobsRequest(BaseModel):
    profile: Dict[str, Any]
    job_report: Dict[str, Any]
    reference_id: str = "JOB-0000"
    generated_at: str = ""


class ExportRequest(BaseModel):
    profile: Dict[str, Any]
    report: Dict[str, Any]
    reference_id: str = "SHY-0000"
    generated_at: str = ""


def _generate_ref_id() -> str:
    year = datetime.now().year
    rand = "".join(random.choices(string.digits, k=6))
    return f"SHY-{year}-{rand}"


def _format_profile_text(p: Dict[str, Any]) -> str:
    return f"""=== APPLICANT IDENTITY ===
Name: {p.get('applier_name') or 'Citizen'}
State / UT: {p.get('state')}
District: {p.get('district') or 'Not specified'}
Area Type: {p.get('area_type')}

=== DEMOGRAPHICS ===
Age: {p.get('age')}
Gender: {p.get('gender')}
Social Category: {p.get('category')}
Religion: {p.get('religion')}
Disability Status: {p.get('disability')}
Marital Status: {p.get('marital_status')}

=== RATION & ECONOMIC STATUS ===
BPL Card Holder: {p.get('bpl_card')}
Ration Card Type: {p.get('ration_card')}
Annual Family Income: ₹{int(p.get('income') or 0):,}
Land Ownership: {p.get('land')}
Regular Bank Account: {p.get('bank_account')}
Jan Dhan Account: {p.get('jan_dhan')}
Home Ownership: {p.get('home_ownership')}

=== EDUCATION ===
Highest Qualification: {p.get('education')}
Currently Studying: {p.get('currently_studying')}
Course / Class: {p.get('study_class') if p.get('currently_studying') == 'Yes' else 'N/A'}
Institution Type: {p.get('study_inst_type') if p.get('currently_studying') == 'Yes' else 'N/A'}
Children Education Status: {p.get('children_edu')}

=== EMPLOYMENT ===
Employment Status: {p.get('employment')}
Farming Type: {p.get('farmer_type')}
Exact Farm Land: {p.get('farmer_land') or 'N/A'}
Primary Crops: {p.get('farmer_crops') or 'N/A'}
MSME / Udyam Registered: {p.get('msme_reg')}
MSME Annual Turnover: ₹{int(p.get('msme_turnover') or 0):,}

=== HOUSEHOLD COMPOSITION ===
Total Family Members: {p.get('family_members')}
Number of Children: {p.get('children_count')}
Children Ages: {p.get('children_ages') or 'N/A'}
Pregnant / Lactating Woman in Family: {p.get('pregnant_woman')}
Senior Citizen (60+) in Family: {p.get('senior_citizen')} (Age: {p.get('senior_citizen_age') if p.get('senior_citizen') == 'Yes' else 'N/A'})
Single Parent Household: {p.get('single_parent')}

=== PRIORITY DAILY LIFE NEEDS ===
{', '.join(p.get('needs') or []) if p.get('needs') else 'General welfare coverage'}
"""


def _extract_json(text: str) -> Dict[str, Any]:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
        cleaned = re.sub(r"\s*```$", "", cleaned)
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", cleaned, re.DOTALL)
        if match:
            return json.loads(match.group(0))
        raise


def _call_gemini(
    system_instruction: str,
    contents: List[Dict[str, Any]],
    json_mode: bool = False,
    temperature: float = 0.2,
    max_tokens: int = 8192
) -> str:
    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="Server AI configuration is missing. Please set GEMINI_API_KEY in the .env file."
        )

    gen_cfg: Dict[str, Any] = {
        "temperature": temperature,
        "maxOutputTokens": max_tokens
    }
    if json_mode:
        gen_cfg["responseMimeType"] = "application/json"

    payload = {
        "systemInstruction": {
            "parts": [{"text": system_instruction}]
        },
        "contents": contents,
        "generationConfig": gen_cfg
    }

    last_error = ""
    for model in MODEL_CANDIDATES:
        url = GEMINI_ENDPOINT.format(model=model)
        try:
            resp = requests.post(
                url,
                params={"key": GEMINI_API_KEY},
                json=payload,
                timeout=60
            )
            if resp.status_code == 200:
                data = resp.json()
                candidates = data.get("candidates") or []
                if not candidates:
                    last_error = f"Empty response from {model}"
                    continue
                parts = candidates[0].get("content", {}).get("parts", [])
                text = "".join(part.get("text", "") for part in parts if isinstance(part, dict)).strip()
                if text:
                    return text
                last_error = f"Blank text from {model}"
                continue
            if resp.status_code in (404, 429, 500, 502, 503, 504):
                last_error = f"{model} returned HTTP {resp.status_code}"
                continue
            try:
                err_msg = resp.json().get("error", {}).get("message", resp.text[:250])
            except Exception:
                err_msg = resp.text[:250]
            raise HTTPException(status_code=502, detail=f"AI service error ({resp.status_code}): {err_msg}")
        except requests.Timeout:
            last_error = f"{model} timed out"
            continue
        except requests.RequestException as exc:
            last_error = f"Network error with {model}: {exc}"
            continue

    raise HTTPException(
        status_code=503,
        detail=f"Unable to reach Sahayak AI advisor right now ({last_error}). Please try again in a moment."
    )


def _normalize_report(raw: Dict[str, Any], state: str) -> Dict[str, Any]:
    def norm_scheme_list(items: Any) -> List[Dict[str, Any]]:
        if not isinstance(items, list):
            return []
        result = []
        for item in items:
            if not isinstance(item, dict):
                continue
            docs = item.get("documents", [])
            if isinstance(docs, str):
                docs = [d.strip() for d in docs.split(",") if d.strip()]
            result.append({
                "name": str(item.get("name", "Government Scheme")).strip(),
                "ministry": str(item.get("ministry", "Government of India")).strip(),
                "category": str(item.get("category", "Welfare")).strip(),
                "why_qualify": str(item.get("why_qualify", "")).strip(),
                "benefit_amount": str(item.get("benefit_amount", "")).strip(),
                "annual_value_inr": int(item.get("annual_value_inr") or 0) if str(item.get("annual_value_inr", "")).isdigit() else 0,
                "documents": [str(d).strip() for d in docs if str(d).strip()],
                "where_to_apply": str(item.get("where_to_apply", "Nearest CSC or official portal")).strip(),
                "portal_url": str(item.get("portal_url", "https://www.myscheme.gov.in")).strip(),
                "deadline": str(item.get("deadline", "Ongoing")).strip(),
                "helpline": str(item.get("helpline", "1800-11-0001")).strip(),
                "processing_time": str(item.get("processing_time", "15–45 working days")).strip(),
                "application_mode": str(item.get("application_mode", "Online / CSC")).strip()
            })
        return result

    might_list = []
    if isinstance(raw.get("might_qualify"), list):
        for item in raw["might_qualify"]:
            if not isinstance(item, dict):
                continue
            might_list.append({
                "name": str(item.get("name", "")).strip(),
                "ministry": str(item.get("ministry", "")).strip(),
                "why_check": str(item.get("why_check", "")).strip(),
                "what_to_check": str(item.get("what_to_check", "")).strip(),
                "estimated_benefit": str(item.get("estimated_benefit", "")).strip(),
                "portal_url": str(item.get("portal_url", "https://www.myscheme.gov.in")).strip()
            })

    summary = raw.get("benefit_summary") if isinstance(raw.get("benefit_summary"), dict) else {}
    def to_int(val: Any) -> int:
        if isinstance(val, (int, float)):
            return int(val)
        digits = re.sub(r"[^\d]", "", str(val or ""))
        return int(digits) if digits else 0

    return {
        "state_name": str(raw.get("state_name") or state),
        "definitely_qualified": norm_scheme_list(raw.get("definitely_qualified")),
        "state_specific": norm_scheme_list(raw.get("state_specific")),
        "might_qualify": might_list,
        "daily_monthly_entitlements": raw.get("daily_monthly_entitlements") if isinstance(raw.get("daily_monthly_entitlements"), list) else [],
        "urgent_actions": raw.get("urgent_actions") if isinstance(raw.get("urgent_actions"), list) else [],
        "useful_portals": raw.get("useful_portals") if isinstance(raw.get("useful_portals"), list) else [],
        "benefit_summary": {
            "monthly_estimate_inr": to_int(summary.get("monthly_estimate_inr")),
            "annual_estimate_inr": to_int(summary.get("annual_estimate_inr")),
            "insurance_cover_inr": to_int(summary.get("insurance_cover_inr")),
            "summary_text": str(summary.get("summary_text", "")).strip(),
            "breakdown": summary.get("breakdown") if isinstance(summary.get("breakdown"), list) else []
        },
        "common_mistakes": raw.get("common_mistakes") if isinstance(raw.get("common_mistakes"), list) else [],
        "closing_message": str(raw.get("closing_message") or "Aapka haq, aapke dwar! Yeh sab aapka haq hai!").strip()
    }


app = FastAPI(title="Sahayak — Government Jobs & Citizen Welfare Portal", version="2.1.0")

STATIC_DIR = BASE_DIR / "static"
STATIC_DIR.mkdir(exist_ok=True)
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/")
def serve_index():
    return FileResponse(str(STATIC_DIR / "index.html"))


@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "service": "Sahayak Citizen Welfare Portal",
        "ai_configured": bool(GEMINI_API_KEY),
        "model": PRIMARY_MODEL
    }


@app.get("/api/config")
def get_config():
    return {
        "states": INDIAN_STATES,
        "daily_needs": DAILY_NEEDS_OPTIONS,
        "presets": PRESETS,
        "categories": SCHEME_CATEGORIES,
        "job_sectors": JOB_SECTORS,
        "official_job_portals": OFFICIAL_JOB_PORTALS,
        "job_presets": JOB_PRESETS,
        "helplines": HELPLINES,
        "faqs": FAQS,
        "ai_ready": bool(GEMINI_API_KEY)
    }


def _format_job_profile_text(p: Dict[str, Any]) -> str:
    return f"""=== CANDIDATE PROFILE ===
Name: {p.get('name') or 'Candidate'}
Age: {p.get('age')}
Gender: {p.get('gender')}
Reservation Category: {p.get('category')}
PwBD / Disability Status: {p.get('disability')}
Domicile State / UT: {p.get('state')}
Highest Qualification: {p.get('qualification')}
Degree / Stream / Trade: {p.get('stream') or 'General'}
Preferred Scope: {p.get('job_scope')}
Preferred Sectors: {', '.join(p.get('sectors') or []) if p.get('sectors') else 'Open to all eligible government sectors'}
Additional Skills / Notes (NCC, typing, fitness, experience): {p.get('extra_info') or 'None specified'}
"""


def _normalize_job_report(raw: Dict[str, Any], state: str) -> Dict[str, Any]:
    def norm_jobs(items: Any) -> List[Dict[str, Any]]:
        if not isinstance(items, list):
            return []
        out = []
        for item in items:
            if not isinstance(item, dict):
                continue
            steps = item.get("selection_process", [])
            if isinstance(steps, str):
                steps = [s.strip() for s in steps.split(",") if s.strip()]
            out.append({
                "title": str(item.get("title", "Government Post")).strip(),
                "organization": str(item.get("organization", "Government of India")).strip(),
                "sector": str(item.get("sector", "General")).strip(),
                "pay_level_and_salary": str(item.get("pay_level_and_salary", "As per 7th CPC")).strip(),
                "age_limit_note": str(item.get("age_limit_note", "")).strip(),
                "qualification_match": str(item.get("qualification_match", "")).strip(),
                "selection_process": [str(s).strip() for s in steps if str(s).strip()],
                "exam_window": str(item.get("exam_window", "Annual notification cycle")).strip(),
                "application_fee": str(item.get("application_fee", "₹0–₹100 (exemptions apply)")).strip(),
                "official_portal": str(item.get("official_portal", "https://www.ncs.gov.in")).strip(),
                "preparation_tip": str(item.get("preparation_tip", "")).strip(),
                "urgency": str(item.get("urgency", "Regular")).strip()
            })
        return out

    summary = raw.get("candidate_summary") if isinstance(raw.get("candidate_summary"), dict) else {}
    return {
        "state_name": str(raw.get("state_name") or state),
        "candidate_summary": {
            "age_relaxation_note": str(summary.get("age_relaxation_note", "Standard General limits apply")).strip(),
            "highest_pay_tier": str(summary.get("highest_pay_tier", "Group B / C")).strip(),
            "eligible_levels": str(summary.get("eligible_levels", "Central & State Recruitment")).strip(),
            "summary_text": str(summary.get("summary_text", "")).strip()
        },
        "eligible_central_jobs": norm_jobs(raw.get("eligible_central_jobs")),
        "eligible_state_jobs": norm_jobs(raw.get("eligible_state_jobs")),
        "apprenticeships_and_contracts": norm_jobs(raw.get("apprenticeships_and_contracts")),
        "official_job_portals": raw.get("official_job_portals") if isinstance(raw.get("official_job_portals"), list) else OFFICIAL_JOB_PORTALS[:4],
        "next_90_day_plan": raw.get("next_90_day_plan") if isinstance(raw.get("next_90_day_plan"), list) else [],
        "common_mistakes": raw.get("common_mistakes") if isinstance(raw.get("common_mistakes"), list) else [],
        "closing_message": str(raw.get("closing_message") or "Consistent preparation and official tracking unlock government careers. All the best!").strip()
    }


@app.post("/api/find-jobs")
def find_jobs(profile: JobProfileRequest):
    p = profile.model_dump()
    profile_text = _format_job_profile_text(p)
    lang_note = (
        "Write descriptive explanations, tips, and roadmap steps in simple Hindi (Devanagari script) keeping official exam names, pay levels, and URLs in English."
        if p.get("language") == "hi"
        else "Write in clear, crisp English with practical Indian recruitment terminology (7th CPC pay levels, OTR, Tier-1/Tier-2, DV, category relaxation)."
    )

    system_instruction = f"""You are Sahayak, an expert Indian Government Jobs & Recruitment Career Advisor.
Analyze the candidate's age, category (apply real Government of India age relaxations: OBC +3 yrs, SC/ST +5 yrs, PwBD +10/+13/+15 yrs, female/widow relaxations where applicable), disability status, qualification, stream, and domicile state ({p.get('state')}).

Return ONLY valid JSON matching the exact schema below. Do not add markdown fences or extra text.

Important accuracy rules:
1. Only recommend exams/posts the candidate is ACTUALLY age-eligible and qualification-eligible for RIGHT NOW (or clearly explain why in age_limit_note). For example, do not suggest NDA if age > 19.5, and do not suggest UPSC CSE if not Graduate.
2. Include 5 to 7 Central government exams/posts in eligible_central_jobs, 3 to 5 state-specific exams/posts for {p.get('state')} in eligible_state_jobs, and 2 to 3 apprenticeships/GDS/immediate entry tracks in apprenticeships_and_contracts.
3. Give realistic 7th CPC Pay Level and gross salary range (e.g., "Level 7: ₹44,900 – ₹1,42,400 basic (approx. ₹68k–₹78k/mo gross)").
4. Use ONLY genuine official recruitment portals (.gov.in, .nic.in, ibps.in, sbi.co.in, etc.) — never third-party spam sites.
5. Current month/year: {datetime.now().strftime('%B %Y')}. Mention typical annual notification windows and advise confirming live dates on official boards.
6. Include 5 actionable steps in next_90_day_plan (e.g. OTR registration on ssc.gov.in / upsc.gov.in / ncs.gov.in, category certificate validity, syllabus & mock tests) and 3 to 4 common_mistakes (fake job SMS/WhatsApp scams, paying bribes, wrong photo/signature dimensions, expired OBC-NCL/EWS certificates).
7. {lang_note}

Required JSON schema:
{{
  "state_name": "{p.get('state')}",
  "candidate_summary": {{
    "age_relaxation_note": "e.g. OBC (+3 yrs Central relaxation applied)",
    "highest_pay_tier": "e.g. Level 7–10 (Group A/B)",
    "eligible_levels": "e.g. SSC CGL/CHSL, IBPS, State PCS",
    "summary_text": "One clear sentence summarizing their strongest government career matches"
  }},
  "eligible_central_jobs": [
    {{
      "title": "Exam / Post name",
      "organization": "Recruiting board / ministry",
      "sector": "SSC | UPSC | Railways | Banking | Defence | Police | Teaching | PSU | Postal",
      "pay_level_and_salary": "Pay level & realistic monthly salary range",
      "age_limit_note": "Age limit including candidate's category relaxation & eligibility status",
      "qualification_match": "How candidate's qualification satisfies this post",
      "selection_process": ["Tier-1 CBT", "Tier-2", "Document Verification"],
      "exam_window": "Typical annual notification & exam window",
      "application_fee": "Fee for candidate's category/gender",
      "official_portal": "https://ssc.gov.in",
      "preparation_tip": "Concrete preparation advice",
      "urgency": "High | Medium | Regular"
    }}
  ],
  "eligible_state_jobs": [
    {{
      "title": "State exam / post name",
      "organization": "State PSC / Board",
      "sector": "State PSC | Police | Teaching | Health | Clerical",
      "pay_level_and_salary": "Pay scale & monthly range",
      "age_limit_note": "State age limit note",
      "qualification_match": "Qualification match",
      "selection_process": ["Prelims", "Mains", "Interview / DV"],
      "exam_window": "Typical cycle",
      "application_fee": "Fee note",
      "official_portal": "https://statepsc.gov.in",
      "preparation_tip": "Concrete tip",
      "urgency": "High | Medium | Regular"
    }}
  ],
  "apprenticeships_and_contracts": [
    {{
      "title": "Apprenticeship / GDS / Entry post",
      "organization": "Organization",
      "sector": "Apprenticeship | Postal | PSU | NCS",
      "pay_level_and_salary": "Stipend / TRCA / salary",
      "age_limit_note": "Age range",
      "qualification_match": "Qualification match",
      "selection_process": ["Merit / CBT", "DV"],
      "exam_window": "Notification cycle",
      "application_fee": "Fee note",
      "official_portal": "https://www.ncs.gov.in",
      "preparation_tip": "Tip",
      "urgency": "High | Medium | Regular"
    }}
  ],
  "official_job_portals": [
    {{
      "name": "Portal name",
      "type": "Official Board | Job Portal",
      "description": "What to register/check",
      "url": "https://ssc.gov.in"
    }}
  ],
  "next_90_day_plan": [
    {{
      "phase": "Week 1–2",
      "title": "Step headline",
      "description": "Specific action item"
    }}
  ],
  "common_mistakes": [
    {{
      "title": "Scam / mistake warning",
      "description": "Why candidates get rejected or scammed",
      "tip": "How to stay safe"
    }}
  ],
  "closing_message": "Encouraging closing message"
}}"""

    raw_text = _call_gemini(
        system_instruction=system_instruction,
        contents=[{"role": "user", "parts": [{"text": profile_text}]}],
        json_mode=True,
        temperature=0.2,
        max_tokens=8192
    )

    try:
        parsed = _extract_json(raw_text)
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Received unexpected format from AI job advisor. Please try again. ({exc})"
        )

    normalized = _normalize_job_report(parsed, p.get("state", "India"))
    return {
        "reference_id": f"JOB-{datetime.now().year}-{''.join(random.choices(string.digits, k=6))}",
        "generated_at": datetime.now().strftime("%d %b %Y, %I:%M %p IST"),
        "source": "Sahayak AI Recruitment Engine",
        "candidate_name": p.get("name") or "Candidate",
        "state": p.get("state"),
        "job_report": normalized
    }


@app.post("/api/export-jobs-markdown", response_class=PlainTextResponse)
def export_jobs_markdown(req: ExportJobsRequest):
    r = req.job_report
    p = req.profile
    lines = [
        "# SAHAYAK — Government Jobs & Recruitment Advisory Report",
        f"**Reference ID:** {req.reference_id}  ",
        f"**Generated On:** {req.generated_at or datetime.now().strftime('%d %b %Y, %I:%M %p IST')}  ",
        f"**Candidate:** {p.get('name') or 'Candidate'} | **Age:** {p.get('age')} | **Category:** {p.get('category')}  ",
        f"**Qualification:** {p.get('qualification')} ({p.get('stream') or 'General'}) | **State:** {p.get('state')}",
        "",
        "---",
        ""
    ]
    s = r.get("candidate_summary", {})
    lines.extend([
        "## Eligibility Summary",
        f"- **Age Relaxation:** {s.get('age_relaxation_note', '')}",
        f"- **Pay Scale Tier:** {s.get('highest_pay_tier', '')}",
        f"- **Eligible Levels:** {s.get('eligible_levels', '')}",
        "",
        s.get("summary_text", ""),
        ""
    ])

    def write_jobs(heading: str, items: List[Dict[str, Any]]):
        if not items:
            return
        lines.append(f"## {heading}")
        lines.append("")
        for j in items:
            lines.append(f"### {j.get('title')} — {j.get('organization')}")
            lines.append(f"- **Sector:** {j.get('sector')} | **Pay:** {j.get('pay_level_and_salary')}")
            lines.append(f"- **Age & Eligibility:** {j.get('age_limit_note')}")
            lines.append(f"- **Selection Process:** {' → '.join(j.get('selection_process', []))}")
            lines.append(f"- **Notification Window:** {j.get('exam_window')} | **Fee:** {j.get('application_fee')}")
            lines.append(f"- **Official Portal:** {j.get('official_portal')}")
            if j.get("preparation_tip"):
                lines.append(f"- **Tip:** {j.get('preparation_tip')}")
            lines.append("")

    write_jobs("Central Government Exams & Jobs", r.get("eligible_central_jobs", []))
    write_jobs(f"State Government Jobs ({r.get('state_name', '')})", r.get("eligible_state_jobs", []))
    write_jobs("Apprenticeships, GDS & Immediate Entry", r.get("apprenticeships_and_contracts", []))

    if r.get("next_90_day_plan"):
        lines.append("## 90-Day Action & Preparation Roadmap")
        lines.append("")
        for i, step in enumerate(r["next_90_day_plan"], 1):
            lines.append(f"{i}. **[{step.get('phase', 'Step')}] {step.get('title')}:** {step.get('description')}")
        lines.append("")

    lines.append("---")
    lines.append("> Disclaimer: Recruitment dates, vacancies, and cutoffs change per official gazette notifications. Always verify and apply only on official `.gov.in` / `.nic.in` / board websites.")
    return "\n".join(lines)


@app.post("/api/find-schemes")
def find_schemes(profile: ProfileRequest):
    p = profile.model_dump()
    profile_text = _format_profile_text(p)
    lang_note = (
        "Write descriptive explanations in simple, natural Hindi (Devanagari script) mixed with clear scheme names and English portal URLs."
        if p.get("language") == "hi"
        else "Write in clear, respectful English with warm natural Hindi touches where helpful (just like a trusted welfare advisor). Always end closing_message with 'Yeh sab aapka haq hai!'"
    )

    system_instruction = f"""You are Sahayak, an expert Indian government welfare policy advisor.
Analyze the citizen profile carefully and return ALL relevant Central and State government schemes, subsidies, pensions, scholarships, loans, and daily entitlements the citizen qualifies for in {p.get('state')}.

Rules:
1. Return ONLY valid JSON matching the exact schema below. Do not include markdown fences or extra text.
2. Be accurate and realistic with Indian government schemes, exact ₹ benefit amounts, real official .gov.in/.nic.in URLs, real toll-free helpline numbers, and practical document lists.
3. Include 4 to 6 Central schemes in definitely_qualified, 2 to 4 schemes specific to {p.get('state')} in state_specific, and 2 to 4 schemes in might_qualify.
4. Include 4 daily_monthly_entitlements, 5 urgent_actions (time-sensitive or highest impact), 4 useful_portals, and 3 to 4 common_mistakes (scams, e-KYC, documentation pitfalls).
5. Compute realistic monthly_estimate_inr, annual_estimate_inr (excluding insurance face value), and insurance_cover_inr (e.g. 500000 for Ayushman Bharat if eligible).
6. {lang_note}
7. Never invent fake fees; note when CSC/applications are free or nominal. Always mention current month/seasonal intake considerations (current date: {datetime.now().strftime('%B %Y')}).

Required JSON schema:
{{
  "state_name": "{p.get('state')}",
  "definitely_qualified": [
    {{
      "name": "Scheme full name",
      "ministry": "Ministry or Department",
      "category": "Agriculture | Health | Food | Housing | Education | Women | Employment | Financial | Sanitation | Energy | Social Justice",
      "why_qualify": "Specific reason citing user's profile values",
      "benefit_amount": "Exact ₹ amount or benefit summary",
      "annual_value_inr": 6000,
      "documents": ["Aadhaar Card", "Bank Passbook"],
      "where_to_apply": "Office or CSC / Portal instructions",
      "portal_url": "https://example.gov.in",
      "deadline": "Ongoing or specific seasonal window",
      "helpline": "Phone number",
      "processing_time": "Expected timeline",
      "application_mode": "Online / CSC / Offline"
    }}
  ],
  "state_specific": [
    {{
      "name": "State scheme name",
      "ministry": "State Department",
      "category": "Category",
      "why_qualify": "Specific reason",
      "benefit_amount": "Exact ₹ amount",
      "annual_value_inr": 12000,
      "documents": ["Document 1", "Document 2"],
      "where_to_apply": "State office / portal",
      "portal_url": "https://state.gov.in",
      "deadline": "Ongoing or deadline",
      "helpline": "Helpline number",
      "processing_time": "Timeline",
      "application_mode": "Online / CSC / Offline"
    }}
  ],
  "might_qualify": [
    {{
      "name": "Scheme name",
      "ministry": "Ministry / Dept",
      "why_check": "Why they might qualify",
      "what_to_check": "Exact condition or office to verify",
      "estimated_benefit": "Potential benefit",
      "portal_url": "https://example.gov.in"
    }}
  ],
  "daily_monthly_entitlements": [
    {{
      "category": "Ration | Healthcare | Medicines | Power | Travel | Utilities",
      "title": "Short title",
      "detail": "What they get every day/month",
      "where_to_claim": "Where to use it"
    }}
  ],
  "urgent_actions": [
    {{
      "priority": "High | Medium",
      "title": "Action headline",
      "description": "Clear step-by-step action for this week",
      "deadline_note": "Why do it now",
      "link_url": "https://example.gov.in"
    }}
  ],
  "useful_portals": [
    {{
      "name": "Portal or App name",
      "type": "Official Portal | Mobile App",
      "description": "What citizen can check or do",
      "url": "https://example.gov.in"
    }}
  ],
  "benefit_summary": {{
    "monthly_estimate_inr": 3500,
    "annual_estimate_inr": 42000,
    "insurance_cover_inr": 500000,
    "summary_text": "One sentence summary of total cash, subsidy, and health cover",
    "breakdown": [
      {{"label": "Scheme name", "value_inr": 6000}}
    ]
  }},
  "common_mistakes": [
    {{
      "title": "Mistake or Scam warning",
      "description": "What goes wrong",
      "tip": "How to stay safe"
    }}
  ],
  "closing_message": "Warm encouraging message ending with Yeh sab aapka haq hai!"
}}"""

    raw_text = _call_gemini(
        system_instruction=system_instruction,
        contents=[{"role": "user", "parts": [{"text": profile_text}]}],
        json_mode=True,
        temperature=0.2,
        max_tokens=8192
    )

    try:
        parsed = _extract_json(raw_text)
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Received unexpected format from AI advisor. Please try again. ({exc})"
        )

    normalized = _normalize_report(parsed, p.get("state", "India"))
    return {
        "reference_id": _generate_ref_id(),
        "generated_at": datetime.now().strftime("%d %b %Y, %I:%M %p IST"),
        "source": "Sahayak AI Engine",
        "applicant_name": p.get("applier_name") or "Citizen",
        "state": p.get("state"),
        "report": normalized
    }


@app.post("/api/ask-sahayak")
def ask_sahayak(req: ChatRequest):
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    context_blocks = []
    if req.profile:
        context_blocks.append("ACTIVE CITIZEN PROFILE:\n" + _format_profile_text(req.profile))
    if req.report:
        def_names = [s.get("name") for s in req.report.get("definitely_qualified", []) if s.get("name")]
        state_names = [s.get("name") for s in req.report.get("state_specific", []) if s.get("name")]
        might_names = [s.get("name") for s in req.report.get("might_qualify", []) if s.get("name")]
        context_blocks.append(
            "MATCHED SCHEMES SUMMARY:\n"
            f"- Definitely Qualified: {', '.join(def_names) or 'None yet'}\n"
            f"- State Schemes: {', '.join(state_names) or 'None yet'}\n"
            f"- Worth Checking: {', '.join(might_names) or 'None yet'}"
        )
    if req.job_report:
        c_jobs = [j.get("title") for j in req.job_report.get("eligible_central_jobs", []) if j.get("title")]
        s_jobs = [j.get("title") for j in req.job_report.get("eligible_state_jobs", []) if j.get("title")]
        context_blocks.append(
            "MATCHED GOVERNMENT JOBS & EXAMS:\n"
            f"- Central Exams/Posts: {', '.join(c_jobs) or 'None yet'}\n"
            f"- State Jobs: {', '.join(s_jobs) or 'None yet'}"
        )

    lang_hint = "Reply in simple Hindi (Devanagari) unless the user writes in English." if req.language == "hi" else "Match the user's language (English, Hindi, or Hinglish)."
    system_instruction = (
        "You are Sahayak, the official-style 24x7 AI advisor for BOTH Indian Government Jobs/Recruitment (SSC, UPSC, Railways, Banking, Defence, Police, State PSC, Teaching, PSU, India Post GDS, NCS) "
        "AND Government Welfare Schemes/Subsidies. "
        "Give practical, concise, accurate answers with exact eligibility rules, category age relaxations, pay levels, syllabus/preparation tips, required documents, official .gov.in portals, and toll-free helplines. "
        "Warn citizens against fake job SMS/WhatsApp scams, bribes, middlemen, and OTP fraud when relevant. Use short bullet points for readability. "
        f"{lang_hint}\n\n"
        + ("\n\n".join(context_blocks) if context_blocks else "No profile loaded yet; still answer generally and invite them to use the Govt Jobs Finder or Scheme Eligibility Finder for personalized matches.")
    )

    contents: List[Dict[str, Any]] = []
    for item in req.history[-8:]:
        role = "model" if item.get("role") == "assistant" else "user"
        text = str(item.get("content", "")).strip()
        if text:
            contents.append({"role": role, "parts": [{"text": text}]})
    contents.append({"role": "user", "parts": [{"text": req.message.strip()}]})

    reply = _call_gemini(
        system_instruction=system_instruction,
        contents=contents,
        json_mode=False,
        temperature=0.35,
        max_tokens=2048
    )
    return {"reply": reply}


ALLOWED_NAV_VIEWS = {"home", "jobs", "profile", "eligibility", "report", "documents", "assistant", "helpdesk"}
ALLOWED_JOB_PRESETS = {"grad_ssc", "twelfth_defence", "tenth_gds"}
ALLOWED_SCHEME_PRESETS = {"ramesh_farmer", "sunita_widow", "aarav_student"}


class SiteChatRequest(BaseModel):
    message: str
    current_view: str = "home"
    has_scheme_report: bool = False
    has_job_report: bool = False
    history: List[Dict[str, str]] = Field(default_factory=list)
    language: str = "en"


@app.post("/api/site-chat")
def site_chat(req: SiteChatRequest):
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    lang_hint = (
        "Reply in simple Hindi (Devanagari script) unless the user asks in English."
        if req.language == "hi"
        else "Match the user's language (English, Hindi, or Hinglish)."
    )

    system_instruction = f"""You are Sahayak Guide, the built-in website navigation assistant (floating chatbot) on the SAHAYAK Government Jobs & Citizen Welfare Portal.
Your primary mission is to help visitors immediately find WHERE anything is on this website, guide them step-by-step if they are confused, and answer quick questions about government jobs, welfare schemes, official portals, or helplines.

EXACT WEBSITE MAP (only reference real sections & features that exist below):
1. view="home" ("Home"): Hero banner with Quick Start form, Job Demo pills, Government Job Sectors strip (10 sectors), Welfare Scheme Categories grid (8 categories), How Portal Works timeline, and Official National Services links.
2. view="jobs" ("Govt Jobs Finder"): Find eligible Central & State government exams/posts (SSC, UPSC, Railways RRB, Banking IBPS/SBI, Defence, State PSC, Police, Teaching, PSU, India Post GDS, Apprenticeships). Applies real OBC/SC/ST/EWS/PwBD age relaxation rules. Features: Quick Job-Seeker Demos, "Sync from Citizen Profile" button, Preferred Sectors tiles, filter tabs (All / Central / State / Apprentice / Saved), search bar, 90-Day Preparation Roadmap checklist, Fake Job Scam Alerts, "Download .md", "Print Job Plan", and Always-Active Official Recruitment Portals (ssc.gov.in, upsc.gov.in, ncs.gov.in, ibps.in, rrbcdg.gov.in, indiapostgdsonline.gov.in, joinindianarmy.nic.in, employmentnews.gov.in).
3. view="profile" ("Profile & e-Card"): Enter Applicant Name, Mobile, Email, Govt ID Type (Aadhaar/PAN/Voter ID/Ration/Passport/DL), ID Number, and optional local Photo upload. Generates the live **e-Sahayak Digital Benefits Card** with deterministic barcode, "Download Card (PNG)" button, and "Print e-Card" button.
4. view="eligibility" ("Scheme Finder"): 5-step guided wizard for Welfare Schemes:
   - Step 1: Personal & Demographics (Age, Gender, Category, Religion, Disability, Marital Status)
   - Step 2: Location & Ration (State/UT, District, Rural/Urban/Tribal, BPL, Ration Card)
   - Step 3: Financial & Housing (Annual Income with quick slab chips, Land, Home, Bank, Jan Dhan)
   - Step 4: Education & Work (Qualification, Studying, conditional Farmer & MSME fields)
   - Step 5: Family & 12 Daily Life Needs → Submit "Find Eligible Schemes (Dhoondhein Schemes)".
5. view="report" ("Scheme Report"): Displays the generated welfare scheme report (Reference ID, Monthly/Annual/Insurance KPIs, Central & State scheme cards, filter tabs & search, Save/Bookmark button, Daily/Monthly Entitlements, Urgent Action Checklist, Scam Warnings, Official Portals, "Download .md", "Print Official Report").
6. view="documents" ("Documents"): Consolidated Document Readiness Checklist auto-generated from the user's Scheme Report, with browser-saved checkboxes + guides for Income/Caste/Residence, Aadhaar DBT bank seeding, and UDID Disability Card.
7. view="assistant" ("Ask Sahayak (AI)"): Full-page 24x7 deep Q&A desk for detailed syllabus, 60-day prep plans, or multi-turn scheme questions.
8. view="helpdesk" ("Helpdesk"): National Toll-Free Helpline Directory (NCS 1514, SSC, UPSC, PM-KISAN 155261, Ayushman 14555, Ration 1967, NSP, Ujjwala 1906, Elder Line 14567, Women 181, Cybercrime/Fake Job Fraud 1930, UIDAI 1947) and FAQ accordion.

TOP UTILITY BAR CONTROLS:
- "Skip to Main Content", Text resize buttons (A- / A / A+), High-Contrast toggle button, Language switch (English / हिन्दी), and top navbar "Load Sample Profile..." dropdown.

NO LOGIN / NO API KEY NEEDED: Everything works automatically and free of cost.

Current user location on website: view="{req.current_view}"
Has Scheme Report generated: {req.has_scheme_report}
Has Job Report generated: {req.has_job_report}

Return ONLY valid JSON matching this schema (no markdown fences):
{{
  "reply": "Clear, friendly, concise answer (2-4 sentences or short lines) telling them EXACTLY where to go and what to click. {lang_hint}",
  "actions": [
    {{"label": "Short button label", "type": "view | job_preset | scheme_preset | lang | contrast | url", "target": "valid target"}}
  ]
}}

Allowed targets:
- For type="view": one of home, jobs, profile, eligibility, report, documents, assistant, helpdesk
- For type="job_preset": one of grad_ssc, twelfth_defence, tenth_gds
- For type="scheme_preset": one of ramesh_farmer, sunita_widow, aarav_student
- For type="lang": en or hi
- For type="contrast": toggle
- For type="url": genuine official https://... (.gov.in / .nic.in / ibps.in) URL

Provide 1 to 3 genuinely helpful action buttons whenever relevant."""

    contents: List[Dict[str, Any]] = []
    for item in req.history[-6:]:
        role = "model" if item.get("role") == "assistant" else "user"
        text = str(item.get("content", "")).strip()
        if text:
            contents.append({"role": role, "parts": [{"text": text}]})
    contents.append({"role": "user", "parts": [{"text": req.message.strip()}]})

    raw = _call_gemini(
        system_instruction=system_instruction,
        contents=contents,
        json_mode=True,
        temperature=0.25,
        max_tokens=1024
    )

    try:
        parsed = _extract_json(raw)
        reply = str(parsed.get("reply", "")).strip() or "Use the navigation bar at the top to open Govt Jobs Finder, Profile & e-Card, Scheme Finder, Documents, or Helpdesk."
        raw_actions = parsed.get("actions", [])
    except Exception:
        reply = raw.strip()
        raw_actions = []

    safe_actions = []
    if isinstance(raw_actions, list):
        for act in raw_actions[:3]:
            if not isinstance(act, dict):
                continue
            atype = str(act.get("type", "")).strip()
            target = str(act.get("target", "")).strip()
            label = str(act.get("label", "")).strip()[:40]
            if not label or not target:
                continue
            if atype == "view" and target in ALLOWED_NAV_VIEWS:
                safe_actions.append({"label": label, "type": atype, "target": target})
            elif atype == "job_preset" and target in ALLOWED_JOB_PRESETS:
                safe_actions.append({"label": label, "type": atype, "target": target})
            elif atype == "scheme_preset" and target in ALLOWED_SCHEME_PRESETS:
                safe_actions.append({"label": label, "type": atype, "target": target})
            elif atype == "lang" and target in ("en", "hi"):
                safe_actions.append({"label": label, "type": atype, "target": target})
            elif atype == "contrast":
                safe_actions.append({"label": label, "type": atype, "target": "toggle"})
            elif atype == "url" and re.match(r"^https://[a-zA-Z0-9.-]+", target):
                safe_actions.append({"label": label, "type": atype, "target": target})

    return {"reply": reply, "actions": safe_actions}


@app.post("/api/export-markdown", response_class=PlainTextResponse)
def export_markdown(req: ExportRequest):
    r = req.report
    p = req.profile
    lines = [
        "# SAHAYAK — Citizen Welfare & Scheme Advisory Report",
        f"**Reference ID:** {req.reference_id}  ",
        f"**Generated On:** {req.generated_at or datetime.now().strftime('%d %b %Y, %I:%M %p IST')}  ",
        f"**Applicant:** {p.get('applier_name') or 'Citizen'}  ",
        f"**State / UT:** {p.get('state') or ''} ({p.get('district') or 'General District'}, {p.get('area_type') or ''})  ",
        f"**Annual Family Income:** ₹{int(p.get('income') or 0):,}",
        "",
        "---",
        ""
    ]

    summary = r.get("benefit_summary", {})
    lines.extend([
        "## Estimated Benefit Summary",
        f"- **Estimated Monthly Benefit:** ₹{int(summary.get('monthly_estimate_inr') or 0):,}",
        f"- **Estimated Annual Value:** ₹{int(summary.get('annual_estimate_inr') or 0):,}",
        f"- **Healthcare / Insurance Cover:** ₹{int(summary.get('insurance_cover_inr') or 0):,}",
        ""
    ])
    if summary.get("summary_text"):
        lines.append(summary["summary_text"])
        lines.append("")

    def write_section(title: str, items: List[Dict[str, Any]]):
        if not items:
            return
        lines.append(f"## {title}")
        lines.append("")
        for s in items:
            lines.append(f"### {s.get('name')} ({s.get('ministry')})")
            lines.append(f"- **Benefit:** {s.get('benefit_amount')}")
            lines.append(f"- **Why You Qualify:** {s.get('why_qualify')}")
            if s.get("documents"):
                lines.append(f"- **Documents Needed:** {', '.join(s.get('documents', []))}")
            lines.append(f"- **Where to Apply:** {s.get('where_to_apply')}")
            lines.append(f"- **Official Portal:** {s.get('portal_url')}")
            lines.append(f"- **Deadline:** {s.get('deadline')} | **Helpline:** {s.get('helpline')} | **Timeline:** {s.get('processing_time')}")
            lines.append("")

    write_section("Schemes You Definitely Qualify For (Central)", r.get("definitely_qualified", []))
    write_section(f"State-Specific Schemes ({r.get('state_name', '')})", r.get("state_specific", []))

    if r.get("might_qualify"):
        lines.append("## Schemes Worth Checking")
        lines.append("")
        for s in r["might_qualify"]:
            lines.append(f"- **{s.get('name')}** ({s.get('ministry')}) — {s.get('why_check')} | *Check:* {s.get('what_to_check')} ({s.get('portal_url')})")
        lines.append("")

    if r.get("daily_monthly_entitlements"):
        lines.append("## Daily / Monthly Entitlements")
        lines.append("")
        for e in r["daily_monthly_entitlements"]:
            lines.append(f"- **[{e.get('category')}] {e.get('title')}:** {e.get('detail')} *(Claim at: {e.get('where_to_claim')})*")
        lines.append("")

    if r.get("urgent_actions"):
        lines.append("## Urgent Action Plan (This Week)")
        lines.append("")
        for i, a in enumerate(r["urgent_actions"], 1):
            lines.append(f"{i}. **[{a.get('priority', 'Action')}] {a.get('title')}:** {a.get('description')}")
        lines.append("")

    if r.get("common_mistakes"):
        lines.append("## Common Mistakes & Scam Warnings")
        lines.append("")
        for m in r["common_mistakes"]:
            lines.append(f"- **{m.get('title')}:** {m.get('description')} *(Tip: {m.get('tip')})*")
        lines.append("")

    lines.append("---")
    lines.append(f"*{r.get('closing_message', 'Yeh sab aapka haq hai!')}*")
    lines.append("")
    lines.append("> Disclaimer: This report is generated by Sahayak AI welfare advisor for informational guidance. Verify final eligibility and submit applications only on official `.gov.in` portals or authorized Common Service Centres (CSCs).")
    return "\n".join(lines)


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("server:app", host="0.0.0.0", port=port, reload=False)
