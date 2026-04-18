# -*- coding: utf-8 -*-
"""
Быстрый тест обработки изображений
Не требует Telegram бота, только Python
"""

import asyncio
from io import BytesIO
from PIL import Image
import sys

sys.path.insert(0, '.')

from src.utils.image_handler import download_and_open_image
from src.models.clip_model import ItemRecognition
from src.utils.config import load_config


async def main():
    """Быстрый тест всей цепочки обработки"""

    print("\n" + "=" * 70)
    print("🧪 БЫСТРЫЙ ТЕСТ ОБРАБОТКИ ИЗОБРАЖЕНИЙ")
    print("=" * 70 + "\n")

    try:
        # Загружаем конфигурацию
        print("📚 Загружаю конфигурацию...")
        config = load_config()
        print(f"   ✅ Model: {config['model']['id']}")
        print(f"   ✅ Device: {config['model']['device']}")
        print(f"   ✅ Items: {len(config['items'])}\n")

        # Инициализируем модель (может быть долго первый раз)
        print("🤖 Инициализирую CLIP модель...")
        clip_model = ItemRecognition(config)
        print("   ✅ Модель готова\n")

        # Создаем тестовые изображения
        test_images = [
            ('red', 'Красное изображение'),
            ('green', 'Зеленое изображение'),
            ('blue', 'Синее изображение'),
        ]

        print("🎨 Тестирую обработку изображений:\n")

        for color_name, description in test_images:
            print(f"   📝 Тест: {description}")

            # Создаем тестовое изображение
            color_map = {'red': (255, 0, 0), 'green': (0, 255, 0), 'blue': (0, 0, 255)}
            test_image = Image.new('RGB', (224, 224), color=color_map[color_name])

            # Конвертируем в BytesIO
            img_bytes_io = BytesIO()
            test_image.save(img_bytes_io, format='PNG')
            img_bytes_io.seek(0)

            # Обрабатываем
            processed_image = await download_and_open_image(img_bytes_io)

            # Классифицируем
            result = clip_model.classify_item(processed_image)

            print(f"      🎯 Результат: {result['label']}")
            print(f"      📊 Уверенность: {result['confidence']:.1%}")
            print(f"      ✅ Статус: {'Распознано' if result['is_confident'] else 'Не уверен'}\n")

        print("=" * 70)
        print("✅ ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО!")
        print("=" * 70 + "\n")

        print("💡 Что дальше:")
        print("   1. Запустить бота: quick_test.bat (Windows) или quick_test.sh (Linux)")
        print("   2. Выбрать опцию [1]")
        print("   3. Отправить боту изображение\n")

    except Exception as e:
        print(f"\n❌ ОШИБКА: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())

