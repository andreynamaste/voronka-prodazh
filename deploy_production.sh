#!/bin/bash

echo "🚀 Деплой воронки на production сервер"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Остановка старой версии
echo "⏹  Остановка старой версии..."
pkill -f "gunicorn.*app:app" || true
sleep 2

# Установка зависимостей
echo "📦 Установка зависимостей..."
pip3 install -r requirements.txt

# Запуск через Gunicorn
echo "🚀 Запуск Gunicorn..."
gunicorn --bind 127.0.0.1:5000 \
         --workers 4 \
         --worker-class sync \
         --timeout 120 \
         --access-logfile logs/access.log \
         --error-logfile logs/error.log \
         --daemon \
         wsgi:app

echo ""
echo "✅ Воронка запущена!"
echo "📍 Настройте Nginx для проксирования на http://127.0.0.1:5000"
echo ""
echo "Команды:"
echo "  Проверить статус: ps aux | grep gunicorn"
echo "  Остановить: pkill -f gunicorn"
echo "  Логи: tail -f logs/access.log"

