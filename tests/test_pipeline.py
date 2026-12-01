import unittest

from src.recipe_tool.pipeline import CookingPipeline
from src.recipe_tool.factories import create_slicer, create_heater


class TestCookingPipeline(unittest.TestCase):

    def setUp(self):
        slicer = create_slicer(5)
        heater = create_heater(180)
        self.pipeline = CookingPipeline([slicer, heater])

    def test_process(self):
        result = self.pipeline.process(["chicken"])

        self.assertEqual(
            result,
            ["chicken_sliced_5mm_heated_180C"]
        )

    def test_len(self):
        self.assertEqual(len(self.pipeline), 2)

    def test_iter(self):
        operations = list(self.pipeline)

        self.assertEqual(len(operations), 2)
        self.assertEqual(operations[0].__name__, "slicer")
        self.assertEqual(operations[1].__name__, "heater")


if __name__ == "__main__":
    unittest.main()