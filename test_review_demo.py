import json
import unittest
from pathlib import Path
from review_demo import review

DATA = json.loads((Path(__file__).with_name("sample_experience.json")).read_text(encoding="utf-8"))
BY_ID = {row["sample_id"]: row["experience"] for row in DATA}


class EvidenceReviewTest(unittest.TestCase):
    def test_public(self):
        result = review(BY_ID["S01"])
        self.assertEqual(result["tracks"], {"public": [BY_ID["S01"][0]["evidence"]]})

    def test_private(self):
        self.assertEqual(set(review(BY_ID["S02"])["tracks"]), {"private"})

    def test_unspecified_development_requires_review(self):
        self.assertEqual(review(BY_ID["S03"])["status"], "needs_review")

    def test_maintenance_not_counted_as_development(self):
        self.assertFalse(review(BY_ID["S04"])["tracks"])

    def test_both_tracks(self):
        self.assertEqual(set(review(BY_ID["S05"])["tracks"]), {"public", "private"})

    def test_no_sales_evidence(self):
        self.assertEqual(review(BY_ID["S06"])["status"], "outside_demo")

    def test_missing_source_never_confirms(self):
        self.assertEqual(review(BY_ID["S07"])["status"], "needs_review")

    def test_keep_evidence_with_its_own_experience(self):
        self.assertFalse(review(BY_ID["S08"])["tracks"])
        mixed = review(BY_ID["S09"])
        self.assertEqual(set(mixed["tracks"]), {"private"})
        self.assertEqual(len(mixed["needs_review"]), 1)
