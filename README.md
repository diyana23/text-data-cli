# text-data-cli

CLI-утилита для обработки текстовых данных: замена подстрок, добавление префиксов, фильтрация слов и статистика.

---
## Вариант ЛР № 8 и предметная область

Вариант Closure_1. Предметная область: обработка текста.

---
## Обоснование формата входных данных

Используется обычный текст в кодировке UTF-8, так как предметная область — текстовые преобразования.

---
## Структура проекта

```text
text-data-cli/
├── .gitignore
├── LICENSE
├── README.md
├── main.py
├── requirements.txt
├── data/
│   └── input.txt
├── examples/
│   └── demo_usage.sh
├── src/
│   └── text_data_cli/
│       ├── __init__.py
│       ├── analyzers/
│       ├── decorators/
│       ├── factories/
│       └── pipeline/
└── tests/
```
---
## Установка / требования к Python

- Python 3.10+
- Внешних зависимостей нет (используется стандартная библиотека)

## Примеры запуска

```bash
python main.py -i data/input.txt -o data/output.txt --mode process
python main.py -i data/input.txt --mode process --replace-old плохой --replace-new хороший -v
python main.py -i data/input.txt --mode analyze --prefix "* " --min-word-length 5
python main.py -i data/input.txt --mode stats
```

## Формат входного файла

Обычный текст в кодировке UTF-8.

Пример содержимого `data/input.txt`:

```text
Это плохой пример текста для проверки конвейера.
Здесь есть короткие и длинные слова, а также повторяющиеся фразы.
Плохой текст можно заменить на хороший с помощью фильтра.
```

## Таблица аргументов CLI

| Аргумент | Короткий | Тип | Обязательный | По умолчанию | Назначение |
|---|---|---|---|---|---|
| --input | -i | str | да | - | путь к входному файлу |
| --output | -o | str | нет | data/output.txt | путь к выходному файлу |
| --mode | -m | str | нет | process | режим работы (process / analyze / stats) |
| --verbose | -v | флаг | нет | False | подробный вывод |
| --replace-old | | str | нет | None | старая подстрока для замены |
| --replace-new | | str | нет | None | новая подстрока для замены |
| --prefix | | str | нет | None | префикс для каждой строки |
| --min-word-length | | int | нет | None | минимальная длина слова |

## Как запустить тесты

```bash
python -m unittest discover tests -v
```

## Автор, группа

Мельник Диана, ИТ-5

## Ссылка на репозиторий

https://github.com/diyana23/text-data-cli