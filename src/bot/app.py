# -*- coding: utf-8 -*-
"""
Main Bot Application
Главное приложение бота
"""

import os
import sys
from dotenv import load_dotenv
from loguru import logger

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.client.session.aiohttp import AiohttpSession

from src.utils.config import load_config, setup_logging
from src.models.clip_model import ItemRecognition
from src.bot.handlers import router

# Загружаем переменные окружения
load_dotenv()


class BotApp:
    """Главное приложение бота"""

    def __init__(self):
        """Инициализация приложения"""
        # Загружаем конфигурацию
        self.config = load_config()

        # Настраиваем логирование
        setup_logging(self.config)

        logger.info("🚀 Инициализация приложения...")

        # Инициализируем модель
        try:
            self.clip_model = ItemRecognition(self.config)
        except Exception as e:
            logger.critical(f"Критическая ошибка: невозможно загрузить модель. {e}")
            sys.exit(1)

        # Инициализируем бота
        self.bot = self._init_bot()

        # Инициализируем диспетчер
        storage = MemoryStorage()
        self.dp = Dispatcher(storage=storage)

        # Передаем clip_model в диспетчер (dependency injection)
        self.dp["clip_model"] = self.clip_model

        # Регистрируем маршруты
        self.dp.include_router(router)

        logger.info("✅ Приложение инициализировано")

    def _init_bot(self) -> Bot:
        """Инициализирует Telegram бота с учетом прокси"""
        bot_token = os.getenv("BOT_TOKEN")
        if not bot_token:
            logger.critical("❌ BOT_TOKEN не установлен в .env файле!")
            sys.exit(1)

        logger.info("🔐 BOT_TOKEN загружен из .env")

        # Инициализация Bot с поддержкой прокси
        proxy_config = self.config.get('proxy', {})
        proxy_url = proxy_config.get('url')
        proxy_enabled = proxy_config.get('enabled', False)

        if proxy_enabled and proxy_url:
            logger.info(f"🌐 Используется прокси: {proxy_url}")
            sess = AiohttpSession(proxy=proxy_url)
            return Bot(token=bot_token, session=sess)
        else:
            logger.info("🌐 Прокси отключен")
            return Bot(token=bot_token)

    async def run(self):
        """Запускает бота"""
        try:
            environment = self.config.get('environment', 'development')
            logger.info(f"🚀 Запуск бота в режиме: {environment}")

            # Очищаем очередь
            await self.bot.delete_webhook(drop_pending_updates=True)

            # Запускаем polling
            await self.dp.start_polling(
                self.bot,
                allowed_updates=self.dp.resolve_used_update_types()
            )

        except Exception as e:
            logger.critical(f"Критическая ошибка в основном цикле: {e}")
            raise
        finally:
            await self.bot.session.close()


async def main():
    """Точка входа приложения"""
    app = BotApp()
    await app.run()


if __name__ == "__main__":
    try:
        import asyncio
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("⏹️ Бот остановлен пользователем")
    except Exception as e:
        logger.critical(f"Ошибка запуска: {e}")
        sys.exit(1)
