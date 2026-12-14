"""
Модуль загрузки случаев (cases) из JSON-файла.
Случаи хранятся только в tests/test_cases.json.
"""

import json


# Псевдоконстанты
CASES_PATH = __file__[:__file__.rfind('lve')] + 'tests/test_cases.json'
PARAM_KEYS = ['alpha', 'beta', 'delta', 'gamma', 'x0', 'y0', 't_max', 'dt']


def load_cases(json_path=CASES_PATH):
    """
    Читает список случаев из JSON-файла.

    Args:
        json_path: путь к JSON-файлу со случаями.

    Returns:
        list: список словарей с данными случаев.

    Raises:
        FileNotFoundError: если JSON-файл не найден.
        ValueError: если в файле нет данных.
    """
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    if not data:
        raise ValueError("Файл %s пуст." % json_path)

    cases = []
    for item in data:
        params = {key: item[key] for key in PARAM_KEYS if key in item}
        case = {
            'name': item.get('name', 'Без имени'),
            'description': item.get('description', ''),
            'params': params
        }
        cases.append(case)

    return cases


def get_all_cases(json_path=CASES_PATH):
    """
    Возвращает список всех случаев из JSON-файла.

    Args:
        json_path: путь к JSON-файлу со случаями.

    Returns:
        list: список словарей с данными случаев.
    """
    return load_cases(json_path)


def get_case_by_name(name, json_path=CASES_PATH):
    """
    Ищет случай по имени в JSON-файле.

    Args:
        name: название случая.
        json_path: путь к JSON-файлу со случаями.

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
    print("Доступные случаи из %s:" % CASES_PATH)
    for i, c in enumerate(get_all_cases()):
        print("  [%d] %s" % (i, c['name']))
        print("      %s" % c['description'])


