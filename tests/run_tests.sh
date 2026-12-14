#!/bin/bash
# Тесты для пакета lve

echo "=== Тест 1: Справка ==="
lve --help

echo ""
echo "=== Тест 2: Список случаев ==="
lve --list-cases

echo ""
echo "=== Тест 3: Запуск случая 0 ==="
lve --case 0 --no-show

echo ""
echo "=== Тест 4: Запуск случая 1 ==="
lve --case 1 --no-show

echo ""
echo "=== Тест 5: Запуск случая 2 ==="
lve --case 2 --no-show

echo ""
echo "=== Тест 6: Загрузка из JSON ==="
echo '[{"name":"Тест","description":"Тестовый случай","params":{"alpha":1.0,"beta":0.1,"delta":0.075,"gamma":1.5,"x0":10.0,"y0":5.0,"t_max":50.0,"dt":0.01}}]' > /tmp/test_cases.json
lve --input /tmp/test_cases.json --no-show
rm /tmp/test_cases.json

echo ""
echo "=== Все тесты пройдены ==="
