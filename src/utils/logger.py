"""Настройка логирования"""

import logging
import sys
from config.settings import settings


def setup_logging() -> logging.Logger:
    """
    Настраивает логирование приложения.

    Returns:
        Logger: Настроенный логгер
    """
    log_level = logging.DEBUG if settings.debug else logging.INFO

    # Формат логов
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"

    # Настройка базового логгера
    logging.basicConfig(
        format=log_format,
        datefmt=date_format,
        level=log_level,
        handlers=[logging.StreamHandler(sys.stdout)],
    )

    # Уменьшаем уровень логов для внешних библиотек
    logging.getLogger("telegram").setLevel(logging.INFO)
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)

    logger = logging.getLogger(__name__)
    logger.info(f"Логирование настроено. Уровень: {logging.getLevelName(log_level)}")

    return logger


# Создаем логгер при импорте
logger = setup_logging()
