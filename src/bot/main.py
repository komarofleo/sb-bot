"""Главный модуль бота"""

import logging
import sys
from telegram.ext import Application, CommandHandler, CallbackQueryHandler

from bot.handlers import start_command, check_command, help_command, subscription_callback
from config.settings import settings


def setup_logging() -> None:
    """Настраивает логирование приложения."""
    log_level = logging.DEBUG if settings.debug else logging.INFO

    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        level=log_level,
        handlers=[
            logging.StreamHandler(sys.stdout),
        ],
    )

    # Уменьшаем логи от telegram
    logging.getLogger("telegram").setLevel(logging.INFO)
    logging.getLogger("httpx").setLevel(logging.WARNING)


async def main() -> None:
    """Запускает бота."""
    # Настройка логирования
    setup_logging()

    logging.info(f"Запуск бота: {settings.bot_name}")

    # Создание приложения
    application = Application.builder().token(settings.bot_token).build()

    # Регистрация обработчиков
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("check", check_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(subscription_callback, pattern="^check_subscription$"))

    # Запуск бота
    logging.info("Бот запущен и ожидает сообщений...")
    await application.initialize()
    await application.start()
    await application.updater.start_polling(allowed_updates=Update.ALL_TYPES)
    await application.updater.running

    try:
        # Бесконечный цикл
        while True:
            await application.updater.updater._polling_loop()
    except KeyboardInterrupt:
        logging.info("Остановка бота...")
    finally:
        await application.updater.stop()
        await application.stop()
        await application.shutdown()
        logging.info("Бот остановлен")


# Import Update для использования в main
from telegram import Update

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
