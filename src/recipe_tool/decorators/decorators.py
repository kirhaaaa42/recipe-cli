import functools


def log_calls(func):
    """Выводит информацию о вызове функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Вызов '{func.__name__}' с аргументами {args}")
        result = func(*args, **kwargs)
        print(f"[LOG] Результат: {result}")
        return result
    return wrapper


def count_calls(func):
    """Считает количество вызовов функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times=3):
    """Повторяет функцию при возникновении ошибки."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times - 1:
                        raise
        return wrapper
    return decorator