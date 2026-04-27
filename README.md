# Финансовый калькулятор

Три функции:
- `calculate_simple_interest` — простые проценты
- `calculate_compound_interest` — сложные проценты
- `calculate_tax` — расчёт налога

При некорректных аргументах выдают `ValueError`.

## Зависимости

- Python 3.8+
- [uv](https://docs.astral.sh/uv/)
- pytest (будет установлен через `uv`)

## Запуск тестов

```bash
# Клонировать репозиторий
git clone <url-репозитория>
cd financial_calc

# Установить зависимости
uv sync

# Запустить тесты
uv run pytest
Для подробного вывода: uv run pytest -v.
