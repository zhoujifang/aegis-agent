import json
import logging
from datetime import UTC, datetime

from app.core.config import Settings


class JsonFormatter(logging.Formatter):
    def __init__(self, environment: str) -> None:
        super().__init__()
        self.environment = environment

    def format(self, record: logging.LogRecord) -> str:
        return json.dumps(
            {
                "timestamp": datetime.fromtimestamp(record.created, UTC).isoformat(),
                "level": record.levelname,
                "environment": self.environment,
                "event": record.getMessage(),
            },
            ensure_ascii=False,
        )


def configure_logger(settings: Settings) -> logging.Logger:
    logger = logging.getLogger("aegis")
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter(settings.app_env))
    logger.handlers = [handler]
    logger.propagate = False
    logger.setLevel(settings.log_level)
    return logger
