import unittest
from src.text_data_cli.pipeline import TPR
from src.text_data_cli.factories import create_replacer


class TestPipeline(unittest.TestCase):
    def test_process(self):
        p = TPR([create_replacer("a", "b")])
        self.assertEqual(p.process("a"), "b")
        self.assertEqual(len(p), 1)


if __name__ == "__main__":
    unittest.main()