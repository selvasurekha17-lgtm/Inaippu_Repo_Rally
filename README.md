# INAIPPU (இணைப்பு)
**Connecting Every Citizen to Every Opportunity.**

INAIPPU is a multilingual, privacy-first government welfare scheme discovery platform built with Python Flask, SQLite, HTML, CSS, and vanilla JavaScript. It helps Indian citizens discover relevant Central and State schemes, understand eligibility rules transparently, prepare documents, and reach verified official government portals.

## Key Features
- **Multilingual UI:** Full interface and scheme translations in **English**, **Tamil (தமிழ்)**, and **Hindi (हिन्दी)**.
- **Privacy-First Guest Flow:** No login, Aadhaar numbers, bank details, or passwords requested.
- **Scope & State Selection:** Filter by Central Government, State Government (including Tamil Nadu), or All schemes.
- **Deterministic Rule-Based Eligibility Engine:** Evaluates eligibility conditions, exclusion rules, and missing information, categorizing results into:
  1. *Potentially Eligible*
  2. *More Information Required*
  3. *Known Conditions Not Met*
- **Transparent Explanations:** Shows why each scheme matched, which conditions are satisfied, and what details are missing—without ever guaranteeing eligibility, approval, or payment.
- **Accessible Design & Voice Support:** High-contrast civic-tech UI, large readable typography, mobile-responsive layout, and optional browser Text-to-Speech on scheme detail pages.

## Project Structure
```
d:\Inaippu\
├── app.py                  # Flask application, routes, session & error handlers
├── database.py             # SQLite initialization & scheme query helpers
├── eligibility.py          # Deterministic rule-based eligibility engine
├── scheme_data.py          # Verified Central & Tamil Nadu scheme dataset
├── translations.py         # English, Tamil, and Hindi UI translations
├── requirements.txt        # Python dependencies
├── templates/              # Jinja2 HTML templates
├── static/
│   ├── css/style.css       # Civic-tech responsive stylesheet
│   └── js/main.js          # Conditional questions, filters, demo fill, TTS
└── tests/
    └── test_eligibility.py # Unit & end-to-end Flask tests
```

## Setup and Run Locally

1. **Install dependencies** (Python 3.10+ recommended):
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python app.py
   ```
   Open your browser to `http://127.0.0.1:5000`.

3. **Run tests:**
   ```bash
   python tests/test_eligibility.py -v
   ```

## Disclaimer
INAIPPU provides informational guidance based on official scheme rules and does not guarantee eligibility, approval, or payment. Always verify final details and submit applications on official `.gov.in` portals.
