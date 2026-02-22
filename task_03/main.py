import sys
from collections import Counter
from pathlib import Path


LEVEL_ORDER = ("INFO", "DEBUG", "ERROR", "WARNING")


def parse_log_line(line: str) -> dict:
    """
    Parse one log line into a dict with keys: date, time, level, message.

    Expected format:
    YYYY-MM-DD HH:MM:SS LEVEL Message...
    """
    line = line.strip()
    parts = line.split(" ", 3)  # date, time, level, message

    if len(parts) != 4:
        raise ValueError("Invalid log line format")

    date, time, level, message = parts
    return {
        "date": date,
        "time": time,
        "level": level.upper(),
        "message": message,
    }


def load_logs(file_path: Path) -> list:
    """
    Load logs from a file. Skips lines with invalid format and reports how many were skipped.
    """
    logs = []
    skipped = 0

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for raw_line in file:
                if not raw_line.strip():
                    continue
                try:
                    logs.append(parse_log_line(raw_line))
                except ValueError:
                    skipped += 1
    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return []
    except PermissionError:
        print(f"Permission denied: {file_path}")
        return []
    except OSError as exc:
        print(f"Error reading file: {exc}")
        return []

    if skipped:
        print(f"Skipped {skipped} invalid log line(s).")

    return logs


def filter_logs_by_level(logs: list, level: str) -> list:
    """
    Filter logs by a given level (case-insensitive).
    Uses a functional programming element: filter + lambda.
    """
    level = level.upper()
    return list(filter(lambda log: log.get("level") == level, logs))


def count_logs_by_level(logs: list) -> dict:
    """
    Count number of logs for each level.
    """
    return dict(Counter(log['level'] for log in logs))


def display_log_counts(counts: dict) -> None:
    """
    Print a table of log levels and counts.
    """
    header_left = "Рівень логування"
    header_right = "Кількість"

    left_width = max(len(header_left), *(len(level) for level in counts.keys()), 0)
    right_width = max(len(header_right), *(len(str(v)) for v in counts.values()), 0)

    print(f"{header_left:<{left_width}} | {header_right:<{right_width}}")
    print(f"{'-' * left_width}-|{'-' * (right_width + 1)}")

    printed = set()
    for level in LEVEL_ORDER:
        if level in counts:
            print(f"{level:<{left_width}} | {counts[level]:<{right_width}}")
            printed.add(level)

    for level in sorted(k for k in counts.keys() if k not in printed):
        print(f"{level:<{left_width}} | {counts[level]:<{right_width}}")


def display_log_details(logs: list, level: str) -> None:
    """
    Print detailed log entries for a given level.
    """
    level = level.upper()
    if not logs:
        print(f"\nЗаписів для рівня '{level}' не знайдено.")
        return
    print(f"Деталі логів для рівня '{level}':")
    for log in logs:
        print(f"{log['date']} {log['time']} - {log['message']}")


def main(argv: list[str]) -> None:
    if len(argv) < 2:
        print("Usage: python main.py /path/to/logfile.log [level]")
        return

    file_path = Path(argv[1])

    if not file_path.exists():
        print(f"Помилка: Файл за шляхом '{file_path}' не знайдено.")
        return

    if not file_path.is_file():
        print(f"Помилка: Шлях '{file_path}' вказує на директорію, а не на файл.")
        return

    level_arg = argv[2] if len(argv) >= 3 else None

    logs = load_logs(file_path)

    if not logs:
        return

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level_arg:
        filtered = filter_logs_by_level(logs, level_arg)
        display_log_details(filtered, level_arg)


if __name__ == "__main__":
    main(sys.argv)