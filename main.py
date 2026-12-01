
import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

from src.recipe_tool.factories import (
    create_slicer,
    create_marinator,
    create_heater
)
from src.recipe_tool.analyzers import Recipe
from src.recipe_tool.pipeline import CookingPipeline


BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"


def write_log(level, message):
    """Записывает сообщение в журнал работы программы."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    log_path = DATA_DIR / "app.log"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with log_path.open("a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] [{level}] {message}\n")


def parse_args():
    """Создаёт и разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Программа для обработки рецептов."
    )

    parser.add_argument(
        "--version",
        action="version",
        version="Recipe CLI 1.0.0"
    )

    parser.add_argument(
        "-i", "--input",
        required=True,
        help="Путь к входному файлу TXT или JSON."
    )

    parser.add_argument(
        "-o", "--output",
        default="data/output.txt",
        help="Путь к выходному файлу."
    )

    parser.add_argument(
        "-m", "--mode",
        choices=["process", "analyze", "stats"],
        default="process",
        help="Режим работы программы."
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Включить подробный вывод."
    )

    parser.add_argument(
        "--thickness",
        type=float,
        default=None,
        help="Толщина нарезки в миллиметрах."
    )

    parser.add_argument(
        "--sauce",
        type=str,
        default=None,
        help="Название соуса для маринования."
    )

    parser.add_argument(
        "--temperature",
        type=int,
        default=None,
        help="Температура нагревания."
    )

    return parser.parse_args()


def load_data(input_path):
    """Читает ингредиенты из входного файла."""
    path = Path(input_path)

    if not path.is_absolute():
        path = BASE_DIR / path

    if not path.exists():
        raise FileNotFoundError(f"Файл не найден: {path}")

    if not path.is_file():
        raise IsADirectoryError(f"Указанный путь не является файлом: {path}")

    content = path.read_text(encoding="utf-8")

    if not content.strip():
        print("Предупреждение: входной файл пуст.")
        write_log("WARNING", "Входной файл пуст.")
        return []

    if path.suffix.lower() == ".json":
        ingredients = json.loads(content)

        if not isinstance(ingredients, list) or not all(
                isinstance(item, str) for item in ingredients
        ):
            raise ValueError("JSON должен содержать список ингредиентов.")

        return ingredients

    if path.suffix.lower() == ".txt":
        return [
            line.strip()
            for line in content.splitlines()
            if line.strip()
        ]

    raise ValueError("Поддерживаются только файлы TXT и JSON.")


def save_data(data, output_path):
    """Сохраняет результат обработки в файл."""
    path = Path(output_path)

    if not path.is_absolute():
        path = BASE_DIR / path

    path.parent.mkdir(parents=True, exist_ok=True)

    content = "\n".join(data)

    path.write_text(content, encoding="utf-8")


def create_operations(args):
    """Создаёт список операций по аргументам пользователя."""
    operations = []

    if args.thickness is not None:
        operations.append(create_slicer(args.thickness))

    if args.sauce is not None:
        operations.append(create_marinator(args.sauce))

    if args.temperature is not None:
        operations.append(create_heater(args.temperature))

    return operations


def mode_process(data, args):
    """Обрабатывает ингредиенты через конвейер."""
    operations = create_operations(args)

    if not operations:
        print("Предупреждение: фильтры не заданы.")
        return data

    pipeline = CookingPipeline(operations)

    if args.verbose:
        print("Количество операций:", len(pipeline))

    return pipeline.process(data, log_callback=write_log)


def mode_analyze(data, args):
    """Анализирует рецепт и показывает историю операций."""
    operations = create_operations(args)
    recipe = Recipe(data)

    for operation in operations:
        recipe(operation)

    print(recipe)
    print("Количество ингредиентов:", len(recipe))
    print("История операций:", recipe.history())

    if not operations:
        print("Предупреждение: операции не заданы.")

    return recipe._ingredients


def mode_stats(data, args):
    """Показывает статистику ингредиентов."""
    if not data:
        result = [
            "Количество ингредиентов: 0",
            "Количество уникальных ингредиентов: 0",
            "Самый короткий ингредиент: нет",
            "Самый длинный ингредиент: нет"
        ]
    else:
        result = [
            f"Количество ингредиентов: {len(data)}",
            f"Количество уникальных ингредиентов: {len(set(data))}",
            f"Самый короткий ингредиент: {min(data, key=len)}",
            f"Самый длинный ингредиент: {max(data, key=len)}"
        ]

    for line in result:
        print(line)

    return result


def main():
    """Главная функция программы."""
    args = parse_args()

    try:
        write_log("INFO", "Запуск программы, версия 1.0")
        write_log("INFO", f"Аргументы: {args}")

        if args.verbose:
            print("Аргументы программы:", args)

        data = load_data(args.input)

        write_log(
            "INFO",
            f"Данные загружены. Количество ингредиентов: {len(data)}"
        )

        if args.verbose:
            print("Загруженные ингредиенты:", data)

        if args.mode == "process":
            result = mode_process(data, args)
        elif args.mode == "analyze":
            result = mode_analyze(data, args)
        else:
            result = mode_stats(data, args)

        if args.mode != "stats":
            save_data(result, args.output)
            write_log("INFO", f"Результат сохранён: {args.output}")

        write_log("INFO", "Работа программы завершена.")

        if args.verbose:
            print("Работа программы завершена.")

        return 0

    except FileNotFoundError as error:
        print(f"Ошибка: {error}")
        write_log("ERROR", str(error))
        return 1

    except IsADirectoryError as error:
        print(f"Ошибка: {error}")
        write_log("ERROR", str(error))
        return 1

    except PermissionError as error:
        print(f"Ошибка доступа: {error}")
        try:
            write_log("ERROR", str(error))
        except OSError:
            pass
        return 2

    except (UnicodeDecodeError, ValueError) as error:
        print(f"Ошибка формата данных: {error}")
        write_log("ERROR", str(error))
        return 3

    except OSError as error:
        print(f"Ошибка работы с файлом: {error}")
        write_log("ERROR", str(error))
        return 2


if __name__ == "__main__":
    sys.exit(main())
