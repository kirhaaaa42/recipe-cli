class Recipe:
    """Класс для хранения рецепта."""

    def __init__(self, ingredients):
        self._ingredients = ingredients
        self._history = []

    def __call__(self, operation):
        self._ingredients = operation(self._ingredients)
        self._history.append(operation.__name__)
        return self

    def __len__(self):
        return len(self._ingredients)

    def __str__(self):
        return "Ингредиенты рецепта: " + ", ".join(self._ingredients[:3])

    def history(self):
        return self._history