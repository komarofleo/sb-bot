"""Настройки приложения"""

import logging
from pathlib import Path
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Настройки приложения."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Telegram Bot Configuration
    bot_token: str = Field(..., description="Токен Telegram бота")
    group_id: str = Field(default="@smartblinds_ru", description="ID или username группы")
    materials_url: str = Field(default="https://ai-air.ru/ha/", description="Ссылка на обучающие материалы")

    # Bot Configuration
    bot_name: str = Field(default="SmartBlinds Bot", description="Имя бота")
    debug: bool = Field(default=False, description="Режим отладки")

    @field_validator("bot_token")
    @classmethod
    def validate_bot_token(cls, v: str) -> str:
        """Валидация токена бота."""
        if not v or len(v) < 10:
            raise ValueError("Токен бота должен содержать минимум 10 символов")
        return v

    @field_validator("group_id")
    @classmethod
    def validate_group_id(cls, v: str) -> str:
        """Валидация ID группы."""
        if not v:
            raise ValueError("ID группы не может быть пустым")
        # Добавляем @, если его нет
        if not v.startswith("@") and not v.startswith("-"):
            v = f"@{v}"
        return v

    @field_validator("materials_url")
    @classmethod
    def validate_materials_url(cls, v: str) -> str:
        """Валидация URL материалов."""
        if not v:
            raise ValueError("URL материалов не может быть пустым")
        if not v.startswith(("http://", "https://")):
            raise ValueError("URL материалов должен начинаться с http:// или https://")
        return v


# Глобальный экземпляр настроек
settings = Settings()

logging.info(f"Настройки загружены: {settings.bot_name}")
