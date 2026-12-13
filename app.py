"""
INAIPPU (இணைப்பு) — Multilingual Government Scheme Discovery Platform
Main Flask Application.
"""

import mimetypes
import os
from flask import (
    Flask,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

# Ensure Windows serves CSS and JS with strict browser-compatible MIME types
mimetypes.add_type("text/css", ".css")
mimetypes.add_type("application/javascript", ".js")

from database import get_scheme_by_id, get_schemes, init_db
from eligibility import evaluate_all_schemes, evaluate_scheme
from translations import (
    OCCUPATIONS,
    STATES_LIST,
    SUPPORTED_LANGUAGES,
    get_translations,
)

app = Flask(
    __name__,
    static_folder="static",
    static_url_path="/static",
    template_folder="templates",
)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0
app.secret_key = os.environ.get("INAIPPU_SECRET_KEY", "inaippu-civic-tech-dev-key")

# Initialize SQLite database on startup
init_db()


def get_current_lang():
    lang = session.get("lang", "en")
    return lang if lang in SUPPORTED_LANGUAGES else "en"


def localized(value, lang=None):
    """Extract localized string/list from a dict keyed by language code."""
    active_lang = lang or get_current_lang()
    if isinstance(value, dict):
        return value.get(active_lang) or value.get("en", "")
    return value


@app.context_processor
def inject_globals():
    lang = get_current_lang()
    return {
        "lang": lang,
        "t": get_translations(lang),
        "languages": SUPPORTED_LANGUAGES,
        "states_list": STATES_LIST,
        "occupations": OCCUPATIONS,
        "loc": lambda val: localized(val, lang),
    }


@app.route("/set-language/<lang_code>")
def set_language(lang_code):
    if lang_code in SUPPORTED_LANGUAGES:
        session["lang"] = lang_code
    next_url = request.args.get("next") or request.referrer or url_for("index")
    # Prevent open redirect by allowing only local relative paths
    if not next_url.startswith("/"):
        next_url = url_for("index")
    return redirect(next_url)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/select", methods=["GET", "POST"])
def select_scope():
    if request.method == "POST":
        level = request.form.get("level", "all")
        if level not in ("central", "state", "all"):
            level = "all"
        selected_state = request.form.get("state", "Tamil Nadu")
        if level == "central":
            selected_state = "All"
        elif selected_state not in STATES_LIST:
            selected_state = "Tamil Nadu"

        session["scheme_level"] = level
        session["selected_state"] = selected_state
        return redirect(url_for("profile"))

    return render_template(
        "select.html",
        current_level=session.get("scheme_level", "all"),
        current_state=session.get("selected_state", "Tamil Nadu"),
    )


@app.route("/profile", methods=["GET", "POST"])
def profile():
    lang = get_current_lang()
    t = get_translations(lang)
    current_level = session.get("scheme_level", "all")
    default_state = session.get("selected_state", "Tamil Nadu")
    if default_state == "All":
        default_state = "Tamil Nadu"

    saved_profile = session.get("profile", {})
    error = None

    if request.method == "POST":
        raw_age = request.form.get("age", "").strip()
        try:
            age = int(raw_age)
            if age < 1 or age > 120:
                raise ValueError("Age out of range")
        except ValueError:
            error = t["err_invalid_age"]
            return render_template(
                "profile.html",
                error=error,
                profile=request.form,
                current_level=current_level,
                default_state=default_state,
            )

        state = request.form.get("state", default_state)
        occupation = request.form.get("occupation", "other")
        gender = request.form.get("gender", "unknown")

        # If user chose 'woman' as primary category and left gender blank, infer female
        if occupation == "woman" and (not gender or gender == "unknown"):
            gender = "female"

        citizen_profile = {
            "age": age,
            "state": state,
            "occupation": occupation,
            "gender": gender,
            "owns_cultivable_land": request.form.get("owns_cultivable_land", "unknown"),
            "is_income_tax_payer": request.form.get("is_income_tax_payer", "unknown"),
            "is_govt_employee": request.form.get("is_govt_employee", "unknown"),
            "annual_family_income": request.form.get("annual_family_income", "unknown"),
            "is_street_vendor": request.form.get("is_street_vendor", "unknown"),
            "studied_tn_govt_school": request.form.get("studied_tn_govt_school", "unknown"),
            "enrolled_higher_education": request.form.get("enrolled_higher_education", "unknown"),
        }

        session["profile"] = citizen_profile
        # Also keep selected_state aligned with citizen's state if not central-only
        if current_level != "central":
            session["selected_state"] = state

        return redirect(url_for("results"))

    return render_template(
        "profile.html",
        error=error,
        profile=saved_profile,
        current_level=current_level,
        default_state=default_state,
    )


@app.route("/results")
def results():
    lang = get_current_lang()
    citizen_profile = session.get("profile")
    if not citizen_profile:
        return redirect(url_for("profile"))

    level = session.get("scheme_level", "all")
    state = session.get("selected_state", citizen_profile.get("state", "Tamil Nadu"))

    schemes = get_schemes(level=level, state=state)
    grouped = evaluate_all_schemes(schemes, citizen_profile, lang=lang)

    return render_template(
        "results.html",
        grouped=grouped,
        profile=citizen_profile,
        level=level,
        state=state,
    )


@app.route("/scheme/<scheme_id>")
def scheme_detail(scheme_id):
    lang = get_current_lang()
    scheme = get_scheme_by_id(scheme_id)
    if not scheme:
        return render_template("error.html", code=404), 404

    citizen_profile = session.get("profile")
    evaluation = (
        evaluate_scheme(scheme, citizen_profile, lang=lang)
        if citizen_profile
        else None
    )

    return render_template(
        "detail.html",
        scheme=scheme,
        evaluation=evaluation,
    )


@app.errorhandler(404)
def page_not_found(e):
    return render_template("error.html", code=404), 404


@app.errorhandler(500)
def internal_server_error(e):
    return render_template("error.html", code=500), 500


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
