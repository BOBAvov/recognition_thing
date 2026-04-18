# Lost Item Recognition Bot

Телеграм-бот для распознавания потеряных вещей с помощью AI модели CLIP.

## ✨ Возможности

- 🤖 Распознавание вещей через CLIP модель
- 📸 Поддержка изображений
- 🎯 Высокая точность классификации
- 🚀 Простой и быстрый запуск
- 📦 Docker поддержка
- ⚙️ Гибкая конфигурация через .env
- 📊 Логирование всех операций

## 🚀 Быстрый старт

### Windows

```bash
start.bat
```

### Linux/Mac

```bash
chmod +x start.sh
./start.sh
```

### Docker

```bash
docker-compose up
```

Подробнее смотри [DEPLOY.md](DEPLOY.md)

## 📋 Требования

- Python 3.9+
- 4GB RAM (рекомендуется)
- 2GB свободного места на диске (для модели)

## 🔧 Конфигурация

Скопируй `.env.example` в `.env` и установи параметры:

```bash
# Telegram Bot Token
BOT_TOKEN=your_token_here

# Модель CLIP
MODEL_ID=openai/clip-vit-base-patch32

# Устройство: cuda (GPU) или cpu
DEVICE=cpu

# Порог уверенности (0-1)
THRESHOLD=0.25

# Логирование
LOG_LEVEL=INFO

# Окружение: development, production
ENVIRONMENT=development
```

## 📂 Структура проекта

```
.
├── main.py                 # Основной код бота
├── requirements.txt        # Зависимости Python
├── Dockerfile             # Docker конфигурация
├── docker-compose.yml     # Docker Compose (разработка)
├── docker-compose.prod.yml # Docker Compose (production)
├── .env.example           # Пример конфигурации
├── .gitignore             # Исключения Git
├── start.bat              # Скрипт запуска (Windows)
├── start.sh               # Скрипт запуска (Linux/Mac)
├── DEPLOY.md              # Инструкция deploy
└── README.md              # Этот файл
```

## 🐛 Решение проблем

### "BOT_TOKEN не установлен"

Убедись что в файле `.env` установлен правильный BOT_TOKEN.

### "CUDA out of memory"

Используй `DEVICE=cpu` в `.env` вместо cuda.

### Модель загружается долго

Это нормально при первом запуске. Модель кэшируется в `~/.cache/`.

## 📚 API команды

- `/start` - Начать работу с ботом
- `/help` - Справка по использованию
- `/list` - Список доступных категорий
- `/recognize` - Начать распознавание

Или просто отправь фото, и бот начнёт распознавание.

## 🌍 Deploy на сервер

Смотри подробную инструкцию в [DEPLOY.md](DEPLOY.md)

Быстрый старт на слабом сервере:

```bash
# 1. Клонируй репо
git clone <url> search_bot
cd search_bot

# 2. Настрой .env
cp .env.example .env
nano .env  # установи BOT_TOKEN

# 3. Запусти на production
docker-compose -f docker-compose.prod.yml up -d
```

## 🎯 Оптимизация

Бот оптимизирован для слабого сервера (4CPU + 4GB RAM):

- ✅ Используется slim образ Python
- ✅ CPU inference вместо GPU
- ✅ Ограничение памяти в docker-compose.prod.yml
- ✅ Логирование с ротацией файлов

## 📝 Лицензия

MIT

## 👤 Автор

vova

---

**Помощь:** Если возникли вопросы, проверь DEPLOY.md или посмотри логи:

```bash
# Локально
tail -f logs/bot.log

# Docker
docker-compose logs -f
```
    echo Копирую .env.example в .env...
    copy .env.example .env
    echo.
    echo ⚠️  ВНИМАНИЕ! Отредактируй файл .env и установи BOT_TOKEN
    echo.
    pause
    exit /b 1
)

echo ✅ Файл .env найден
echo.

REM Проверяем Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python не установлен или не в PATH!
    pause
    exit /b 1
)

echo ✅ Python установлен

REM Создаём виртуальное окружение если его нет
if not exist "venv" (
    echo.
    echo 📦 Создаю виртуальное окружение...
    python -m venv venv
    echo ✅ Виртуальное окружение создано
)

REM Активируем виртуальное окружение
call venv\Scripts\activate.bat

REM Обновляем pip
echo.
echo 📦 Обновляю pip...
python -m pip install --upgrade pip -q

REM Устанавливаем зависимости
echo.
echo 📥 Устанавливаю зависимости...
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo ❌ Ошибка при установке зависимостей!
    pause
    exit /b 1
)

REM Создаём директорию для логов
if not exist "logs" (
    mkdir logs
)

echo.
echo ====================================
echo   ✅ Всё готово!
echo ====================================
echo.
echo 🚀 Запускаю бота...
echo.

python main.py

pause
@echo off
REM Скрипт быстрого старта бота на Windows

echo.
echo ====================================
echo   Lost Item Recognition Bot
echo   Быстрый старт
echo ====================================
echo.

REM Проверяем наличие .env файла
if not exist ".env" (
    echo ❌ Файл .env не найден!
    echo.

