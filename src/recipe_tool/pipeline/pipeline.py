class CookingPipeline:
    """Класс для последовательной обработки ингредиентов."""

    def __init__(self, operations):
        self._operations = list(operations)

    def process(self, ingredients, log_callback=None):
        """Последовательно обрабатывает ингредиенты."""

        result = ingredients

        for operation in self._operations:
            result = operation(result)

            operation_name = operation.__name__

            print("Операция:", operation_name)
            print("Результат:", result)

            if log_callback is not None:
                log_callback(
                    "INFO",
                    f"Применена операция: {operation_name}. "
                    f"Количество ингредиентов: {len(result)}"
                )

        return result

    def __len__(self):
        return len(self._operations)

    def __iter__(self):
        return iter(self._operations)