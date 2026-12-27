import unittest
from src.text_data_cli.analyzers import TextAnalyzer
from src.text_data_cli.factories import create_replacer


class TestAnalyzers(unittest.TestCase):
    def test_call_and_history(self):
        a = TextAnalyzer("плохой текст")
        a(create_replacer("плохой", "хороший"))
        self.assertEqual(len(a), len("хороший текст"))
        self.assertIn("replacer", a.history())


if __name__ == "__main__":
    unittest.main()