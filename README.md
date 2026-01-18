## Генерация отчёта в allure

1)Запустить тесты с выводом отчётов для allure

`pytest --alluredir=allure-results`

2)Сгенерировать отчёт

`allure generate --clean -o allure-report allure-results`

3)Открыть отчёт

`allure open allure-report`

## Запуск тестов для проверки покрытия

(Важно запускать тесты из корневой папки проекта, а не из "shopping\_app", иначе они не работаю(пытался пофиксить, но чуть не сломал всё, поэтому решил не трогать))

`pytest --cov=shopping\_app --cov-report=term-missing`

## Конфигурация линтеров

Решил не изобретать велосипед
```
[tool.black]
line-length = 88
target-version = ['py313']

[tool.isort]
profile = "black"
line_length = 88

[tool.ruff]
line-length = 88
target-version = 'py313'
```

pre-commit я делал, но он не работал по какой-то непонятной мне причине

mypy тоже сломался