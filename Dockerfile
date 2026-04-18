# Используем слим образ для минимального размера
FROM python:3.9-slim

LABEL maintainer="vova"
LABEL description="Lost Item Recognition Bot - CLIP based item detection"

# Устанавливаем рабочую директорию
WORKDIR /app

# Устанавливаем необходимые системные зависимости для torch и других library
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Копируем и устанавливаем зависимости Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем исходный код
COPY . .

# Создаём директорию для логов
RUN mkdir -p /app/logs

# Переменные окружения по умолчанию (переопределяются через .env)
ENV ENVIRONMENT=production
ENV DEVICE=cpu
ENV LOG_LEVEL=INFO

# Проверяем, что основные модули загружаются
RUN python -c "import torch; import transformers; print('✅ Все зависимости в порядке')"

# Запуск бота
CMD ["python", "main.py"]

