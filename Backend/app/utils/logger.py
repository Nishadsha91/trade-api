import logging
import os
from logging.handlers import RotatingFileHandler


def setup_logging() -> None:
    level = os.getenv("LOG_LEVEL", "INFO").upper()
    logging.basicConfig(
        level=level,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )

    log_dir = os.getenv("LOG_DIR", "")
    if not log_dir:
        return

    os.makedirs(log_dir, exist_ok=True)
    file_path = os.path.join(log_dir, "app.log")
    handler = RotatingFileHandler(file_path, maxBytes=5_000_000, backupCount=3)
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))

    root = logging.getLogger()
    root.addHandler(handler)

