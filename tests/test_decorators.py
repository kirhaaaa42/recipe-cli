import unittest

from src.recipe_tool.decorators import log_calls, count_calls, retry


class TestDecorators(unittest.TestCase):

    def test_count_calls(self):
        @count_calls
        def example():
            return "OK"

        example()
        example()

        self.assertEqual(example.call_count, 2)

    def test_log_calls(self):
        @log_calls
        def example():
            return "Готово"

        result = example()

        self.assertEqual(result, "Готово")

    def test_retry(self):
        attempts = []

        @retry(times=3)
        def example():
            attempts.append(1)
            if len(attempts) < 3:
                raise ValueError("Ошибка")
            return "Успех"

        result = example()

        self.assertEqual(result, "Успех")
        self.assertEqual(len(attempts), 3)


if __name__ == "__main__":
    unittest.main()