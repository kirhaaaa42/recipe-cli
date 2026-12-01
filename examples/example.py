from src.recipe_tool import (
    create_slicer,
    create_marinator,
    create_heater,
    Recipe,
    CookingPipeline
)


ingredients = ["chicken", "potato", "carrot"]

slicer = create_slicer(5)
marinator = create_marinator("soy_sauce")
heater = create_heater(180)

recipe = Recipe(ingredients)

recipe(slicer)
recipe(marinator)
recipe(heater)

print(recipe)
print("Количество ингредиентов:", len(recipe))
print("История операций:", recipe.history())

operations = [slicer, heater]
pipeline = CookingPipeline(operations)

result = pipeline.process(ingredients)

print("Итоговый результат:", result)
