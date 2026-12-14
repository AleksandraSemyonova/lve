#!/usr/bin/env python3

from setuptools import setup, find_packages

setup(
    name='lve',
    version='0.0.1',
    packages=find_packages("."),
    scripts=['bin/lve'],
    url='https://github.com/AleksandraSemyonova/lve',
    license='Apache-2.0',
    author='Semenova Aleksandra',
    author_email='AlexSergeevna1214@yandex.ru',
    description='Курсовая работа: Визуализация модели Лотки-Вольтерра',
    include_package_data=True,
    package_data={
        'tests': ['test_cases.json'],
    },
    install_requires=['matplotlib'],
)

