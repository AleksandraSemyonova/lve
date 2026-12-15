#!/usr/bin/env python3

"""
Модуль загрузки тестовых случаев.
Случаи встроены в код по умолчанию.
Опционально можно передать свой JSON-файл через --input.
"""

import json


# Встроенные случаи по умолчанию (без внешнего JSON)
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


def load_cases(json_path=None):
    """
    Загружает список случаев.
    
    Args:
        json_path: путь к JSON-файлу (опционально).
                   Если None — возвращает встроенные случаи.
    
    Returns:
        list: список словарей с данными случаев.
    """
    if json_path is None:
        return list(_DEFAULT_CASES)
    
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        raise FileNotFoundError("Файл со случаями не найден: %s" % json_path)
    except json.JSONDecodeError:
        raise ValueError("Файл не является корректным JSON: %s" % json_path)
    
    if isinstance(data, list):
        return data
    return [data]


def get_all_cases(json_path=None):
    """Возвращает все случаи."""
    return load_cases(json_path)


def get_case_by_name(name, json_path=None):
    """Ищет случай по имени."""
    for case in load_cases(json_path):
        if case['name'].lower() == name.lower():
            return case
    
    raise KeyError("Случай '%s' не найден." % name)


