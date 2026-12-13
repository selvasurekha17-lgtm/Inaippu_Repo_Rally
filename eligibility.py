"""
Deterministic Python rule-based eligibility engine for INAIPPU.

Evaluates citizen profiles against scheme eligibility conditions, exclusion conditions,
and required information. Categorizes each scheme into:
  1. potentially_eligible  - All known conditions satisfied, no exclusions triggered, no missing info
  2. more_info_required    - No known condition failed or excluded, but some required info is missing
  3. not_met               - At least one eligibility condition failed OR an exclusion was triggered

Never guarantees eligibility, approval, or payment.
"""

FIELD_LABELS = {
    "age": {
        "en": "Age",
        "ta": "வயது",
        "hi": "आयु",
    },
    "state": {
        "en": "State of residence",
        "ta": "வசிக்கும் மாநிலம்",
        "hi": "निवास राज्य",
    },
    "occupation": {
        "en": "Occupation / Category",
        "ta": "தொழில் / பிரிவு",
        "hi": "व्यवसाय / श्रेणी",
    },
    "gender": {
        "en": "Gender",
        "ta": "பாலினம்",
        "hi": "लिंग",
    },
    "owns_cultivable_land": {
        "en": "Whether your family owns cultivable agricultural land",
        "ta": "உங்கள் குடும்பத்திற்கு சாகுபடி விவசாய நிலம் உள்ளதா",
        "hi": "क्या आपके परिवार के पास कृषि योग्य भूमि है",
    },
    "is_income_tax_payer": {
        "en": "Whether any family member is an income tax payer",
        "ta": "குடும்பத்தில் யாரேனும் வருமான வரி செலுத்துகிறார்களா",
        "hi": "क्या परिवार का कोई सदस्य आयकर दाता है",
    },
    "is_govt_employee": {
        "en": "Whether any family member is a regular government/PSU employee or pensioner",
        "ta": "குடும்பத்தில் யாரேனும் அரசு/பொதுத்துறை ஊழியர் அல்லது ஓய்வூதியதாரரா",
        "hi": "क्या परिवार का कोई सदस्य नियमित सरकारी/पीएसयू कर्मचारी या पेंशनभोगी है",
    },
    "annual_family_income": {
        "en": "Approximate annual family income",
        "ta": "குடும்பத்தின் ஆண்டு வருமானம்",
        "hi": "अनुमानित वार्षिक पारिवारिक आय",
    },
    "is_street_vendor": {
        "en": "Whether you work as an urban street vendor / hawker",
        "ta": "நீங்கள் நகர்ப்புற சாலையோர வியாபாரியா",
        "hi": "क्या आप शहरी स्ट्रीट वेंडर / फेरीवाले के रूप में काम करते हैं",
    },
    "studied_tn_govt_school": {
        "en": "Whether you studied Class 6–12 in a Tamil Nadu Govt or Govt-aided school",
        "ta": "6 முதல் 12-ஆம் வகுப்பு வரை தமிழ்நாடு அரசு/உதவி பெறும் பள்ளியில் படித்தீர்களா",
        "hi": "क्या आपने तमिलनाडु के सरकारी/सहायता प्राप्त स्कूल में कक्षा 6-12 तक पढ़ाई की है",
    },
    "enrolled_higher_education": {
        "en": "Whether currently enrolled in school, college, diploma, or ITI",
        "ta": "தற்போது பள்ளி, கல்லூரி, டிப்ளமோ அல்லது ITI-ல் பயில்கிறீர்களா",
        "hi": "क्या वर्तमान में स्कूल, कॉलेज, डिप्लोमा या आईटीआई में नामांकित हैं",
    },
}


def _is_missing(value):
    return value is None or value == "" or value == "unknown"


def _evaluate_condition(cond, profile):
    """
    Evaluate a single condition against the citizen profile.
    Returns True (satisfied), False (not satisfied), or None (unknown/missing).
    """
    field = cond["field"]
    op = cond["op"]
    expected = cond["value"]
    actual = profile.get(field)

    if _is_missing(actual):
        return None

    if op == "eq":
        return actual == expected
    if op == "neq":
        return actual != expected
    if op == "in":
        return actual in expected
    if op == "gte":
        try:
            return float(actual) >= float(expected)
        except (TypeError, ValueError):
            return None
    if op == "lte":
        try:
            return float(actual) <= float(expected)
        except (TypeError, ValueError):
            return None

    return None


