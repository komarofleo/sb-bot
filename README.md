# SmartBlinds Telegram Bot

Telegram бот для проверки подписки на группу @smartblinds_ru и выдачи ссылки на обучающие материалы по Home Assistant.

## Особенности

- Проверка подписки на Telegram группу
- Автоматическая выдача ссылки на материалы после подтверждения подписки
- Запуск в Docker контейнере для изоляции
- Автозапуск через systemd

## Установка

### Локально

1. Склонируйте репозиторий
2. Создайте виртуальное окружение
3. Установите зависимости

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

4. Создайте файл `.env` на основе `.env.example`

```bash
cp .env.example .env
```

5. Отредактируйте `.env` и укажите токен бота

```env
BOT_TOKEN=ваш_токен_бота
GROUP_ID=@smartblinds_ru
MATERIALS_URL=https://ai-air.ru/ha/
```

6. Запустите бота

```bash
python run.py
```

### С Docker

1. Создайте файл `.env` на основе `.env.example`
2. Запустите бота через Docker Compose

```bash
docker-compose up -d
```

3. Просмотр логов

```bash
docker-compose logs -f bot
```

4. Остановка бота

```bash
docker-compose down
```

## Переменные окружения

| Переменная | Описание | Обязательный |
|------------|----------|--------------|
| `BOT_TOKEN` | Токен Telegram бота | Да |
| `GROUP_ID` | ID или username группы | Нет (по умолчанию @smartblinds_ru) |
| `MATERIALS_URL` | Ссылка на обучающие материалы | Нет (по умолчанию https://ai-air.ru/ha/) |
| `BOT_NAME` | Имя бота | Нет (по умолчанию SmartBlinds Bot) |
| `DEBUG` | Режим отладки | Нет (по умолчанию false) |

## Команды бота

- `/start` - Начать работу с ботом
- `/check` - Проверить подписку
- `/help` - Показать справку

## Деплой на сервер

1. Скопируйте файлы проекта на сервер в директорию `/root/sb-bot`
2. Создайте файл `.env` с токеном бота
3. Создайте systemd сервис для автозапуска

```bash
sudo systemctl enable sb-bot
sudo systemctl start sb-bot
```

## Логирование

Логи бота выводятся в stdout и могут быть просмотрены через:

```bash
# Docker Compose
docker-compose logs -f bot

# Systemd (если настроен)
journalctl -u sb-bot -f
```

## Требования

- Python 3.10+
- Docker (для контейнеризации)
- Токен Telegram бота

## Структура проекта

```
sb-bot/
├── src/
│   ├── bot/           # Основная логика бота
│   ├── config/        # Настройки
│   └── utils/         # Утилиты
├── tests/             # Тесты
├── .env               # Переменные окружения
├── Dockerfile         # Docker образ
├── docker-compose.yml # Docker Compose конфигурация
└── run.py             # Точка входа
```

## Лицензия

MIT
