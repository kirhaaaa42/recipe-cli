def create_slicer(thickness):
    """Создаёт функцию для нарезки ингредиентов."""
    def slicer(ingredients):
        result = []
        for ingredient in ingredients:
            result.append(ingredient + "_sliced_" + str(thickness) + "mm")
        return result
    return slicer


def create_marinator(sauce):
    """Создаёт функцию для маринования ингредиентов."""
    def marinator(ingredients):
        result = []
        for ingredient in ingredients:
            result.append(ingredient + "_in_" + sauce)
        return result
    return marinator


def create_heater(temperature):
    """Создаёт функцию для нагревания ингредиентов."""
    def heater(ingredients):
        result = []
        for ingredient in ingredients:
            result.append(ingredient + "_heated_" + str(temperature) + "C")
        return result
    return heater


def create_pipeline(operations):
    """Создаёт конвейер из нескольких операций."""
    def pipeline(ingredients):
        result = ingredients
        for operation in operations:
            result = operation(result)
        return result
    return pipeline