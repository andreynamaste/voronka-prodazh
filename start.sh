#!/bin/bash

echo "🚀 Запуск Telegram бота воронки продаж..."
echo ""

# Проверка Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 не установлен!"
    echo "Установите Python 3.8 или выше"
    exit 1
fi

echo "✅ Python найден: $(python3 --version)"

# Проверка config.py
if [ ! -f "config.py" ]; then
    echo "❌ Файл config.py не найден!"
    echo "Создайте его на основе config.example.py:"
    echo "  cp config.example.py config.py"
    echo "И заполните своими данными"
    exit 1
fi

echo "✅ Конфигурация найдена"

# Проверка зависимостей
if ! python3 -c "import telegram" &> /dev/null; then
    echo "⚠️  Зависимости не установлены"
    echo "Устанавливаю зависимости..."
    pip3 install -r requirements.txt
fi

echo "✅ Зависимости установлены"
echo ""
echo "🤖 Запускаю бота..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Запуск бота
python3 bot.py

