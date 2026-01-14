#!/usr/bin/env python3
"""
Точка входа для запуска Telegram бота SmartBlinds
"""

import asyncio
import logging
import sys
from pathlib import Path

# Добавляем путь к src директории
sys.path.insert(0, str(Path(__file__).parent / "src"))

from bot.main import main

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info("Бот остановлен пользователем")
        sys.exit(0)
    except Exception as e:
        logging.error(f"Критическая ошибка: {e}", exc_info=True)
        sys.exit(1)
