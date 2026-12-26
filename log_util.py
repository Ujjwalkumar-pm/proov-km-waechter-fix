"""Small logger: prints each line and keeps it until it is written to a file."""

import time

LOG_LINES: list[str] = []


def log(message: str) -> None:
    """Print a timestamped message and remember it for flush_log."""
    line = f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {message}"
    LOG_LINES.append(line)
    print(line)


def flush_log(path: str) -> None:
    """Append all remembered lines to the file at path, then forget them."""
    with open(path, "a", encoding="utf-8") as f:
        f.writelines(f"{line}\n" for line in LOG_LINES)
    LOG_LINES.clear()
