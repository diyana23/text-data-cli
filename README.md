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
---
## Проверка негативных сценариев

| Сценарий | Команда | Код выхода |
|---|---|---|
| Успешный запуск | `python main.py -i data/input.txt -o data/output.txt, echo $LASTEXITCODE` | 0 |
| Нет файла | `python main.py -i missing.txt, echo $LASTEXITCODE` | 1 |
| Путь — папка | `python main.py -i data, echo $LASTEXITCODE ` | 1 |
| Пустой файл | `python main.py -i data/empty.txt, echo $LASTEXITCODE` | 0 (предупреждение) |
| Битый формат | `python main.py -i data/broken.txt, echo $LASTEXITCODE` | 3 |
| Нет прав на запись | `python main.py -i data/input.txt -o C:\Windows\out.txt, echo $LASTEXITCODE` | 2 |

### Пример вывода (путь — папка)

```text
  Загрузка файла: data
Ошибка: путь 'data' указывает на папку, а не на файл
```

### Пример вывода (битый формат)

```text
  Загрузка файла: data\broken.txt
Ошибка: файл 'data\broken.txt' имеет неверную кодировку (ожидается UTF-8)
```

### Пример вывода (нет прав на запись)

```text
  Загрузка файла: data\input.txt
  Загружено символов: 172

  Фильтры не заданы — возвращаю исходный текст
Ошибка: нет прав на запись в 'C:\Windows\out.txt'
```

## Пример содержимого data/app.log (6–10 строк)

```text
[2026-12-21 03:26:40] [INFO] Фильтры не заданы
[2026-12-21 03:26:40] [ERROR] Нет прав на запись: C:\Windows\out.txt
[2026-12-21 03:29:23] [INFO] Запуск text-data-cli v1.0.0
[2026-12-21 03:29:23] [INFO] Аргументы: Namespace(input='data\\input.txt', output='data\\output.txt', mode='process', replace_old='плохой', replace_new='хороший', prefix=None, min_word_length=None, verbose=True)
[2026-12-21 03:29:23] [INFO] Загружено данных: 172 символов из data\input.txt
[2026-12-21 03:29:23] [INFO] Применён фильтр: replacer, объём: 173
[2026-12-21 03:29:23] [INFO] Результат сохранён: data\output.txt
[2026-12-21 03:29:23] [INFO] Завершение работы
```

## Автор, группа

Мельник Диана, ИТ-5

## Ссылка на репозиторий

https://github.com/diyana23/text-data-cli