import unittest
from analytics.analyser import CountryAnalyser

class TestCountryAnalyser(unittest.TestCase):
    def setUp(self):
        self.sample = [
            {"country": "USA", "GPA": "3.8"},
            {"country": "India", "GPA": "3.5"},
            {"country": "USA", "GPA": "3.9"},
            {"country": "Canada", "GPA": "3.1"},
            {"country": "India", "GPA": "3.2"}
        ]

    def test_result_is_not_empty(self):
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        self.assertNotEqual(analyser.result, {})

    def test_total_students(self):
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        self.assertEqual(analyser.result["total_students"], 5)

    def test_result_has_required_keys(self):
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        keys = ["total_students", "total_countries", "top_3", "all_countries"]
        for key in keys:
            self.assertIn(key, analyser.result)

    def test_analyse_twice(self):
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        result1 = analyser.result.copy()
        analyser.analyse()
        self.assertEqual(analyser.result, result1)

if __name__ == '__main__':
    unittest.main()