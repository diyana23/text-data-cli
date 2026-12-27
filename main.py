import argparse
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from text_data_cli.factories import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
)
from text_data_cli.decorators import log_calls
from text_data_cli.analyzers import TextAnalyzer
from text_data_cli.pipeline import TPR

VERSION = "1.0.0"
LOG_FILE = Path("data/app.log")


def write_log(level: str, message: str) -> None:
    try:
        LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}] [{level}] {message}\n")
    except OSError:
        pass


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="text-data-cli",
        description="CLI-утилита для обработки текстовых данных (ЛР 8)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Примеры использования:
  python main.py -i data/input.txt -o data/output.txt --mode process
  python main.py -i data/input.txt --replace-old плохой --replace-new хороший -v
  python main.py -i data/input.txt --prefix "* " --min-word-length 5 --mode analyze
  python main.py -i data/input.txt --mode stats
        """,
    )

    parser.add_argument("--input", "-i", required=True, help="Путь к входному текстовому файлу")
    parser.add_argument("--output", "-o", default="data/output.txt", help="Путь к выходному файлу")
    parser.add_argument("--mode", "-m", choices=["process", "analyze", "stats"], default="process", help="Режим обработки")
    parser.add_argument("--replace-old", type=str, default=None, help="Старая подстрока для замены")
    parser.add_argument("--replace-new", type=str, default=None, help="Новая подстрока для замены")
    parser.add_argument("--prefix", type=str, default=None, help="Префикс в начало каждой строки")
    parser.add_argument("--min-word-length", type=int, default=None, help="Минимальная длина слова")
    parser.add_argument("--verbose", "-v", action="store_true", help="Подробный вывод")

    return parser.parse_args()


def load_data(path: str):
    p = Path(path)
    if not p.exists():
        print(f"Ошибка: файл '{path}' не найден", file=sys.stderr)
        write_log("ERROR", f"Файл не найден: {path}")
        return "", 1
    if p.is_dir():
        print(f"Ошибка: путь '{path}' указывает на папку, а не на файл", file=sys.stderr)
        write_log("ERROR", f"Путь является папкой: {path}")
        return "", 1
    try:
        data = p.read_text(encoding="utf-8")
    except PermissionError:
        print(f"Ошибка: нет прав на чтение файла '{path}'", file=sys.stderr)
        write_log("ERROR", f"Нет прав на чтение: {path}")
        return "", 1
    except UnicodeDecodeError:
        print(f"Ошибка: файл '{path}' имеет неверную кодировку (ожидается UTF-8)", file=sys.stderr)
        write_log("ERROR", f"Ошибка декодирования: {path}")
        return "", 3
    except OSError as e:
        print(f"Ошибка чтения файла '{path}': {e}", file=sys.stderr)
        write_log("ERROR", f"Ошибка чтения: {path}: {e}")
        return "", 1

    if not data.strip():
        print(f"Предупреждение: файл '{path}' пуст — продолжаю с пустыми данными")
        write_log("WARNING", f"Файл пуст: {path}")
    else:
        write_log("INFO", f"Загружено данных: {len(data)} символов из {path}")
    return data, 0


def save_data(path: str, data: str) -> int:
    p = Path(path)
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(data, encoding="utf-8")
    except PermissionError:
        print(f"Ошибка: нет прав на запись в '{path}'", file=sys.stderr)
        write_log("ERROR", f"Нет прав на запись: {path}")
        return 2
    except OSError as e:
        print(f"Ошибка записи в '{path}': {e}", file=sys.stderr)
        write_log("ERROR", f"Ошибка записи: {path}: {e}")
        return 2
    write_log("INFO", f"Результат сохранён: {path}")
    return 0


def build_filters(args):
    filters = []
    if args.replace_old is not None and args.replace_new is not None:
        filters.append(create_replacer(args.replace_old, args.replace_new))
    if args.prefix is not None:
        filters.append(create_prefix_adder(args.prefix))
    if args.min_word_length is not None:
        filters.append(create_word_filter(args.min_word_length))
    return filters


def mode_process(data, args):
    filters = build_filters(args)
    if not filters:
        print("  Фильтры не заданы — возвращаю исходный текст")
        write_log("INFO", "Фильтры не заданы")
        return data
    if args.verbose:
        filters = [log_calls(f) for f in filters]
    pipeline = TPR(filters)
    result = pipeline.process(data)
    for f in filters:
        write_log("INFO", f"Применён фильтр: {f.__name__}, объём: {len(result)}")
    return result


def mode_analyze(data, args):
    analyzer = TextAnalyzer(data)
    print(f"\n{analyzer}")
    print(f"  Длина текста: {len(analyzer)}")
    filters = build_filters(args)
    if not filters:
        print("  Фильтры не заданы — история останется пустой")
        write_log("INFO", "Фильтры не заданы (analyze)")
    for f in filters:
        analyzer(f)
        write_log("INFO", f"Применён фильтр: {f.__name__}, объём: {len(analyzer)}")
    print("\nПосле применения фильтров:")
    print(analyzer)
    print(f"  История операций: {analyzer.history()}")
    return analyzer._data


def mode_stats(data, args):
    words = data.split()
    unique_words = set(words)
    lengths = [len(w) for w in words] if words else [0]
    print("\n  Статистика текста:")
    print(f"    Символов:              {len(data)}")
    print(f"    Слов:                  {len(words)}")
    print(f"    Уникальных слов:       {len(unique_words)}")
    print(f"    Длина слова (мин/макс): {min(lengths)} / {max(lengths)}")
    print(f"    Средняя длина слова:   {sum(lengths) / len(lengths):.2f}")
    if unique_words:
        print(f"    Примеры слов:          {', '.join(sorted(unique_words)[:5])}")
    return data


MODES = {"process": mode_process, "analyze": mode_analyze, "stats": mode_stats}


def main() -> int:
    args = parse_args()
    write_log("INFO", f"Запуск text-data-cli v{VERSION}")
    write_log("INFO", f"Аргументы: {args}")

    print(f"\n╔══════════════════════════════════════════╗")
    print(f"║       text-data-cli v{VERSION}                ║")
    print(f"║    Обработка текстовых данных            ║")
    print(f"╚══════════════════════════════════════════╝\n")

    print(f"  Загрузка файла: {args.input}")
    data, code = load_data(args.input)
    if code != 0:
        return code
    print(f"  Загружено символов: {len(data)}\n")

    if args.verbose:
        print("  Настройки обработки:")
        if args.replace_old is not None and args.replace_new is not None:
            print(f"    - Замена: '{args.replace_old}' → '{args.replace_new}'")
        if args.prefix is not None:
            print(f"    - Префикс: '{args.prefix}'")
        if args.min_word_length is not None:
            print(f"    - Мин. длина слова: {args.min_word_length}")
        print(f"    - Режим: {args.mode}\n")

    handler = MODES[args.mode]
    result = handler(data, args)

    if args.mode != "stats":
        code = save_data(args.output, result)
        if code != 0:
            return code
        print(f"\n  Результат сохранён в: {args.output}")

    write_log("INFO", "Завершение работы")
    print("\n  Обработка завершена успешно!\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())