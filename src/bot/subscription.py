"""Модуль проверки подписки на группу"""

from typing import Literal
from telegram import Update
from telegram.ext import ContextTypes
from config.settings import settings


async def check_subscription(user_id: int) -> Literal["member", "not_member", "error"]:
    """
    Проверяет подписку пользователя на группу.

    Args:
        user_id: ID пользователя в Telegram

    Returns:
        "member" - пользователь подписан
        "not_member" - пользователь не подписан
        "error" - ошибка при проверке
    """
    try:
        bot = context.bot if "context" in globals() else None
        if bot is None:
            # Если бот еще не инициализирован, вернем ошибку
            return "error"

        chat_member = await bot.get_chat_member(chat_id=settings.group_id, user_id=user_id)
        status = chat_member.status

        # Статусы, которые считаются активной подпиской
        member_statuses = ["member", "administrator", "creator"]

        if status in member_statuses:
            return "member"
        else:
            return "not_member"

    except Exception as e:
        logging.error(f"Ошибка при проверке подписки пользователя {user_id}: {e}")
        return "error"


async def handle_subscription_check(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Обработчик команды проверки подписки.

    Args:
        update: Объект обновления Telegram
        context: Контекст бота
    """
    if not update.message or not update.effective_user:
        return

    user_id = update.effective_user.id
    user_name = update.effective_user.first_name or "пользователь"

    # Проверяем подписку
    status = await check_subscription(user_id)

    if status == "member":
        await update.message.reply_text(
            f"✅ Спасибо, {user_name}! Вы подписаны на группу.\n\n"
            f"📚 Ссылка на обучающие материалы:\n{settings.materials_url}",
            parse_mode="HTML",
            disable_web_page_preview=True,
        )
    elif status == "not_member":
        await update.message.reply_text(
            f"👋 {user_name}, сначала подпишитесь на нашу группу!\n\n"
            f"🔗 Группа: {settings.group_id}\n\n"
            f"После подписки нажмите кнопку ниже для повторной проверки.",
            reply_markup=get_check_subscription_keyboard(),
        )
    else:
        await update.message.reply_text(
            "❌ Произошла ошибка при проверке подписки. "
            "Пожалуйста, попробуйте позже или обратитесь к администратору."
        )


def get_check_subscription_keyboard():
    """Возвращает inline-клавиатуру для проверки подписки."""
    from telegram import InlineKeyboardButton, InlineKeyboardMarkup

    keyboard = [
        [InlineKeyboardButton("✅ Проверить подписку", callback_data="check_subscription")]
    ]
    return InlineKeyboardMarkup(keyboard)
