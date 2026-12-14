#!/usr/bin/env python3
"""
МОДУЛЬ 1: Валидация параметров модели Лотки-Вольтерра.
Проверяет типы, диапазоны и физическую осмысленность параметров.
"""

from typing import Dict, Any

from lve.constants import MIN_COEFFICIENT, MIN_POPULATION, MIN_TIME, MIN_DT, MAX_STEPS

# Встроенные тестовые случаи (вместо внешнего JSON-файла).
# Это избавляет от проблем с путями при установке пакета.
_DEFAULT_CASES = [
    {
        "name": "Равновесие",
        "description": "Начальные условия в точке равновесия. Система в покое.",
        "params": {"alpha": 1.0, "beta": 0.1, "delta": 0.075, "gamma": 1.5,
                   "x0": 20.0, "y0": 10.0, "t_max": 50.0, "dt": 0.01}
    },
    {
        "name": "Эффективные хищники",
        "description": "Высокая эффективность превращения жертв в хищников.",
        "params": {"alpha": 1.0, "beta": 0.2, "delta": 0.15, "gamma": 1.0,
                   "x0": 10.0, "y0": 5.0, "t_max": 50.0, "dt": 0.01}
    },
    {
        "name": "Эффективные жертвы",
        "description": "Высокая скорость роста жертв и низкая смертность хищников.",
        "params": {"alpha": 2.0, "beta": 0.05, "delta": 0.05, "gamma": 0.5,
                   "x0": 10.0, "y0": 5.0, "t_max": 50.0, "dt": 0.01}
    }
]


class ValidationError(Exception):
    """Исключение для ошибок валидации параметров."""
    pass


def validate_positive_float(value, name, min_value=MIN_COEFFICIENT, max_value=float('inf')):
    """
    Проверяет, что значение является числом в заданном диапазоне.

    Args:
        value: Проверяемое значение.
        name: Имя параметра для сообщения об ошибке.
        min_value: Минимально допустимое значение (включительно).
        max_value: Максимально допустимое значение (включительно).

    Returns:
        float: Проверенное значение.

    Raises:
        ValidationError: Если значение не является числом или выходит за диапазон.
    """
    try:
        val = float(value)
    except (TypeError, ValueError):
        raise ValidationError(
            "Параметр '%s' должен быть числом, получено: %s (%s)"
            % (name, type(value).__name__, value)
        )

    if val != val:
        raise ValidationError("Параметр '%s' не может быть NaN." % name)

    if val < min_value:
        raise ValidationError(
            "Параметр '%s' должен быть >= %s, получено: %s" % (name, min_value, val)
        )

    if val > max_value:
        raise ValidationError(
            "Параметр '%s' должен быть <= %s, получено: %s" % (name, max_value, val)
        )

    return val


def validate_parameters(params):
    """
    Полная валидация набора параметров модели Лотки-Вольтерра.

    Модель:
        dx/dt = alpha * x - beta * x * y   (жертвы)
        dy/dt = delta * x * y - gamma * y  (хищники)

    Args:
        params: Словарь с ключами 'alpha', 'beta', 'delta', 'gamma',
                'x0', 'y0', 't_max', 'dt'.

    Returns:
        Dict[str, float]: Валидированный словарь с значениями типа float.

    Raises:
        ValidationError: При обнаружении некорректных параметров.
    """
    required_keys = ['alpha', 'beta', 'delta', 'gamma', 'x0', 'y0', 't_max', 'dt']

    for key in required_keys:
        if key not in params:
            raise ValidationError("Отсутствует обязательный параметр: '%s'" % key)

    validated = {}

    validated['alpha'] = validate_positive_float(
        params['alpha'], 'alpha (скорость роста жертв)', min_value=MIN_COEFFICIENT
    )
    validated['beta'] = validate_positive_float(
        params['beta'], 'beta (скорость поедания)', min_value=MIN_COEFFICIENT
    )
    validated['delta'] = validate_positive_float(
        params['delta'], 'delta (эффективность хищничества)', min_value=MIN_COEFFICIENT
    )
    validated['gamma'] = validate_positive_float(
        params['gamma'], 'gamma (смертность хищников)', min_value=MIN_COEFFICIENT
    )

    validated['x0'] = validate_positive_float(
        params['x0'], 'x0 (начальная популяция жертв)', min_value=MIN_POPULATION
    )
    validated['y0'] = validate_positive_float(
        params['y0'], 'y0 (начальная популяция хищников)', min_value=MIN_POPULATION
    )

    if validated['x0'] == 0 and validated['y0'] == 0:
        raise ValidationError(
            "Начальные популяции не могут быть одновременно нулевыми."
        )

    validated['t_max'] = validate_positive_float(
        params['t_max'], 't_max (максимальное время)', min_value=MIN_TIME
    )
    validated['dt'] = validate_positive_float(
        params['dt'], 'dt (шаг интегрирования)', min_value=MIN_DT
    )

    if validated['dt'] >= validated['t_max']:
        raise ValidationError(
            "Шаг dt=%s не может быть >= t_max=%s"
            % (validated['dt'], validated['t_max'])
        )

    num_steps = int(validated['t_max'] / validated['dt'])
    if num_steps > MAX_STEPS:
        raise ValidationError(
            "Слишком много шагов интегрирования (%s). Увеличьте dt или уменьшите t_max."
            % num_steps
        )

    return validated


def get_default_params():
    """
    Возвращает набор параметров по умолчанию для классического случая.

    Returns:
        Dict[str, float]: Словарь с параметрами по умолчанию.
    """
    return {
        'alpha': 1.0,
        'beta': 0.1,
        'delta': 0.075,
        'gamma': 1.5,
        'x0': 10.0,
        'y0': 5.0,
        't_max': 50.0,
        'dt': 0.01
    }


def load_cases(json_path=None):
    """
    Возвращает список тестовых случаев.
    Данные встроены в код — внешний JSON не требуется.

    Args:
        json_path: игнорируется (для обратной совместимости).

    Returns:
        list: список словарей с данными случаев.
    """
    return list(_DEFAULT_CASES)


def get_all_cases(json_path=None):
    """
    Возвращает список всех случаев.

    Args:
        json_path: игнорируется (для обратной совместимости).

    Returns:
        list: список словарей с данными случаев.
    """
    return load_cases(json_path)


def get_case_by_name(name, json_path=None):
    """
    Ищет случай по имени.

    Args:
        name: название случая.
        json_path: игнорируется (для обратной совместимости).

    Returns:
        dict: словарь с данными случая.

    Raises:
        KeyError: если случай не найден.
    """
    for case in load_cases(json_path):
        if case['name'].lower() == name.lower():
            return case
    raise KeyError("Случай '%s' не найден." % name)


if __name__ == '__main__':
    print("=== Тест модуля case_loader ===")
    print()

    print("1. Список всех случаев:")
    cases = get_all_cases()
    for i, c in enumerate(cases):
        print("   [%d] %s" % (i, c['name']))
        print("       %s" % c['description'])
    print()

    print("2. Поиск случая по имени 'Равновесие':")
    try:
        case = get_case_by_name("Равновесие")
        print("   Найден:", case['name'])
        print("   Параметры:", case['params'])
    except KeyError as e:
        print("   Ошибка:", e)
    print()

    print("3. Поиск несуществующего случая:")
    try:
        get_case_by_name("Несуществующий")
        print("   Ошибка: должен был быть KeyError!")
    except KeyError as e:
        print("   Ошибка поймана [OK]:", e)
    print()

    print("Все тесты модуля case_loader завершены.")
