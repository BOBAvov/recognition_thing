    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - run: pip install -r requirements.txt
      - run: python -m py_compile main.py
```

---

## 🎯 Оптимизация для производства

### CPU Usage

- Используй `DEVICE=cpu` на слабом сервере
- Модель CLIP (vit-base-patch32) оптимальна по памяти

### Memory Usage

- Лимит: 2GB (production)
- Рабочая память: ~1.5GB
- Кэш моделей: ~0.5GB

### Масштабирование

Если нужно больше пользователей:

```bash
# Используй очередь (Redis + Celery)
# Или балансировщик нагрузки (nginx)
# Примеры будут добавлены позже
```

---

## 📞 Поддержка

Если возникли вопросы:
1. Проверь логи: `docker logs -f search_bot_prod`
2. Проверь .env конфигурацию
3. Убедись что BOT_TOKEN правильный

---

**Последнее обновление**: 2026-04-18
# Lost Item Recognition Bot - Deploy инструкция

## 🚀 Быстрый старт на локальной машине

### Вариант 1: Прямой запуск (без Docker)

```bash
# Windows
start.bat

# Linux/Mac
chmod +x start.sh
./start.sh
```

### Вариант 2: Docker

```bash
# Development
docker-compose up

# Production (слабый сервер)
docker-compose -f docker-compose.prod.yml up -d
```

---

## ⚙️ Конфигурация через .env

Скопируй `.env.example` в `.env` и отредактируй:

```bash
cp .env.example .env
```

**Обязательные параметры:**
- `BOT_TOKEN` - Твой Telegram Bot Token от @BotFather
- `DEVICE` - cuda (если GPU) или cpu
- `ENVIRONMENT` - development или production

---

## 🖥️ Deploy на слабый сервер (4CPU + 4GB RAM)

### Шаг 1: Подготовка сервера

```bash
# Установи Docker и Docker Compose
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Добавь пользователя в группу docker
sudo usermod -aG docker $USER
```

### Шаг 2: Загрузи проект

```bash
git clone <твой-репозиторий> search_bot
cd search_bot
```

### Шаг 3: Настрой .env

```bash
cp .env.example .env
nano .env  # Отредактируй BOT_TOKEN и другие параметры
```

### Шаг 4: Запусти на production

```bash
# Запуск в фоне с оптимизацией для слабого сервера
docker-compose -f docker-compose.prod.yml up -d

# Проверь статус
docker-compose -f docker-compose.prod.yml ps

# Просмотри логи
docker-compose -f docker-compose.prod.yml logs -f
```

### Шаг 5: Перезапуск при необходимости

```bash
# Перезапуск
docker-compose -f docker-compose.prod.yml restart

# Остановка
docker-compose -f docker-compose.prod.yml down

# Полная очистка (внимание!)
docker-compose -f docker-compose.prod.yml down -v
```

---

## 📊 Мониторинг ресурсов

```bash
# Проверь использование памяти
docker stats search_bot_prod

# Просмотри подробные логи
docker logs -f search_bot_prod

# Проверь здоровье контейнера
docker ps --format "table {{.Names}}\t{{.Status}}"
```

---

## 🔍 Тестирование

### Локально

```bash
# 1. Убедись, что .env правильно настроен
# 2. Запусти start.bat или start.sh
# 3. Напиши боту в Telegram /start
# 4. Отправь фото для тестирования
```

### На сервере

```bash
# 1. Проверь логи
docker-compose -f docker-compose.prod.yml logs

# 2. Если есть ошибки, проверь .env
# 3. Перезапусти контейнер
docker-compose -f docker-compose.prod.yml restart
```

---

## 🐛 Решение проблем

### Ошибка: "BOT_TOKEN не установлен"

```bash
# Проверь .env файл существует и имеет BOT_TOKEN
cat .env
```

### Память закончилась (OOMKilled)

```bash
# Уменьши лимиты в docker-compose.prod.yml
# Или используй режим cpu вместо cuda
```

### Модель загружается долго

```bash
# Это нормально при первом запуске (~2 мин)
# Модель кэшируется, второй запуск быстрее
# Проверь логи:
docker-compose -f docker-compose.prod.yml logs
```

---

## 📝 GitHub Deploy

### Подготовка репозитория

```bash
# 1. Убедись что .gitignore содержит:
#    - .env (не пушим секреты!)
#    - __pycache__/
#    - venv/
#    - logs/
#    - *.pth (модели)

# 2. Загрузи на GitHub
git add .
git commit -m "Initial commit: Lost Item Recognition Bot"
git push origin main
```

### GitHub Actions для CI/CD (опционально)

Создай `.github/workflows/test.yml`:

```yaml
name: Test Bot

on: [push, pull_request]

jobs:
  test:

