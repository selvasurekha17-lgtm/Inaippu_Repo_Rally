"""
Unit and integration tests for INAIPPU eligibility engine and Flask routes.
Compatible with both `python -m unittest` and `pytest`.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app
from database import get_scheme_by_id
from eligibility import evaluate_all_schemes, evaluate_scheme
from scheme_data import SCHEMES


class TestEligibilityEngine(unittest.TestCase):
    def test_pm_kisan_potentially_eligible(self):
        scheme = get_scheme_by_id("pm-kisan")
        profile = {
            "age": 42,
            "state": "Tamil Nadu",
            "occupation": "farmer",
            "owns_cultivable_land": "yes",
            "is_income_tax_payer": "no",
            "is_govt_employee": "no",
        }
        res = evaluate_scheme(scheme, profile, lang="en")
        self.assertEqual(res["status"], "potentially_eligible")
        self.assertEqual(len(res["satisfied_conditions"]), 3)
        self.assertEqual(res["missing_fields"], [])
        self.assertEqual(res["excluded_conditions"], [])

    def test_pm_kisan_more_info_required(self):
        scheme = get_scheme_by_id("pm-kisan")
        profile = {
            "age": 42,
            "state": "Tamil Nadu",
            "occupation": "farmer",
            "owns_cultivable_land": "unknown",
            "is_income_tax_payer": "no",
            "is_govt_employee": "no",
        }
        res = evaluate_scheme(scheme, profile, lang="en")
        self.assertEqual(res["status"], "more_info_required")
        self.assertIn("owns_cultivable_land", res["missing_fields"])

    def test_pm_kisan_excluded_tax_payer(self):
        scheme = get_scheme_by_id("pm-kisan")
        profile = {
            "age": 42,
            "state": "Tamil Nadu",
            "occupation": "farmer",
            "owns_cultivable_land": "yes",
            "is_income_tax_payer": "yes",
            "is_govt_employee": "no",
        }
        res = evaluate_scheme(scheme, profile, lang="en")
        self.assertEqual(res["status"], "not_met")
        self.assertEqual(len(res["excluded_conditions"]), 1)

    def test_senior_citizen_pmjay_eligible(self):
        scheme = get_scheme_by_id("ab-pmjay")
        profile = {"age": 72, "state": "Tamil Nadu", "occupation": "senior_citizen"}
        res = evaluate_scheme(scheme, profile, lang="en")
        self.assertEqual(res["status"], "potentially_eligible")

    def test_pudhumai_penn_tamil_nadu_student(self):
        scheme = get_scheme_by_id("tn-pudhumai-penn")
        profile = {
            "age": 19,
            "state": "Tamil Nadu",
            "occupation": "student",
            "gender": "female",
            "studied_tn_govt_school": "yes",
            "enrolled_higher_education": "yes",
        }
        res = evaluate_scheme(scheme, profile, lang="ta")
        self.assertEqual(res["status"], "potentially_eligible")
        self.assertEqual(len(res["satisfied_conditions"]), 4)

    def test_evaluate_all_schemes_grouping(self):
        profile = {
            "age": 45,
            "state": "Tamil Nadu",
            "occupation": "farmer",
            "owns_cultivable_land": "yes",
            "is_income_tax_payer": "no",
            "is_govt_employee": "no",
        }
        grouped = evaluate_all_schemes(SCHEMES, profile, lang="en")
        self.assertEqual(len(grouped["potentially_eligible"]), 1)
        self.assertEqual(grouped["potentially_eligible"][0]["scheme"]["id"], "pm-kisan")


class TestFlaskUserJourney(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_full_journey_and_languages(self):
        # 1. Welcome page
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)
        self.assertIn(b"INAIPPU", resp.data)

        # 2. Switch language to Tamil and Hindi
        resp = self.client.get("/set-language/ta?next=/", follow_redirects=True)
        self.assertEqual(resp.status_code, 200)
        self.assertIn("விருந்தினராகத் தொடரவும்".encode("utf-8"), resp.data)

        resp = self.client.get("/set-language/hi?next=/", follow_redirects=True)
        self.assertEqual(resp.status_code, 200)
        self.assertIn("अतिथि के रूप में आगे बढ़ें".encode("utf-8"), resp.data)

        # Switch back to English
        self.client.get("/set-language/en?next=/", follow_redirects=True)

        # 3. Scope selection
        resp = self.client.post(
            "/select", data={"level": "all", "state": "Tamil Nadu"}, follow_redirects=True
        )
        self.assertEqual(resp.status_code, 200)

        # 4. Invalid age validation on profile
        resp = self.client.post(
            "/profile", data={"age": "999", "state": "Tamil Nadu", "occupation": "farmer"}
        )
        self.assertEqual(resp.status_code, 200)
        self.assertIn(b"valid age", resp.data)

        # 5. Valid profile submission -> results
        resp = self.client.post(
            "/profile",
            data={
                "age": "45",
                "state": "Tamil Nadu",
                "occupation": "farmer",
                "owns_cultivable_land": "yes",
                "is_income_tax_payer": "no",
                "is_govt_employee": "no",
            },
            follow_redirects=True,
        )
        self.assertEqual(resp.status_code, 200)
        self.assertIn(b"PM-KISAN", resp.data)
        self.assertIn(b"Potentially Eligible", resp.data)

        # 6. Scheme detail page
        resp = self.client.get("/scheme/pm-kisan")
        self.assertEqual(resp.status_code, 200)
        self.assertIn(b"https://pmkisan.gov.in", resp.data)

        # 7. 404 handling
        resp = self.client.get("/scheme/does-not-exist")
        self.assertEqual(resp.status_code, 404)


if __name__ == "__main__":
    unittest.main()
