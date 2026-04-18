#!/bin/bash
# Скрипт быстрого старта бота на Linux/Mac

echo ""
echo "===================================="
echo "  Lost Item Recognition Bot"
echo "  Быстрый старт"
echo "===================================="
echo ""

# Проверяем наличие .env файла
if [ ! -f ".env" ]; then
    echo "❌ Файл .env не найден!"
    echo ""
    echo "Копирую .env.example в .env..."
    cp .env.example .env
    echo ""
    echo "⚠️  ВНИМАНИЕ! Отредактируй файл .env и установи BOT_TOKEN"
    echo ""
    exit 1
fi

echo "✅ Файл .env найден"
echo ""

# Проверяем Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python не установлен!"
    exit 1
fi

echo "✅ Python установлен: $(python3 --version)"

# Создаём виртуальное окружение если его нет
if [ ! -d "venv" ]; then
    echo ""
    echo "📦 Создаю виртуальное окружение..."
    python3 -m venv venv
    echo "✅ Виртуальное окружение создано"
fi

# Активируем виртуальное окружение
source venv/bin/activate

# Обновляем pip
echo ""
echo "📦 Обновляю pip..."
python -m pip install --upgrade pip -q

# Устанавливаем зависимости
echo ""
echo "📥 Устанавливаю зависимости..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Ошибка при установке зависимостей!"
    exit 1
fi

# Создаём директорию для логов
mkdir -p logs

echo ""
echo "===================================="
echo "   ✅ Всё готово!"
echo "===================================="
echo ""
echo "🚀 Запускаю бота..."
echo ""

python main.py

