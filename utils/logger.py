import logging
import os

from config import settings


def setup_logger() -> logging.Logger:
    """
    Configure the application logger.
    """

    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        level=settings.LOG_LEVEL,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.FileHandler("logs/app.log"),
            logging.StreamHandler(),
        ],
    )

    return logging.getLogger("youtube_rag")