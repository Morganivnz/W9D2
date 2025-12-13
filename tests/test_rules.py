import unittest
from src.rules import assess_diabetes_risk


class TestRules(unittest.TestCase):
    def test_high_risk_adult_a1c_6_5(self):
        result = assess_diabetes_risk(30, 6.5, "yes")
        self.assertEqual(result["label"], "high")

    def test_moderate_prediabetes_symptoms_yes(self):
        result = assess_diabetes_risk(16, 6.0, "Y")
        self.assertEqual(result["label"], "moderate")

    def test_default_missing_input(self):
        result = assess_diabetes_risk(None, 6.0, "yes")
        self.assertEqual(result["label"], "unknown")


if __name__ == "__main__":
    unittest.main()
