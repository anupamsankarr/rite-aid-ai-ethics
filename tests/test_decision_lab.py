import unittest
from exercises.decision_lab import SCENARIOS, response_for


class DecisionLabTests(unittest.TestCase):
    def test_scenarios_have_prompts(self):
        self.assertEqual(len(SCENARIOS), 3)
        for scenario in SCENARIOS:
            self.assertTrue(scenario.title and scenario.prompt and scenario.question)

    def test_valid_responses(self):
        for choice in ("1", "2", "3"):
            self.assertIsNotNone(response_for(choice))

    def test_invalid_response(self):
        self.assertIsNone(response_for("invalid"))


if __name__ == "__main__":
    unittest.main()
