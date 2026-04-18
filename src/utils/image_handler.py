# -*- coding: utf-8 -*-
"""
Image processing utilities
Утилиты обработки изображений
"""

from io import BytesIO
from PIL import Image
from loguru import logger
from typing import Union


async def download_and_open_image(downloaded_file: Union[BytesIO, bytes]) -> Image.Image:
    """
    Открывает изображение из BytesIO или bytes объекта

    Args:
        downloaded_file: BytesIO или bytes объект с данными изображения

    Returns:
        PIL Image объект (RGB формат)

    Raises:
        ValueError: если переданы некорректные данные
        Exception: если не удалось открыть изображение
    """
    try:
        # Конвертируем в BytesIO если это байты
        if isinstance(downloaded_file, bytes):
            image_data = BytesIO(downloaded_file)
        elif isinstance(downloaded_file, BytesIO):
            image_data = downloaded_file
        else:
            raise ValueError(f"Неподдерживаемый тип данных: {type(downloaded_file)}")

        # Переходим в начало файла
        image_data.seek(0)

        # Открываем изображение и конвертируем в RGB
        image = Image.open(image_data).convert("RGB")

        logger.info(f"✅ Изображение загружено: размер {image.size}, формат RGB")
        return image

    except Exception as e:
        logger.error(f"❌ Ошибка при открытии изображения: {e}", exc_info=True)
        raise
