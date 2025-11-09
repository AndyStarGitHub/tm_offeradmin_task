import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from .config import settings

_DEF_FORMAT = "%(asctime)s %(levelname)s [%(name)s] %(message)s"
_DEF_DATEFMT = "%Y-%m-%d %H:%M:%S"


def setup_logging() -> None:

    log_path = Path(settings.LOG_FILE).expanduser()
    log_path.parent.mkdir(parents=True, exist_ok=True)

    level = getattr(logging, str(settings.LOG_LEVEL).upper(), logging.INFO)

    logging.basicConfig(level=level, format=_DEF_FORMAT, datefmt=_DEF_DATEFMT, force=True)

    file_handler = RotatingFileHandler(
        log_path,
        maxBytes=int(settings.LOG_MAX_BYTES),
        backupCount=int(settings.LOG_BACKUP_COUNT),
        encoding="utf-8",
    )
    file_handler.setLevel(level)
    file_handler.setFormatter(logging.Formatter(fmt=_DEF_FORMAT, datefmt=_DEF_DATEFMT))

    root = logging.getLogger()

    if not any(
        isinstance(h, RotatingFileHandler) and getattr(h, "baseFilename", None) == str(log_path)
        for h in root.handlers
    ):
        root.addHandler(file_handler)
