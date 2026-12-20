"""Simple buffered logging used by the nightly report."""

import time

LOG_LINES: list[str] = []


def log(message: str) -> None:
    """Print and buffer a timestamped message."""
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{stamp}] {message}"
    LOG_LINES.append(line)
    print(line)


def flush_log(path: str) -> None:
    """Append buffered messages to the log file and clear the buffer."""
    with open(path, "a", encoding="utf-8") as file:
        file.writelines(f"{line}\n" for line in LOG_LINES)
    LOG_LINES.clear()
