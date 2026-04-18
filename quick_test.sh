#!/bin/bash
# Быстрый старт для тестирования на Linux/Mac
# Максимально легкий и простой способ

echo ""
echo "════════════════════════════════════════════════════════════"
echo "🚀 БЫСТРЫЙ СТАРТ ТЕСТИРОВАНИЯ - LINUX/MAC"
echo "════════════════════════════════════════════════════════════"
echo ""

# Проверяем Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 не установлен"
    echo "Установите: sudo apt-get install python3 python3-pip"
    exit 1
fi

# Проверяем наличие .venv
if [ ! -d ".venv" ]; then
    echo "📦 Создаю виртуальное окружение..."
    python3 -m venv .venv
    if [ $? -ne 0 ]; then
        echo "❌ Ошибка при создании .venv"
        exit 1
    fi
fi

# Активируем виртуальное окружение
echo "🔧 Активирую окружение..."
source .venv/bin/activate

# Проверяем зависимости
echo "📚 Проверяю зависимости..."
if ! python -c "import loguru" 2>/dev/null; then
    echo "⏳ Устанавливаю зависимости (первый раз долго)..."
    pip install -q --upgrade pip
    pip install -q -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Ошибка при установке зависимостей"
        exit 1
    fi
    echo "✅ Зависимости установлены"
fi

# Проверяем .env файл
if [ ! -f ".env" ]; then
    echo "⚠️  Файл .env не найден"
    echo "📝 Создаю .env из примера..."
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo "✅ Создан .env файл"
        echo "⚠️  ВАЖНО: Отредактируйте .env и добавьте TELEGRAM_TOKEN"
    fi
fi

# Проверяем TELEGRAM_TOKEN
TOKEN=$(grep "TELEGRAM_TOKEN" .env | cut -d '=' -f 2)
if [ -z "$TOKEN" ] || [ "$TOKEN" = "" ]; then
    echo "❌ TELEGRAM_TOKEN не установлен в .env"
    echo "📝 Отредактируйте .env и добавьте:"
    echo "   TELEGRAM_TOKEN=ваш_токен_от_BotFather"
    exit 1
fi

# Создаем логи директорию
mkdir -p logs

echo ""
echo "════════════════════════════════════════════════════════════"
echo "✅ ВСЕ ПРОВЕРКИ ПРОЙДЕНЫ"
echo "════════════════════════════════════════════════════════════"
echo ""
echo "📋 Выбери вариант запуска:"
echo ""
echo "   [1] 🤖 Запустить бота"
echo "   [2] 🧪 Быстрый тест обработки изображений (без бота)"
echo "   [3] 🎨 Интерактивная демо (тест изображения)"
echo "   [4] 📊 Проверить конфигурацию"
echo ""

read -p "Введи номер (1-4): " choice

case $choice in
    1)
        echo ""
        echo "🤖 Запускаю бота..."
        echo ""
        python -m src.bot.app
        ;;
    2)
        echo ""
        echo "🧪 Запускаю тест обработки изображений..."
        echo ""
        python test_quick.py
        ;;
    3)
        echo ""
        echo "🎨 Запускаю интерактивную демо..."
        echo ""
        python test_demo.py
        ;;
    4)
        echo ""
        echo "📊 Проверяю конфигурацию..."
        echo ""
        python -c "from src.utils.config import load_config; c=load_config(); print(f'✅ Model: {c[\"model\"][\"id\"]}\n✅ Device: {c[\"model\"][\"device\"]}\n✅ Items: {len(c[\"items\"])}')"
        ;;
    *)
        echo "❌ Неверный выбор"
        exit 1
        ;;
esac

