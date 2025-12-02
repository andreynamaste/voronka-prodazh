#!/bin/bash

echo "🚀 Запуск веб-воронки продаж..."
echo ""

# Проверка Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 не установлен!"
    exit 1
fi

echo "✅ Python найден: $(python3 --version)"

# Проверка зависимостей
if ! python3 -c "import flask" &> /dev/null; then
    echo "⚠️  Зависимости не установлены"
    echo "Устанавливаю зависимости..."
    pip3 install -r requirements.txt
fi

echo "✅ Зависимости установлены"
echo ""
echo "🌐 Запускаю веб-сервер..."
echo "📍 Воронка доступна по адресу: http://localhost:5000/voronka"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Запуск приложения
python3 app.py

