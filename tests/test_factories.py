import unittest

from src.recipe_tool.factories import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline
)


class TestFactories(unittest.TestCase):

    def test_slicer(self):
        slicer = create_slicer(5)
        result = slicer(["chicken", "potato"])
        self.assertEqual(
            result,
            ["chicken_sliced_5mm", "potato_sliced_5mm"]
        )

    def test_marinator(self):
        marinator = create_marinator("soy_sauce")
        result = marinator(["chicken", "potato"])
        self.assertEqual(
            result,
            ["chicken_in_soy_sauce", "potato_in_soy_sauce"]
        )

    def test_heater(self):
        heater = create_heater(180)
        result = heater(["chicken", "potato"])
        self.assertEqual(
            result,
            ["chicken_heated_180C", "potato_heated_180C"]
        )

    def test_pipeline(self):
        slicer = create_slicer(5)
        heater = create_heater(180)

        pipeline = create_pipeline([slicer, heater])
        result = pipeline(["chicken"])

        self.assertEqual(
            result,
            ["chicken_sliced_5mm_heated_180C"]
        )


if __name__ == "__main__":
    unittest.main()