def _get_localized_text(text_dict, lang="en"):
    if isinstance(text_dict, dict):
        return text_dict.get(lang) or text_dict.get("en", "")
    return str(text_dict)


def evaluate_scheme(scheme, profile, lang="en"):
    """
    Evaluate a single scheme for a citizen profile.

    Returns a structured dict containing:
      - scheme: the scheme payload
      - status: 'potentially_eligible' | 'more_info_required' | 'not_met'
      - satisfied_conditions: list of human-readable strings
      - failed_conditions: list of human-readable strings
      - excluded_conditions: list of human-readable strings
      - missing_fields: list of field keys
      - missing_info_labels: list of human-readable questions/labels
      - summary_reason: concise explanation of why the scheme was placed in this status
    """
    satisfied = []
    failed = []
    excluded = []
    missing_fields = []

    # 1. Evaluate eligibility conditions
    for cond in scheme.get("eligibility_conditions", []):
        result = _evaluate_condition(cond, profile)
        label = _get_localized_text(cond["label"], lang)
        if result is True:
            satisfied.append(label)
        elif result is False:
            failed.append(label)
        else:
            if cond["field"] not in missing_fields:
                missing_fields.append(cond["field"])

    # 2. Evaluate exclusion conditions
    for cond in scheme.get("exclusion_conditions", []):
        result = _evaluate_condition(cond, profile)
        label = _get_localized_text(cond["label"], lang)
        if result is True:
            excluded.append(label)
        elif result is None:
            if cond["field"] not in missing_fields:
                missing_fields.append(cond["field"])

    # 3. Determine final status
    if failed or excluded:
        status = "not_met"
    elif missing_fields:
        status = "more_info_required"
    else:
        status = "potentially_eligible"

    missing_info_labels = [
        _get_localized_text(FIELD_LABELS.get(f, {"en": f}), lang)
        for f in missing_fields
    ]

    summary_reason = _build_summary_reason(
        status, satisfied, failed, excluded, missing_info_labels, lang
    )

    return {
        "scheme": scheme,
        "status": status,
        "satisfied_conditions": satisfied,
        "failed_conditions": failed,
        "excluded_conditions": excluded,
        "missing_fields": missing_fields,
        "missing_info_labels": missing_info_labels,
        "summary_reason": summary_reason,
    }


def _build_summary_reason(status, satisfied, failed, excluded, missing_labels, lang):
    if lang == "ta":
        if status == "potentially_eligible":
            return f"சரிபார்க்கப்பட்ட {len(satisfied)} நிபந்தனைகளும் பொருந்துகின்றன; எந்த விலக்கும் கண்டறியப்படவில்லை."
        if status == "more_info_required":
            return f"தகுதியை உறுதிப்படுத்த மேலும் {len(missing_labels)} தகவல்(கள்) தேவை."
        if excluded:
            return "திட்ட விலக்கு நிபந்தனை பொருந்துவதால் தகுதி இல்லை."
        return "கட்டாயத் தகுதி நிபந்தனை(கள்) பூர்த்தி செய்யப்படவில்லை."

    if lang == "hi":
        if status == "potentially_eligible":
            return f"सभी {len(satisfied)} जांची गई शर्तें पूरी होती हैं और कोई अपवाद लागू नहीं है।"
        if status == "more_info_required":
            return f"पात्रता की जांच के लिए {len(missing_labels)} अतिरिक्त जानकारी आवश्यक है।"
        if excluded:
            return "योजना के अपवाद नियम के कारण अपात्र।"
        return "आवश्यक पात्रता शर्तें पूरी नहीं हुई हैं।"

    # Default English
    if status == "potentially_eligible":
        return f"All {len(satisfied)} checked eligibility condition(s) are satisfied with no exclusions triggered."
    if status == "more_info_required":
        return f"{len(missing_labels)} additional detail(s) needed to complete eligibility check."
    if excluded:
        return "An official exclusion rule applies based on the details provided."
    return "One or more required eligibility conditions are not met."


def evaluate_all_schemes(schemes, profile, lang="en"):
    """
    Evaluate a list of schemes and group them into the three required categories.
    """
    grouped = {
        "potentially_eligible": [],
        "more_info_required": [],
        "not_met": [],
    }

    for scheme in schemes:
        evaluation = evaluate_scheme(scheme, profile, lang=lang)
        grouped[evaluation["status"]].append(evaluation)

    return grouped
