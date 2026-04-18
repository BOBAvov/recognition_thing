@echo off
REM Быстрый старт для тестирования на Windows
REM Максимально легкий и простой способ

echo.
echo ════════════════════════════════════════════════════════════
echo 🚀 БЫСТРЫЙ СТАРТ ТЕСТИРОВАНИЯ - WINDOWS
echo ════════════════════════════════════════════════════════════
echo.

REM Проверяем наличие .venv
if not exist ".venv\" (
    echo 📦 Создаю виртуальное окружение...
    python -m venv .venv
    if errorlevel 1 (
        echo ❌ Ошибка при создании .venv
        echo Убедитесь, что Python установлен
        pause
        exit /b 1
    )
)

REM Активируем виртуальное окружение
echo 🔧 Активирую окружение...
call .venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ Ошибка при активации окружения
    pause
    exit /b 1
)

REM Проверяем зависимости
echo 📚 Проверяю зависимости...
pip show loguru >nul 2>&1
if errorlevel 1 (
    echo ⏳ Устанавливаю зависимости (первый раз долго)...
    pip install -q --upgrade pip
    pip install -q -r requirements.txt
    if errorlevel 1 (
        echo ❌ Ошибка при установке зависимостей
        pause
        exit /b 1
    )
    echo ✅ Зависимости установлены
)

REM Проверяем .env файл
if not exist ".env" (
    echo ⚠️  Файл .env не найден
    echo 📝 Создаю .env из примера...
    if exist ".env.example" (
        copy .env.example .env >nul
        echo ✅ Создан .env файл
        echo ⚠️  ВАЖНО: Отредактируйте .env и добавьте TELEGRAM_TOKEN
    )
)

REM Проверяем TELEGRAM_TOKEN
for /f "tokens=2 delims==" %%i in ('findstr /I "TELEGRAM_TOKEN" .env') do set TOKEN=%%i
if "%TOKEN%"=="" (
    echo ❌ TELEGRAM_TOKEN не установлен в .env
    echo 📝 Отредактируйте .env и добавьте:
    echo    TELEGRAM_TOKEN=ваш_токен_от_BotFather
    pause
    exit /b 1
)

REM Создаем логи директорию
if not exist "logs" mkdir logs

echo.
echo ════════════════════════════════════════════════════════════
echo ✅ ВСЕ ПРОВЕРКИ ПРОЙДЕНЫ
echo ════════════════════════════════════════════════════════════
echo.
echo 📋 Выбери вариант запуска:
echo.
echo   [1] 🤖 Запустить бота
echo   [2] 🧪 Быстрый тест обработки изображений (без бота)
echo   [3] 🎨 Интерактивная демо (тест изображения)
echo   [4] 📊 Проверить конфигурацию
echo.

set /p choice="Введи номер (1-4): "

if "%choice%"=="1" (
    echo.
    echo 🤖 Запускаю бота...
    echo.
    python -m src.bot.app
) else if "%choice%"=="2" (
    echo.
    echo 🧪 Запускаю тест обработки изображений...
    echo.
    python test_quick.py
) else if "%choice%"=="3" (
    echo.
    echo 🎨 Запускаю интерактивную демо...
    echo.
    python test_demo.py
) else if "%choice%"=="4" (
    echo.
    echo 📊 Проверяю конфигурацию...
    echo.
    python -c "from src.utils.config import load_config; c=load_config(); print(f'✅ Model: {c[\"model\"][\"id\"]}\n✅ Device: {c[\"model\"][\"device\"]}\n✅ Items: {len(c[\"items\"])}')"
) else (
    echo ❌ Неверный выбор
    pause
    exit /b 1
)

pause

