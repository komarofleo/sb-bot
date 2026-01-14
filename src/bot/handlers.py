"""Обработчики команд и сообщений бота"""

import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from config.settings import settings


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Обработчик команды /start.

    Args:
        update: Объект обновления Telegram
        context: Контекст бота
    """
    if not update.message or not update.effective_user:
        return

    user_name = update.effective_user.first_name or "пользователь"
    group_link = settings.group_id.replace('@', '')

    keyboard = [
        [InlineKeyboardButton("🔗 Подписаться на группу", url=f"https://t.me/{group_link}")],
        [InlineKeyboardButton("✅ Проверить подписку", callback_data="check_subscription")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        f"👋 Привет, {user_name}!\n\n"
        f"📚 У нас есть отличные обучающие материалы по Home Assistant!\n\n"
        f"🔹 Подпишитесь на нашу группу: {settings.group_id}\n"
        f"🔹 Нажмите кнопку «Проверить подписку»\n"
        f"🔹 Получите доступ к материалам",
        reply_markup=reply_markup,
    )


async def check_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Обработчик команды /check для повторной проверки подписки.

    Args:
        update: Объект обновления Telegram
        context: Контекст бота
    """
    from .subscription import check_subscription

    if not update.message or not update.effective_user:
        return

    user_id = update.effective_user.id
    user_name = update.effective_user.first_name or "пользователь"

    # Проверяем подписку
    status = await check_subscription(user_id, context)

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


async def subscription_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Обработчик callback-кнопки проверки подписки.

    Args:
        update: Объект обновления Telegram
        context: Контекст бота
    """
    from .subscription import check_subscription

    if not update.callback_query or not update.effective_user:
        return

    query = update.callback_query
    await query.answer()

    user_id = update.effective_user.id
    user_name = update.effective_user.first_name or "пользователь"
    group_link = settings.group_id.replace('@', '')

    # Проверяем подписку
    status = await check_subscription(user_id, context)

    if status == "member":
        keyboard = [
            [InlineKeyboardButton("📚 Открыть материалы", url=settings.materials_url)]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await query.edit_message_text(
            f"✅ Спасибо, {user_name}! Вы подписаны на группу.\n\n"
            f"📚 Нажмите кнопку ниже для перехода к материалам:",
            reply_markup=reply_markup,
        )
    elif status == "not_member":
        keyboard = [
            [InlineKeyboardButton("🔗 Подписаться на группу", url=f"https://t.me/{group_link}")],
            [InlineKeyboardButton("✅ Проверить подписку", callback_data="check_subscription")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await query.edit_message_text(
            f"👋 {user_name}, сначала подпишитесь на нашу группу!\n\n"
            f"🔹 Нажмите кнопку «Подписаться на группу»\n"
            f"🔹 Затем нажмите «Проверить подписку»",
            reply_markup=reply_markup,
        )
    else:
        await query.edit_message_text(
            "❌ Произошла ошибка при проверке подписки. "
            "Пожалуйста, попробуйте позже или обратитесь к администратору."
        )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Обработчик команды /help.

    Args:
        update: Объект обновления Telegram
        context: Контекст бота
    """
    if not update.message:
        return

    await update.message.reply_text(
        "📖 <b>Инструкция по использованию:</b>\n\n"
        "1. Подпишитесь на группу: @smartblinds_ru\n"
        "2. Нажмите кнопку «Проверить подписку»\n"
        "3. Получите доступ к обучающим материалам\n\n"
        "<b>Доступные команды:</b>\n"
        "/start - Начать работу с ботом\n"
        "/check - Проверить подписку\n"
        "/help - Показать эту справку",
        parse_mode="HTML",
    )


def get_check_subscription_keyboard():
    """Возвращает inline-клавиатуру для проверки подписки."""
    keyboard = [
        [InlineKeyboardButton("✅ Проверить подписку", callback_data="check_subscription")]
    ]
    return InlineKeyboardMarkup(keyboard)
