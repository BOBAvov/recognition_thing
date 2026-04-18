# -*- coding: utf-8 -*-
"""
Telegram Bot handlers
Обработчики Telegram бота
"""

from aiogram import Router, Bot
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from loguru import logger

from src.models.clip_model import ItemRecognition
from src.utils.image_handler import download_and_open_image

# Маршрутизатор
router = Router()


class RecognitionStates(StatesGroup):
    """Состояния FSM для бота"""
    waiting_for_image = State()


# ============================================================================
# КОМАНДЫ
# ============================================================================

@router.message(Command("start"))
async def start_command(message: Message, state: FSMContext):
    """Команда /start - приветствие"""
    logger.info(f"👤 Пользователь {message.from_user.id} запустил бота")

    await message.answer(
        "🎯 <b>Добро пожаловать в бот распознавания предметов!</b>\n\n"
        "Отправь мне фото предмета, и я попробую его распознать.\n\n"
        "<b>Доступные команды:</b>\n"
        "• /help - справка\n"
        "• /recognize - начать распознавание\n"
        "• /list - список категорий",
        parse_mode="HTML"
    )


@router.message(Command("help"))
async def help_command(message: Message, clip_model: ItemRecognition):
    """Команда /help - справка"""
    await message.answer(
        "<b>ℹ️ Как использовать бота:</b>\n\n"
        "1️⃣ Используй /recognize или просто отправь фото\n"
        "2️⃣ Бот проанализирует изображение с помощью AI\n"
        "3️⃣ Получишь результат с вероятностью\n\n"
        "<b>⚙️ Конфигурация:</b>\n"
        f"• Модель: <code>{clip_model.model_id}</code>\n"
        f"• Устройство: <code>{clip_model.device.upper()}</code>\n"
        f"• Порог уверенности: <code>{clip_model.threshold:.0%}</code>",
        parse_mode="HTML"
    )


@router.message(Command("list"))
async def list_command(message: Message, clip_model: ItemRecognition):
    """Команда /list - показать доступные категории"""
    categories = "\n".join([f"• {item}" for item in clip_model.item_labels])

    await message.answer(
        f"📋 <b>Доступные категории ({len(clip_model.item_labels)}):</b>\n\n{categories}",
        parse_mode="HTML"
    )


@router.message(Command("recognize"))
async def recognize_command(message: Message, state: FSMContext):
    """Команда /recognize - начать распознавание"""
    await message.answer("📸 Отправь мне фото предмета для анализа:")
    await state.set_state(RecognitionStates.waiting_for_image)


# ============================================================================
# ОБРАБОТКА ИЗОБРАЖЕНИЙ
# ============================================================================

@router.message(RecognitionStates.waiting_for_image)
async def process_image(
    message: Message,
    state: FSMContext,
    bot: Bot,
    clip_model: ItemRecognition
):
    """Обработка и классификация изображения"""
    try:
        # Проверка наличия фото
        if not message.photo:
            await message.answer("❌ Пожалуйста, отправь именно фото!")
            return

        # Показываем статус обработки
        processing_msg = await message.answer("⏳ Анализирую изображение...")

        # Скачиваем фото (получаем BytesIO объект)
        photo = message.photo[-1]  # Берём фото в лучшем качестве
        file_info = await bot.get_file(photo.file_id)
        downloaded_file = await bot.download_file(file_info.file_path)

        # Конвертируем в байты для правильной обработки
        image_bytes = downloaded_file.getvalue() if hasattr(downloaded_file, 'getvalue') else downloaded_file

        # Открываем изображение
        image = await download_and_open_image(image_bytes)

        # Классифицируем с помощью CLIP
        result = clip_model.classify_item(image)

        # Формируем основной ответ
        await processing_msg.delete()
        response = _format_recognition_result(result)
        await message.answer(response, parse_mode="HTML")

        logger.info(
            f"✅ Классификация успешна: {result['label']} "
            f"(уверенность {result['confidence']:.1%})"
        )

    except Exception as e:
        logger.error(f"❌ Ошибка при обработке изображения: {e}", exc_info=True)
        await message.answer(
            f"❌ <b>Ошибка при обработке:</b>\n<code>{str(e)}</code>",
            parse_mode="HTML"
        )

    finally:
        await state.clear()


@router.message()
async def default_handler(
    message: Message,
    state: FSMContext,
    bot: Bot,
    clip_model: ItemRecognition
):
    """Обработка всех остальных сообщений"""
    if message.photo:
        # Автоматически обрабатываем фото
        await state.set_state(RecognitionStates.waiting_for_image)
        # Вызываем process_image напрямую, передав все необходимые параметры
        await process_image(message, state, bot, clip_model)
    else:
        # Подсказка для пользователя
        await message.answer(
            "👋 Используй /help для справки или отправь фото для анализа",
            parse_mode="HTML"
        )


# ============================================================================
# ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
# ============================================================================

def _format_recognition_result(result: dict) -> str:
    """
    Форматирует результат классификации в красивое сообщение

    Args:
        result: dict с результатами от clip_model.classify_item()

    Returns:
        Отформатированная строка для Telegram
    """
    # Основной результат
    if result["is_confident"]:
        header = f"✅ <b>Распознано:</b> {result['label'].upper()}"
    else:
        header = f"❓ <b>Вероятное совпадение:</b> {result['label']}"

    confidence_line = f"🎯 <b>Уверенность:</b> {result['confidence']:.1%}"

    # Топ результаты
    sorted_results = sorted(
        result["all_results"].items(),
        key=lambda x: x[1],
        reverse=True
    )[:3]

    top_results = "📊 <b>Топ результаты:</b>\n"
    for idx, (label, confidence) in enumerate(sorted_results, 1):
        top_results += f"  {idx}. {label}: {confidence:.1%}\n"

    return f"{header}\n{confidence_line}\n\n{top_results}"
