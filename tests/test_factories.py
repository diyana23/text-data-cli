import unittest
from src.text_data_cli.factories import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
    create_pipeline,
)


class TestFactories(unittest.TestCase):
    def test_replacer(self):
        f = create_replacer("плохой", "хороший")
        self.assertEqual(f("это плохой текст"), "это хороший текст")

    def test_prefix_adder(self):
        f = create_prefix_adder("* ")
        self.assertEqual(f("Первая\nВторая"), "* Первая\n* Вторая")

    def test_word_filter(self):
        f = create_word_filter(5)
        self.assertEqual(f("это плохой текст"), "плохой текст")

    def test_pipeline(self):
        f = create_pipeline([create_replacer("a", "b"), create_prefix_adder("- ")])
        self.assertEqual(f("a"), "- b")


if __name__ == "__main__":
    unittest.main()