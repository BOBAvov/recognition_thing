# -*- coding: utf-8 -*-
"""
Интерактивная демо - тестирование с реальным изображением
"""

import asyncio
from pathlib import Path
from PIL import Image
import sys

sys.path.insert(0, '.')

from src.utils.image_handler import download_and_open_image
from src.models.clip_model import ItemRecognition
from src.utils.config import load_config


async def main():
    """Интерактивная демо"""

    print("\n" + "=" * 70)
    print("🎨 ИНТЕРАКТИВНАЯ ДЕМО - ТЕСТИРОВАНИЕ ИЗОБРАЖЕНИЙ")
    print("=" * 70 + "\n")

    try:
        # Загружаем конфигурацию
        print("📚 Загружаю конфигурацию...")
        config = load_config()
        print(f"   ✅ Готово\n")

        # Инициализируем модель
        print("🤖 Инициализирую CLIP модель...")
        clip_model = ItemRecognition(config)
        print("   ✅ Готово\n")

        # Интерактивный цикл
        while True:
            print("=" * 70)
            print("📋 Опции:")
            print("   [1] 📸 Загрузить изображение с диска")
            print("   [2] 🎨 Создать тестовое изображение")
            print("   [3] 📋 Показать категории")
            print("   [4] ❌ Выход")
            print("=" * 70)

            choice = input("\nВыбери опцию (1-4): ").strip()

            if choice == "1":
                # Загрузить изображение с диска
                image_path = input("🖼️  Введи путь к изображению: ").strip()

                if not Path(image_path).exists():
                    print(f"❌ Файл не найден: {image_path}\n")
                    continue

                try:
                    image = Image.open(image_path).convert("RGB")
                    print(f"✅ Изображение загружено: {image.size}\n")

                    # Классифицируем
                    print("⏳ Анализирую изображение...")
                    result = clip_model.classify_item(image)

                    # Выводим результат
                    print(f"\n✅ Результат: {result['label'].upper()}")
                    print(f"📊 Уверенность: {result['confidence']:.1%}")
                    print(f"✓ Распознано: {'ДА' if result['is_confident'] else 'НЕТ'}\n")

                    # Топ-5 результатов
                    print("📊 Топ-5 результатов:")
                    sorted_results = sorted(
                        result['all_results'].items(),
                        key=lambda x: x[1],
                        reverse=True
                    )[:5]

                    for idx, (label, conf) in enumerate(sorted_results, 1):
                        print(f"   {idx}. {label}: {conf:.1%}")

                    print()

                except Exception as e:
                    print(f"❌ Ошибка при обработке: {e}\n")

            elif choice == "2":
                # Создать тестовое изображение
                print("\n🎨 Выбери цвет:")
                print("   [1] Красный")
                print("   [2] Зеленый")
                print("   [3] Синий")
                print("   [4] Желтый")

                color_choice = input("Выбери цвет (1-4): ").strip()

                colors = {
                    "1": (255, 0, 0, "Красный"),
                    "2": (0, 255, 0, "Зеленый"),
                    "3": (0, 0, 255, "Синий"),
                    "4": (255, 255, 0, "Желтый"),
                }

                if color_choice not in colors:
                    print("❌ Неверный выбор\n")
                    continue

                color_rgb = colors[color_choice][:3]
                color_name = colors[color_choice][3]

                # Создаем изображение
                test_image = Image.new('RGB', (224, 224), color=color_rgb)

                print(f"\n✅ Тестовое {color_name} изображение создано")
                print("⏳ Анализирую...")

                # Классифицируем
                result = clip_model.classify_item(test_image)

                # Выводим результат
                print(f"\n✅ Результат: {result['label'].upper()}")
                print(f"📊 Уверенность: {result['confidence']:.1%}")
                print(f"✓ Распознано: {'ДА' if result['is_confident'] else 'НЕТ'}\n")

            elif choice == "3":
                # Показать категории
                print(f"\n📋 Доступные категории ({len(config['items'])}):\n")
                for i, item in enumerate(config['items'], 1):
                    print(f"   {i}. {item}")
                print()

            elif choice == "4":
                # Выход
                print("\n👋 До свидания!\n")
                break

            else:
                print("❌ Неверный выбор\n")

    except KeyboardInterrupt:
        print("\n\n👋 Программа прервана пользователем\n")
    except Exception as e:
        print(f"\n❌ ОШИБКА: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())

