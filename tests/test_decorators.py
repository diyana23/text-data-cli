import unittest
from src.text_data_cli.decorators import count_calls, retry


class TestDecorators(unittest.TestCase):
    def test_count_calls(self):
        @count_calls
        def f():
            return 42
        f()
        f()
        self.assertEqual(f.call_count, 2)

    def test_retry_fails(self):
        @retry(times=2)
        def bad():
            raise ValueError("fail")
        with self.assertRaises(ValueError):
            bad()


if __name__ == "__main__":
    unittest.main()