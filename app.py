# ==============================================================================
# MedExplain — Clinical Medication Label & Patient Counseling System (Prototype)
# © 2026 Waad Alwagdani, PharmD (وعد الوقداني) · waadnalwagdani@gmail.com
#        LinkedIn: https://www.linkedin.com/in/waad-alwagdani/
# Co-developed with: Walaa Alasous, PharmD (ولاء العسعوس) · Alasouswalaa@gmail.com
#        LinkedIn: https://www.linkedin.com/in/walaa-alasous-pharmd-ولاء-العسعوس-67748b372/
# All rights reserved. Joint intellectual property of the listed contributors.
# Not to be copied, reused, or redistributed without written permission.
# ==============================================================================

import json
import urllib.parse
from datetime import date

import streamlit as st
import streamlit.components.v1 as components

from medexplain_medication_database import MEDICATIONS

# ==============================================================================
# Section: Page Configuration & Clean Light Clinical Theme
# Developed by: Waad Alwagdani, PharmD (waadnalwagdani@gmail.com)
# ==============================================================================

st.set_page_config(
    page_title="MedExplain | Clinical Dispensing & Counseling",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    :root {
        color-scheme: light !important;
        --primary-color: #0D7377;
        --background-color: #F4F7FA;
        --secondary-background-color: #FFFFFF;
        --text-color: #0F2942;
    }

    html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background-color: #F4F7FA !important;
        color: #0F2942 !important;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
    }

    [data-testid="stToolbar"], [data-testid="stHeader"], #MainMenu, footer {
        visibility: hidden !important;
        height: 0px !important;
    }

    .block-container {
        padding-top: 1.2rem !important;
        padding-bottom: 2.5rem !important;
        max-width: 880px !important;
    }

    label[data-testid="stWidgetLabel"] p,
    div[data-testid="stWidgetLabel"] p {
        color: #0F2942 !important;
        font-weight: 700 !important;
        font-size: 0.92rem !important;
    }

    /* Selectbox */
    div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border: 1.5px solid #94A3B8 !important;
        border-radius: 8px !important;
        color: #0F2942 !important;
    }
    div[data-baseweb="select"] *,
    div[data-baseweb="select"] svg {
        color: #0F2942 !important;
        fill: #0F2942 !important;
        -webkit-text-fill-color: #0F2942 !important;
    }
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div,
    ul[role="listbox"],
    ul[role="listbox"] li {
        background-color: #FFFFFF !important;
        color: #0F2942 !important;
    }
    ul[role="listbox"] li * {
        color: #0F2942 !important;
        -webkit-text-fill-color: #0F2942 !important;
    }
    ul[role="listbox"] li:hover {
        background-color: #E6F4F4 !important;
    }

    /* Textarea & Inputs */
    div[data-baseweb="textarea"],
    div[data-baseweb="base-input"] {
        background-color: #FFFFFF !important;
        border: 1.5px solid #94A3B8 !important;
        border-radius: 8px !important;
    }
    textarea, input[type="text"] {
        background-color: #FFFFFF !important;
        color: #0F2942 !important;
        -webkit-text-fill-color: #0F2942 !important;
        caret-color: #0F2942 !important;
        font-size: 0.95rem !important;
        font-weight: 500 !important;
    }

    /* Radio Buttons */
    div[data-testid="stRadio"] *,
    div[role="radiogroup"] * {
        color: #0F2942 !important;
        -webkit-text-fill-color: #0F2942 !important;
        font-weight: 600 !important;
    }

    /* Tabs */
    button[data-baseweb="tab"] p {
        color: #475569 !important;
        font-weight: 600 !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] p {
        color: #0D7377 !important;
        font-weight: 700 !important;
    }

    /* File Uploader */
    section[data-testid="stFileUploaderDropzone"] {
        background-color: #FFFFFF !important;
        border: 1.5px dashed #94A3B8 !important;
    }
    section[data-testid="stFileUploaderDropzone"] * {
        color: #0F2942 !important;
        -webkit-text-fill-color: #0F2942 !important;
    }

    /* Buttons */
    .stButton > button[kind="primary"],
    .stButton > button[data-testid="baseButton-primary"],
    .stButton > button[data-testid="stBaseButton-primary"] {
        background-color: #0D7377 !important;
        border: 1.5px solid #0D7377 !important;
        border-radius: 8px !important;
        padding: 0.55rem 1rem !important;
    }
    .stButton > button[kind="primary"] *,
    .stButton > button[data-testid="baseButton-primary"] *,
    .stButton > button[data-testid="stBaseButton-primary"] * {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        font-weight: 700 !important;
    }
    .stButton > button[kind="primary"]:hover,
    .stButton > button[data-testid="baseButton-primary"]:hover,
    .stButton > button[data-testid="stBaseButton-primary"]:hover {
        background-color: #09585B !important;
        border-color: #09585B !important;
    }

    .stButton > button[kind="secondary"],
    .stButton > button[data-testid="baseButton-secondary"],
    .stButton > button[data-testid="stBaseButton-secondary"] {
        background-color: #FFFFFF !important;
        border: 1.5px solid #0F2942 !important;
        border-radius: 8px !important;
        padding: 0.55rem 1rem !important;
    }
    .stButton > button[kind="secondary"] *,
    .stButton > button[data-testid="baseButton-secondary"] *,
    .stButton > button[data-testid="stBaseButton-secondary"] * {
        color: #0F2942 !important;
        -webkit-text-fill-color: #0F2942 !important;
        font-weight: 600 !important;
    }
    .stButton > button[kind="secondary"]:hover,
    .stButton > button[data-testid="baseButton-secondary"]:hover,
    .stButton > button[data-testid="stBaseButton-secondary"]:hover {
        background-color: #E6F4F4 !important;
        border-color: #0D7377 !important;
    }

    /* Institutional Header Banner */
    .app-header {
        background-color: #0F2942;
        padding: 20px 24px;
        border-radius: 10px;
        margin-bottom: 16px;
        border-bottom: 4px solid #0D7377;
    }
    .app-header h1 {
        margin: 0;
        font-size: 1.65rem;
        font-weight: 800;
        letter-spacing: 0.3px;
        color: #FFFFFF !important;
    }
    .app-header p {
        margin: 6px 0 0 0;
        font-size: 0.92rem;
        color: #CBD5E1 !important;
    }

    .badge-tag {
        display: inline-block;
        background-color: #E6F4F4;
        color: #0D7377 !important;
        border: 1px solid #80CBC4;
        padding: 4px 12px;
        border-radius: 5px;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.4px;
        margin-bottom: 12px;
    }
    .inline-pill {
        display: inline-block;
        background-color: #E6F4F4;
        color: #0F2942 !important;
        border: 1px solid #99D5D2;
        padding: 1px 8px;
        border-radius: 4px;
        font-weight: 700;
        font-size: 0.88rem;
    }

    /* EHR Patient Summary Strip */
    .ehr-strip {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 12px;
        margin: 12px 0 16px 0;
    }
    .ehr-tile {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-left: 4px solid #0D7377;
        border-radius: 8px;
        padding: 12px 14px;
    }
    .ehr-label {
        font-size: 0.76rem;
        font-weight: 700;
        text-transform: uppercase;
        color: #475569 !important;
        margin-bottom: 4px;
    }
    .ehr-value {
        font-size: 1.1rem;
        font-weight: 800;
        color: #0F2942 !important;
    }

    .clinical-card {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 10px;
        padding: 16px 18px;
        margin-bottom: 14px;
        color: #0F2942 !important;
    }

    /* =========================================================================
       ELEGANT 3-COLUMN PHARMACY DISPENSING LABEL (Hospital Thermal Standard)
       ========================================================================= */
    .rx-label-shell {
        background-color: #FFFFFF;
        border: 1.5px solid #CBD5E1;
        border-radius: 12px;
        padding: 18px 20px;
        margin: 14px 0 18px 0;
        box-shadow: 0 8px 24px rgba(15, 41, 66, 0.08);
        display: grid;
        grid-template-columns: 42px 1fr 210px;
        gap: 18px;
        align-items: stretch;
        color: #0F172A !important;
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
    }

    /* Left Column: Vertical Barcode */
    .rx-barcode-col {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding-right: 10px;
        border-right: 1px solid #E2E8F0;
    }

    /* Center Column: Main Prescription Details */
    .rx-main-col {
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        min-width: 0;
    }
    .rx-patient-header {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        gap: 10px;
        margin-bottom: 10px;
    }
    .rx-patient-name {
        font-size: 1.22rem;
        font-weight: 800;
        letter-spacing: 0.3px;
        color: #0F2942 !important;
        text-transform: uppercase;
        line-height: 1.15;
    }
    .rx-patient-sub {
        font-size: 0.78rem;
        font-weight: 600;
        color: #475569 !important;
        margin-top: 3px;
        letter-spacing: 0.2px;
    }
    .rx-date-stamp {
        font-size: 0.76rem;
        font-weight: 700;
        color: #475569 !important;
        white-space: nowrap;
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        padding: 4px 8px;
        border-radius: 5px;
    }

    /* Central Highlighted Drug & Sig Box */
    .rx-drug-frame {
        border: 1.5px solid #0D7377;
        border-radius: 8px;
        padding: 12px 14px;
        background-color: #FCFDFE;
        margin-bottom: 12px;
    }
    .rx-drug-highlight {
        display: inline-block;
        background-color: #FEF3C7;
        color: #0F2942 !important;
        border-left: 3.5px solid #D97706;
        padding: 3px 10px;
        border-radius: 3px;
        font-size: 1.06rem;
        font-weight: 800;
        letter-spacing: 0.2px;
        margin-bottom: 4px;
    }
    .rx-drug-highlight-rtl {
        display: inline-block;
        background-color: #FEF3C7;
        color: #0F2942 !important;
        border-right: 3.5px solid #D97706;
        padding: 3px 10px;
        border-radius: 3px;
        font-size: 1.08rem;
        font-weight: 800;
        margin-bottom: 4px;
    }
    .rx-drug-meta {
        font-size: 0.78rem;
        font-style: italic;
        font-weight: 600;
        color: #475569 !important;
        margin-bottom: 9px;
    }
    .rx-sig-text {
        font-size: 1.02rem;
        font-weight: 800;
        line-height: 1.5;
        color: #0F172A !important;
        margin-bottom: 8px;
    }
    .rx-sig-chips {
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
        font-size: 0.76rem;
        font-weight: 700;
        color: #0F2942 !important;
    }
    .rx-sig-chip {
        background: #EDF2F7;
        border: 1px solid #CBD5E1;
        padding: 2px 8px;
        border-radius: 4px;
    }

    /* Bottom Row: RX Number + Metadata + Pharmacy Branding */
    .rx-bottom-row {
        display: flex;
        justify-content: space-between;
        align-items: flex-end;
        gap: 12px;
        padding-top: 2px;
    }
    .rx-id-badge {
        display: inline-block;
        background-color: #FEF3C7;
        color: #0F2942 !important;
        padding: 3px 10px;
        border-radius: 4px;
        font-size: 0.88rem;
        font-weight: 800;
        letter-spacing: 0.5px;
        margin-bottom: 6px;
    }
    .rx-meta-grid {
        display: flex;
        gap: 16px;
        font-size: 0.72rem;
        color: #475569 !important;
        line-height: 1.35;
    }
    .rx-meta-grid strong {
        display: block;
        font-size: 0.8rem;
        color: #0F2942 !important;
    }
    .rx-pharmacy-brand {
        text-align: right;
        line-height: 1.15;
    }
    .rx-pharmacy-brand-name {
        font-size: 1.25rem;
        font-weight: 900;
        color: #0D7377 !important;
        letter-spacing: -0.3px;
    }
    .rx-pharmacy-brand-sub {
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        color: #0F2942 !important;
        margin-top: 2px;
    }

    /* Right Column: QR + Auxiliary Counseling Panel */
    .rx-aux-col {
        border-left: 1.5px solid #E2E8F0;
        padding-left: 16px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }
    .rx-aux-header {
        font-size: 0.74rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        color: #0F2942 !important;
        text-align: center;
        margin-bottom: 6px;
    }
    .rx-aux-qr {
        display: flex;
        flex-direction: column;
        align-items: center;
        margin-bottom: 8px;
    }
    .rx-aux-qr img {
        width: 96px;
        height: 96px;
        padding: 4px;
        border: 1px solid #CBD5E1;
        border-radius: 6px;
        background: #FFFFFF;
    }
    .rx-aux-qr-cap {
        font-size: 0.68rem;
        font-weight: 700;
        color: #0D7377 !important;
        margin-top: 4px;
        text-align: center;
    }
    .rx-aux-divider {
        border: none;
        border-top: 1.5px solid #0F2942;
        margin: 8px 0;
    }
    .rx-aux-block-title {
        font-size: 0.7rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: #0D7377 !important;
        margin-bottom: 3px;
    }
    .rx-aux-text {
        font-size: 0.8rem;
        font-weight: 600;
        line-height: 1.42;
        color: #1E293B !important;
    }
    .rx-aux-caution {
        font-size: 0.72rem;
        font-weight: 500;
        line-height: 1.38;
        color: #475569 !important;
    }

    @media (max-width: 720px) {
        .rx-label-shell {
            grid-template-columns: 1fr;
        }
        .rx-barcode-col {
            display: none;
        }
        .rx-aux-col {
            border-left: none;
            border-top: 1.5px solid #E2E8F0;
            padding-left: 0;
            padding-top: 12px;
        }
    }

    /* Patient Mobile View Card */
    .patient-shell {
        background-color: #FFFFFF;
        border: 2px solid #0D7377;
        border-radius: 14px;
        padding: 20px;
        margin-top: 10px;
        box-shadow: 0 4px 12px rgba(15, 41, 66, 0.08);
    }
    .info-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 10px;
        margin: 14px 0;
    }
    .info-tile {
        background-color: #F8FAFC;
        border: 1px solid #CBD5E1;
        border-radius: 8px;
        padding: 10px 12px;
    }
    .info-tile-label {
        font-size: 0.78rem;
        font-weight: 700;
        color: #475569 !important;
        margin-bottom: 4px;
    }
    .info-tile-value {
        font-size: 1rem;
        font-weight: 800;
        color: #0F2942 !important;
    }
    .counseling-highlight {
        background-color: #FEF9E7;
        border-left: 4px solid #D97706;
        padding: 12px 14px;
        border-radius: 6px;
        margin-top: 12px;
        color: #1E293B !important;
    }
    .counseling-highlight-rtl {
        background-color: #FEF9E7;
        border-right: 4px solid #D97706;
        padding: 12px 14px;
        border-radius: 6px;
        margin-top: 12px;
        color: #1E293B !important;
    }

    .disclaimer-box {
        background-color: #EDF2F7;
        border: 1px solid #CBD5E1;
        border-radius: 8px;
        padding: 10px 14px;
        margin-top: 10px;
        font-size: 0.85rem;
        font-weight: 500;
        color: #334155 !important;
    }
    .success-box {
        background-color: #E6F4EA;
        border: 1px solid #81C995;
        border-radius: 8px;
        padding: 10px 14px;
        margin: 10px 0;
        font-size: 0.9rem;
        font-weight: 600;
        color: #137333 !important;
    }

    /* Footer Attribution */
    .attribution-footer {
        margin-top: 28px;
        padding-top: 14px;
        border-top: 1px solid #CBD5E1;
        font-size: 0.84rem;
        color: #334155 !important;
        text-align: center;
        line-height: 1.8;
    }
    .attribution-footer a {
        color: #0D7377 !important;
        font-weight: 700;
        text-decoration: none;
    }
    .attribution-footer a:hover {
        text-decoration: underline;
    }

    /* Print Mode: Print ONLY the Dispensing Sticker */
    @media print {
        body * {
            visibility: hidden;
        }
        .printable-area, .printable-area * {
            visibility: visible;
        }
        .printable-area {
            position: fixed;
            left: 0;
            top: 0;
            width: 100%;
            margin: 0;
            padding: 8px;
        }
        .rx-label-shell {
            box-shadow: none !important;
            border: 1.5px solid #0F2942 !important;
        }
        .no-print {
            display: none !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def build_vertical_barcode_svg(code_str: str) -> str:
    """Generate a crisp, deterministic vertical pharmacy barcode SVG for each RX ID."""
    seed = sum((idx + 1) * ord(ch) for idx, ch in enumerate(code_str))
    y = 0
    rects = []
    # Start guard bars
    for h in (2, 1, 2):
        rects.append(f'<rect x="0" y="{y}" width="30" height="{h}" fill="#0F2942"/>')
        y += h + 2
    step = 0
    while y < 236:
        val = (seed * (step + 7) + step * 31) % 11
        bar_h = 1.2 if val < 4 else (2.4 if val < 8 else 3.6)
        gap_h = 1.4 if (val % 3 == 0) else 2.2
        rects.append(f'<rect x="0" y="{y:.1f}" width="30" height="{bar_h:.1f}" fill="#0F2942"/>')
        y += bar_h + gap_h
        step += 1
    # End guard bars
    rects.append(f'<rect x="0" y="{y:.1f}" width="30" height="2.4" fill="#0F2942"/>')
    total_h = int(y + 4)
    return (
        f'<svg width="30" height="{total_h}" viewBox="0 0 30 {total_h}" '
        f'xmlns="http://www.w3.org/2000/svg" aria-label="Prescription Barcode">'
        + "".join(rects)
        + "</svg>"
    )


# ==============================================================================
# Section: Hospital Mock Prescriptions, Nationality Mapping & Localization
# Clinical Database: Walaa Alasous, PharmD (Alasouswalaa@gmail.com)
# EHR Workflow & Logic: Waad Alwagdani, PharmD (waadnalwagdani@gmail.com)
# ==============================================================================

LANGUAGES = ["English", "العربية", "اردو"]
RTL_LANGUAGES = {"العربية", "اردو"}

SPEECH_LOCALE = {
    "English": "en-US",
    "العربية": "ar-SA",
    "اردو": "ur-PK",
}

NATIONALITY_TO_SUGGESTED_LANG = {
    "Saudi Arabia": "العربية",
    "Egypt": "العربية",
    "Pakistan": "اردو",
    "India": "اردو",
    "United Kingdom": "English",
    "Philippines": "English",
}

HOSPITAL_PRESCRIPTIONS = {
    "RX-458762": {
        "patient_name": "Alex M.",
        "mrn": "MRN-12345",
        "nationality": "Pakistan",
        "med_key": "DIVIDO 75 mg",
        "qty": "14 Capsules",
        "default_note": {
            "English": "Take after food to prevent stomach upset.",
            "العربية": "يُؤخذ بعد الأكل لتجنب تهيج المعدة.",
            "اردو": "معدے کی تکلیف سے بچنے کے لیے کھانے کے بعد لیں۔",
        },
    },
    "RX-458763": {
        "patient_name": "Tariq A.",
        "mrn": "MRN-20419",
        "nationality": "Saudi Arabia",
        "med_key": "Tabuvan 160 mg",
        "qty": "60 Tablets",
        "default_note": {
            "English": "Monitor blood pressure regularly and do not stop suddenly.",
            "العربية": "راقب ضغط الدم بانتظام ولا توقف الدواء فجأة.",
            "اردو": "بلڈ پریشر باقاعدگی سے چیک کریں اور دوا اچانک بند نہ کریں۔",
        },
    },
    "RX-458764": {
        "patient_name": "Maria S.",
        "mrn": "MRN-31892",
        "nationality": "Philippines",
        "med_key": "Lorine 10 mg",
        "qty": "7 Tablets",
        "default_note": {
            "English": "Best taken at bedtime; may cause mild drowsiness.",
            "العربية": "يفضل تناوله وقت النوم؛ قد يسبب نعاسًا خفيفًا.",
            "اردو": "سونے کے وقت لینا بہتر ہے؛ ہلکی غنودگی ہو سکتی ہے۔",
        },
    },
    "RX-458765": {
        "patient_name": "Bilal K.",
        "mrn": "MRN-44012",
        "nationality": "India",
        "med_key": "Kafosed 10 mg/5 mL",
        "qty": "1 Bottle (100 mL)",
        "default_note": {
            "English": "Shake bottle well before measuring 5 mL with a dosing syringe.",
            "العربية": "رجّ العبوة جيدًا قبل قياس 5 مل باستخدام سرنجة القياس.",
            "اردو": "خوراک ناپنے سے پہلے بوتل کو اچھی طرح ہلائیں۔",
        },
    },
    "RX-458766": {
        "patient_name": "Noura H.",
        "mrn": "MRN-55901",
        "nationality": "Saudi Arabia",
        "med_key": "Aciloc 20 mg",
        "qty": "28 Tablets",
        "default_note": {
            "English": "Swallow whole 30 minutes before breakfast.",
            "العربية": "يُبلع القرص كاملًا قبل وجبة الإفطار بـ 30 دقيقة.",
            "اردو": "ناشتے سے 30 منٹ پہلے پوری گولی نگل لیں۔",
        },
    },
}

PATIENT_UI = {
    "English": {
        "title": "Your Medication Instructions",
        "subtitle": "Prescription-specific guidance generated by your pharmacist",
        "rx_label": "Prescription ID",
        "patient_label": "Patient",
        "counseling_label": "Special Pharmacist Note",
        "caution_text": "Keep out of reach of children. Contact your pharmacist if you have any questions.",
        "listen_btn": "Listen to Instructions (Audio)",
        "stop_btn": "Stop Audio",
        "disclaimer": "Prototype demonstration only. Always follow your prescribing doctor or pharmacist.",
    },
    "العربية": {
        "title": "تعليمات دوائك الخاصة",
        "subtitle": "إرشادات مخصّصة لوصفتك الطبية معتمدة من الصيدلي",
        "rx_label": "رقم الوصفة",
        "patient_label": "المريض",
        "counseling_label": "ملاحظة الصيدلي الخاصة",
        "caution_text": "يُحفظ بعيدًا عن متناول الأطفال. تواصل مع الصيدلي عند وجود أي استفسار.",
        "listen_btn": "الاستماع إلى التعليمات صوتيًا",
        "stop_btn": "إيقاف الصوت",
        "disclaimer": "نموذج أولي للعرض فقط. التزم دائمًا بتعليمات الطبيب أو الصيدلي.",
    },
    "اردو": {
        "title": "آپ کی دوا کی خاص ہدایات",
        "subtitle": "فارماسسٹ کی جانب سے آپ کے نسخے کے مطابق تیار کردہ رہنمائی",
        "rx_label": "نسخہ نمبر",
        "patient_label": "مریض",
        "counseling_label": "فارماسسٹ کی خاص ہدایت",
        "caution_text": "بچوں کی پہنچ سے دور رکھیں۔ کسی بھی سوال کی صورت میں فارماسسٹ سے رابطہ کریں۔",
        "listen_btn": "ہدایات آواز میں سنیں",
        "stop_btn": "آواز بند کریں",
        "disclaimer": "یہ صرف پروٹوٹائپ نمائش ہے۔ ہمیشہ ڈاکٹر یا فارماسسٹ کی ہدایت پر عمل کریں۔",
    },
}

# ==============================================================================
# Section: Session State & QR Deep-Link Initialization
# Developed by: Waad Alwagdani, PharmD (waadnalwagdani@gmail.com)
# ==============================================================================

try:
    query_rx = st.query_params.get("rx", None)
    query_lang = st.query_params.get("lang", None)
except Exception:
    query_rx, query_lang = None, None

if "view_mode" not in st.session_state:
    st.session_state.view_mode = "patient" if query_rx in HOSPITAL_PRESCRIPTIONS else "pharmacist"

if "active_rx_id" not in st.session_state:
    st.session_state.active_rx_id = query_rx if query_rx in HOSPITAL_PRESCRIPTIONS else "RX-458762"

if "active_med_key" not in st.session_state:
    st.session_state.active_med_key = HOSPITAL_PRESCRIPTIONS[st.session_state.active_rx_id]["med_key"]

if "active_lang" not in st.session_state:
    if query_lang in LANGUAGES:
        st.session_state.active_lang = query_lang
    else:
        nat = HOSPITAL_PRESCRIPTIONS[st.session_state.active_rx_id]["nationality"]
        st.session_state.active_lang = NATIONALITY_TO_SUGGESTED_LANG.get(nat, "English")

if "custom_counseling" not in st.session_state:
    st.session_state.custom_counseling = HOSPITAL_PRESCRIPTIONS[st.session_state.active_rx_id]["default_note"][
        st.session_state.active_lang
    ]

if "last_rx_synced" not in st.session_state:
    st.session_state.last_rx_synced = st.session_state.active_rx_id

if "last_lang_synced" not in st.session_state:
    st.session_state.last_lang_synced = st.session_state.active_lang

# ==============================================================================
# Section: Header & Top Navigation Bar
# Developed by: Waad Alwagdani, PharmD (waadnalwagdani@gmail.com)
# ==============================================================================

st.markdown(
    """
    <div class="app-header no-print">
        <h1>MedExplain</h1>
        <p>Hospital-Integrated Dispensing Labels, Prescription-Specific QR Codes &amp; Multilingual Audio Counseling</p>
    </div>
    """,
    unsafe_allow_html=True,
)

nav1, nav2, nav3 = st.columns(3)
with nav1:
    if st.button(
        "1. Pharmacist Portal (EHR)",
        type="primary" if st.session_state.view_mode == "pharmacist" else "secondary",
        use_container_width=True,
    ):
        st.session_state.view_mode = "pharmacist"
        st.rerun()
with nav2:
    if st.button(
        "2. QR / Barcode Scanner",
        type="primary" if st.session_state.view_mode == "scanner" else "secondary",
        use_container_width=True,
    ):
        st.session_state.view_mode = "scanner"
        st.rerun()
with nav3:
    if st.button(
        "3. Patient View (QR Page)",
        type="primary" if st.session_state.view_mode == "patient" else "secondary",
        use_container_width=True,
    ):
        st.session_state.view_mode = "patient"
        st.rerun()

st.write("")

# ==============================================================================
# Section: View 1 — Pharmacist Portal & Printable 3-Column Pharmacy Label
# Developed by: Waad Alwagdani, PharmD (waadnalwagdani@gmail.com)
# ==============================================================================

if st.session_state.view_mode == "pharmacist":
    st.markdown('<span class="badge-tag">HOSPITAL EHR CONNECTED · PHARMACIST WORKSTATION</span>', unsafe_allow_html=True)

    rx_ids = list(HOSPITAL_PRESCRIPTIONS.keys())
    selected_rx_id = st.selectbox(
        "Step 1–2: Select Active Hospital Prescription",
        rx_ids,
        index=rx_ids.index(st.session_state.active_rx_id),
        format_func=lambda x: f"{x} — {HOSPITAL_PRESCRIPTIONS[x]['patient_name']} ({HOSPITAL_PRESCRIPTIONS[x]['med_key']})",
    )

    rx_record = HOSPITAL_PRESCRIPTIONS[selected_rx_id]
    suggested_lang = NATIONALITY_TO_SUGGESTED_LANG.get(rx_record["nationality"], "English")

    if selected_rx_id != st.session_state.last_rx_synced:
        st.session_state.active_rx_id = selected_rx_id
        st.session_state.active_med_key = rx_record["med_key"]
        st.session_state.active_lang = suggested_lang
        st.session_state.custom_counseling = rx_record["default_note"][suggested_lang]
        st.session_state.last_rx_synced = selected_rx_id
        st.session_state.last_lang_synced = suggested_lang
        st.rerun()

    st.markdown(
        f"""
        <div class="ehr-strip">
            <div class="ehr-tile">
                <div class="ehr-label">Patient</div>
                <div class="ehr-value">{rx_record['patient_name']}</div>
            </div>
            <div class="ehr-tile">
                <div class="ehr-label">Medical Record (MRN)</div>
                <div class="ehr-value">{rx_record['mrn']}</div>
            </div>
            <div class="ehr-tile">
                <div class="ehr-label">Nationality</div>
                <div class="ehr-value">{rx_record['nationality']}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    med_keys = list(MEDICATIONS.keys())
    selected_med_key = st.selectbox(
        "Prescribed Medication (from MedExplain Database)",
        med_keys,
        index=med_keys.index(st.session_state.active_med_key),
    )
    st.session_state.active_med_key = selected_med_key

    st.markdown("<hr style='border:none; border-top:1px solid #CBD5E1; margin:16px 0;'>", unsafe_allow_html=True)
    st.markdown(
        f"""
        <div style="margin-bottom: 10px; line-height: 1.6; color: #0F2942;">
            <strong>Step 3: Patient Language Selection</strong> — System suggested:
            <span class="inline-pill">{suggested_lang}</span>
            (based on nationality: <span class="inline-pill">{rx_record['nationality']}</span>).
            Pharmacist may override per patient preference:
        </div>
        """,
        unsafe_allow_html=True,
    )

    selected_lang = st.radio(
        "Dispensing & QR Language (Independent of Nationality)",
        LANGUAGES,
        index=LANGUAGES.index(st.session_state.active_lang),
        horizontal=True,
    )

    if selected_lang != st.session_state.last_lang_synced:
        st.session_state.active_lang = selected_lang
        st.session_state.custom_counseling = rx_record["default_note"][selected_lang]
        st.session_state.last_lang_synced = selected_lang
        st.rerun()

    med_data = MEDICATIONS[selected_med_key][selected_lang]
    ui_lang = PATIENT_UI[selected_lang]

    st.session_state.custom_counseling = st.text_area(
        "Additional Pharmacist Counseling Note (Linked to This Specific Prescription)",
        value=st.session_state.custom_counseling,
        height=80,
    )

    st.markdown("<hr style='border:none; border-top:1px solid #CBD5E1; margin:16px 0;'>", unsafe_allow_html=True)
    st.markdown(
        "<div style='font-weight:700; color:#0F2942; margin-bottom:4px;'>"
        "Step 4: Printable Hospital Dispensing Label &amp; Unique Prescription QR Code"
        "</div>",
        unsafe_allow_html=True,
    )

    today_str = date.today().strftime("%d/%m/%Y")
    qr_payload = (
        f"MEDEXPLAIN|{selected_rx_id}|{rx_record['mrn']}|{selected_med_key}|{selected_lang}|"
        f"{med_data['instructions']} | Note: {st.session_state.custom_counseling}"
    )
    encoded_qr = urllib.parse.quote(qr_payload)
    qr_img_url = f"https://api.qrserver.com/v1/create-qr-code/?size=160x160&ecc=M&data={encoded_qr}"

    is_rtl_label = selected_lang in RTL_LANGUAGES
    label_dir = "rtl" if is_rtl_label else "ltr"
    label_align = "right" if is_rtl_label else "left"
    hl_class = "rx-drug-highlight-rtl" if is_rtl_label else "rx-drug-highlight"
    barcode_svg = build_vertical_barcode_svg(selected_rx_id)
    cat_subtitle = med_data.get("category", "Hospital Outpatient Formulary · Prescription Only")

    label_html = (
        '<div class="printable-area">'
        '<div class="rx-label-shell">'
        # Left Column: Vertical Barcode
        f'<div class="rx-barcode-col">{barcode_svg}</div>'
        # Center Column: Core Prescription Block
        '<div class="rx-main-col">'
        '<div class="rx-patient-header">'
        '<div>'
        f'<div class="rx-patient-name">{rx_record["patient_name"]}</div>'
        f'<div class="rx-patient-sub">{rx_record["mrn"]} &nbsp;·&nbsp; OUTPATIENT PHARMACY DISPENSARY</div>'
        '</div>'
        f'<div class="rx-date-stamp">DATE: {today_str}</div>'
        '</div>'
        f'<div class="rx-drug-frame" style="direction:{label_dir}; text-align:{label_align};">'
        f'<div class="{hl_class}">{med_data["name"]}</div>'
        f'<div class="rx-drug-meta">{cat_subtitle}</div>'
        f'<div class="rx-sig-text">{med_data["instructions"]}</div>'
        '<div class="rx-sig-chips">'
        f'<span class="rx-sig-chip">{med_data["dose_label"]}: {med_data["dose"]}</span>'
        f'<span class="rx-sig-chip">{med_data["frequency_label"]}: {med_data["frequency"]}</span>'
        f'<span class="rx-sig-chip">{med_data["duration_label"]}: {med_data["duration"]}</span>'
        '</div>'
        '</div>'
        '<div class="rx-bottom-row">'
        '<div>'
        f'<div class="rx-id-badge">{selected_rx_id}</div>'
        '<div class="rx-meta-grid">'
        f'<div>QUANTITY<strong>{rx_record["qty"]}</strong></div>'
        f'<div>LANGUAGE<strong>{selected_lang}</strong></div>'
        '</div>'
        '</div>'
        '<div class="rx-pharmacy-brand">'
        '<div class="rx-pharmacy-brand-name">MedExplain</div>'
        '<div class="rx-pharmacy-brand-sub">Clinical Pharmacy</div>'
        '</div>'
        '</div>'
        '</div>'
        # Right Column: QR Code & Auxiliary Counseling Notes
        '<div class="rx-aux-col">'
        '<div>'
        '<div class="rx-aux-header">AUDIO &amp; VISUAL GUIDE</div>'
        '<div class="rx-aux-qr">'
        f'<img src="{qr_img_url}" alt="Prescription QR Code" />'
        '<div class="rx-aux-qr-cap">Scan with phone camera</div>'
        '</div>'
        '</div>'
        '<hr class="rx-aux-divider"/>'
        f'<div style="direction:{label_dir}; text-align:{label_align};">'
        f'<div class="rx-aux-block-title">{ui_lang["counseling_label"]}</div>'
        f'<div class="rx-aux-text">{st.session_state.custom_counseling}</div>'
        '</div>'
        '<hr class="rx-aux-divider"/>'
        f'<div class="rx-aux-caution" style="direction:{label_dir}; text-align:{label_align};">'
        f'{ui_lang["caution_text"]}'
        '</div>'
        '</div>'
        '</div>'
        '</div>'
    )

    st.markdown(label_html, unsafe_allow_html=True)

    act1, act2 = st.columns(2)
    with act1:
        components.html(
            """
            <button onclick="try{window.parent.print();}catch(e){window.print();}" style="
                width: 100%;
                padding: 10px 16px;
                background-color: #0F2942;
                color: #FFFFFF;
                border: none;
                border-radius: 8px;
                font-size: 14px;
                font-weight: 700;
                cursor: pointer;
                font-family: -apple-system, BlinkMacSystemFont, sans-serif;
            ">Print Dispensing Label</button>
            """,
            height=48,
        )
    with act2:
        if st.button("Simulate Patient QR Scan → Open Patient Page", type="primary", use_container_width=True):
            st.session_state.active_rx_id = selected_rx_id
            st.session_state.active_med_key = selected_med_key
            st.session_state.active_lang = selected_lang
            st.session_state.view_mode = "patient"
            st.rerun()

# ==============================================================================
# Section: View 2 — Prescription QR / Barcode Scanner Module
# Developed by: Waad Alwagdani, PharmD (waadnalwagdani@gmail.com)
# ==============================================================================

elif st.session_state.view_mode == "scanner":
    st.markdown('<span class="badge-tag">BARCODE &amp; PRESCRIPTION QR SCANNER</span>', unsafe_allow_html=True)
    st.markdown(
        '<div class="clinical-card">'
        "<strong>Scan Medication Sticker QR / Barcode</strong><br>"
        "Use the device camera, upload a dispensing label photo, or select a prescription QR code below to open the patient's personalized instructions."
        "</div>",
        unsafe_allow_html=True,
    )

    scan_tab1, scan_tab2 = st.tabs(["Quick QR / Barcode Lookup", "Camera / Label Photo"])

    with scan_tab1:
        scanned_code = st.selectbox(
            "Detected Prescription QR / Barcode ID",
            list(HOSPITAL_PRESCRIPTIONS.keys()),
            index=list(HOSPITAL_PRESCRIPTIONS.keys()).index(st.session_state.active_rx_id),
            format_func=lambda x: f"{x}  |  {HOSPITAL_PRESCRIPTIONS[x]['med_key']}  |  {HOSPITAL_PRESCRIPTIONS[x]['patient_name']}",
        )
        if st.button("Decode QR & Open Patient Instructions", type="primary", use_container_width=True):
            st.session_state.active_rx_id = scanned_code
            st.session_state.active_med_key = HOSPITAL_PRESCRIPTIONS[scanned_code]["med_key"]
            nat = HOSPITAL_PRESCRIPTIONS[scanned_code]["nationality"]
            st.session_state.active_lang = NATIONALITY_TO_SUGGESTED_LANG.get(nat, "English")
            st.session_state.custom_counseling = HOSPITAL_PRESCRIPTIONS[scanned_code]["default_note"][
                st.session_state.active_lang
            ]
            st.session_state.last_rx_synced = scanned_code
            st.session_state.last_lang_synced = st.session_state.active_lang
            st.session_state.view_mode = "patient"
            st.rerun()

    with scan_tab2:
        cam_photo = st.camera_input("Point camera at dispensing sticker QR code")
        uploaded_label = st.file_uploader("Or upload medication label image", type=["png", "jpg", "jpeg"])
        if cam_photo or uploaded_label:
            st.markdown(
                f'<div class="success-box">Label captured — linked to active prescription {st.session_state.active_rx_id}.</div>',
                unsafe_allow_html=True,
            )
            if st.button("Open Decoded Instructions", type="primary", use_container_width=True):
                st.session_state.view_mode = "patient"
                st.rerun()

# ==============================================================================
# Section: View 3 — Patient Mobile Web Page (Direct Languages + Visual + Audio)
# Direct Language Layout Concept: Walaa Alasous, PharmD (Alasouswalaa@gmail.com)
# Interactive UI & Audio Module: Waad Alwagdani, PharmD (waadnalwagdani@gmail.com)
# ==============================================================================

elif st.session_state.view_mode == "patient":
    st.markdown(
        "<div style='font-size:0.88rem; font-weight:700; color:#0F2942; margin-bottom:8px;'>"
        "Select Language / اختر اللغة / زبان منتخب کریں"
        "</div>",
        unsafe_allow_html=True,
    )
    l_cols = st.columns(len(LANGUAGES))
    for i, lang_option in enumerate(LANGUAGES):
        with l_cols[i]:
            is_active = st.session_state.active_lang == lang_option
            if st.button(
                lang_option,
                key=f"pat_lang_{lang_option}",
                type="primary" if is_active else "secondary",
                use_container_width=True,
            ):
                st.session_state.active_lang = lang_option
                rx_rec = HOSPITAL_PRESCRIPTIONS[st.session_state.active_rx_id]
                st.session_state.custom_counseling = rx_rec["default_note"][lang_option]
                st.session_state.last_lang_synced = lang_option
                st.rerun()

    rx_id = st.session_state.active_rx_id
    rx_record = HOSPITAL_PRESCRIPTIONS[rx_id]
    lang = st.session_state.active_lang
    ui = PATIENT_UI[lang]
    med_data = MEDICATIONS[st.session_state.active_med_key][lang]

    is_rtl = lang in RTL_LANGUAGES
    dir_attr = "rtl" if is_rtl else "ltr"
    align_attr = "right" if is_rtl else "left"
    note_class = "counseling-highlight-rtl" if is_rtl else "counseling-highlight"

    category_html = ""
    if med_data.get("category"):
        category_html = (
            f"<div style='font-size:0.9rem; color:#0D7377; font-weight:700; margin-bottom:8px;'>"
            f"{med_data.get('category_label', '')}: {med_data['category']}"
            f"</div>"
        )

    st.markdown(
        (
        f'<div class="patient-shell" style="direction:{dir_attr}; text-align:{align_attr};">'
        f'<div style="font-size:0.8rem; font-weight:700; color:#0D7377; margin-bottom:4px;">{ui["rx_label"]}: {rx_id} &nbsp;|&nbsp; {ui["patient_label"]}: {rx_record["patient_name"]}</div>'
        f'<h2 style="margin:0 0 4px 0; color:#0F2942; font-size:1.48rem;">{med_data["name"]}</h2>'
        f'{category_html}'
        f'<div style="font-size:0.9rem; color:#475569; margin-bottom:12px;">{ui["subtitle"]}</div>'
        '<div class="info-grid">'
        f'<div class="info-tile"><div class="info-tile-label">{med_data["dose_label"]}</div><div class="info-tile-value">{med_data["dose"]}</div></div>'
        f'<div class="info-tile"><div class="info-tile-label">{med_data["frequency_label"]}</div><div class="info-tile-value">{med_data["frequency"]}</div></div>'
        f'<div class="info-tile"><div class="info-tile-label">{med_data["duration_label"]}</div><div class="info-tile-value">{med_data["duration"]}</div></div>'
        '</div>'
        f'<div style="background:#F8FAFC; border:1px solid #CBD5E1; border-radius:8px; padding:14px; margin-top:10px;"><div style="font-weight:700; color:#0F2942; margin-bottom:6px;">{med_data["instructions_label"]}</div><div style="font-size:1.04rem; line-height:1.65; color:#0F172A;">{med_data["instructions"]}</div></div>'
        f'<div class="{note_class}"><div style="font-weight:700; margin-bottom:4px; color:#0F2942;">{ui["counseling_label"]}</div><div style="font-size:0.96rem; line-height:1.55; color:#1E293B;">{st.session_state.custom_counseling}</div></div>'
        '</div>'
    ),
        unsafe_allow_html=True,
    )

    spoken_payload = (
        f"{med_data['name']}. {med_data['instructions']} {st.session_state.custom_counseling}"
    )
    js_text = json.dumps(spoken_payload, ensure_ascii=False)
    js_locale = json.dumps(SPEECH_LOCALE[lang])
    listen_label = json.dumps(ui["listen_btn"], ensure_ascii=False)
    stop_label = json.dumps(ui["stop_btn"], ensure_ascii=False)

    components.html(
        f"""
        <div style="display:flex; gap:10px; margin-top:8px; font-family:-apple-system, BlinkMacSystemFont, sans-serif;">
            <button id="playBtn" onclick="playMedAudio()" style="
                flex: 2;
                padding: 12px 16px;
                background-color: #0D7377;
                color: #FFFFFF;
                border: none;
                border-radius: 8px;
                font-size: 15px;
                font-weight: 700;
                cursor: pointer;
            "></button>
            <button id="stopBtn" onclick="stopMedAudio()" style="
                flex: 1;
                padding: 12px 16px;
                background-color: #E2E8F0;
                color: #0F2942;
                border: 1px solid #94A3B8;
                border-radius: 8px;
                font-size: 14px;
                font-weight: 700;
                cursor: pointer;
            "></button>
        </div>
        <script>
            document.getElementById('playBtn').textContent = {listen_label};
            document.getElementById('stopBtn').textContent = {stop_label};

            function playMedAudio() {{
                if (!('speechSynthesis' in window)) {{
                    alert('Browser speech synthesis is not supported.');
                    return;
                }}
                window.speechSynthesis.cancel();
                const utterance = new SpeechSynthesisUtterance({js_text});
                utterance.lang = {js_locale};
                utterance.rate = 0.92;
                window.speechSynthesis.speak(utterance);
            }}

            function stopMedAudio() {{
                if ('speechSynthesis' in window) {{
                    window.speechSynthesis.cancel();
                }}
            }}
        </script>
        """,
        height=64,
    )

    st.markdown(f'<div class="disclaimer-box">{ui["disclaimer"]}</div>', unsafe_allow_html=True)

# ==============================================================================
# Section: Intellectual Property Attribution & LinkedIn Footer
# Contributors: Waad Alwagdani, PharmD (waadnalwagdani@gmail.com)
#               & Walaa Alasous, PharmD (Alasouswalaa@gmail.com)
# ==============================================================================

st.markdown(
    """
    <div class="attribution-footer no-print">
        <strong>MedExplain Prototype</strong> · © 2026 Joint Intellectual Property<br>
        <a href="https://www.linkedin.com/in/waad-alwagdani/" target="_blank" rel="noopener noreferrer">Waad Alwagdani, PharmD (وعد الوقداني)</a>
        (waadnalwagdani@gmail.com) &nbsp;|&nbsp;
        <a href="https://www.linkedin.com/in/walaa-alasous-pharmd-ولاء-العسعوس-67748b372/" target="_blank" rel="noopener noreferrer">Walaa Alasous, PharmD (ولاء العسعوس)</a>
        (Alasouswalaa@gmail.com)
    </div>
    """,
    unsafe_allow_html=True,
)