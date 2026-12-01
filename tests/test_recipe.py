import unittest

from src.recipe_tool.analyzers import Recipe
from src.recipe_tool.factories import create_slicer


class TestRecipe(unittest.TestCase):

    def setUp(self):
        self.recipe = Recipe(["chicken", "potato", "carrot", "onion"])

    def test_len(self):
        self.assertEqual(len(self.recipe), 4)

    def test_str(self):
        self.assertEqual(
            str(self.recipe),
            "Ингредиенты рецепта: chicken, potato, carrot"
        )

    def test_call(self):
        slicer = create_slicer(5)

        self.recipe(slicer)

        self.assertEqual(
            self.recipe._ingredients,
            [
                "chicken_sliced_5mm",
                "potato_sliced_5mm",
                "carrot_sliced_5mm",
                "onion_sliced_5mm"
            ]
        )

    def test_history(self):
        slicer = create_slicer(5)

        self.recipe(slicer)

        self.assertEqual(
            self.recipe.history(),
            ["slicer"]
        )


if __name__ == "__main__":
    unittest.main()