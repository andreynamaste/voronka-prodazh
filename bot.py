#!/usr/bin/env python3
"""
Telegram бот для воронки продаж услуги по автоматизации
"""

import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
    MessageHandler,
    filters
)
import asyncio

# Импорт конфигурации
try:
    from config import *
except ImportError:
    print("❌ Ошибка: Создайте файл config.py на основе config.example.py")
    exit(1)

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Состояния пользователя в воронке
USER_STATES = {}

class FunnelStages:
    """Этапы воронки продаж"""
    START = "start"
    VIDEO_1 = "video_1"
    VIDEO_2 = "video_2"
    VIDEO_3 = "video_3"
    PRESENTATION = "presentation"
    OFFER = "offer"
    CONSULTATION = "consultation"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start - начало воронки"""
    user = update.effective_user
    user_id = user.id
    
    # Сохраняем состояние пользователя
    USER_STATES[user_id] = FunnelStages.START
    
    logger.info(f"Новый пользователь: {user.first_name} (ID: {user_id})")
    
    # Приветственное сообщение
    welcome_text = f"""
👋 Привет, {user.first_name}!

Рад видеть тебя здесь! 

Я помогу тебе узнать, как автоматизация может изменить твой бизнес и освободить твоё время.

🎯 Что тебя ждёт:
✅ Реальные кейсы автоматизации
✅ Пошаговый план внедрения
✅ Готовые решения для твоего бизнеса

Готов начать?
"""
    
    keyboard = [
        [InlineKeyboardButton("🚀 Да, начнём!", callback_data="video_1")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(welcome_text, reply_markup=reply_markup)


async def send_video_1(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Отправка первого видео"""
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    
    USER_STATES[user_id] = FunnelStages.VIDEO_1
    
    text = """
📹 Видео #1: Что такое автоматизация и зачем она нужна

В этом видео ты узнаешь:
• Как автоматизация экономит 20+ часов в неделю
• Какие процессы можно автоматизировать прямо сейчас
• Реальный кейс: как один предприниматель увеличил прибыль на 40%

Смотри видео и возвращайся!
"""
    
    keyboard = [
        [InlineKeyboardButton("📺 Смотреть видео", url=VIDEO_1_URL)],
        [InlineKeyboardButton("✅ Посмотрел, дальше!", callback_data="video_2")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(text, reply_markup=reply_markup)


async def send_video_2(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Отправка второго видео"""
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    
    USER_STATES[user_id] = FunnelStages.VIDEO_2
    
    text = """
📹 Видео #2: Пошаговый план автоматизации

Отлично! Идём дальше 💪

В этом видео:
• 5 шагов к полной автоматизации бизнеса
• Какие инструменты использовать (бесплатные и платные)
• Как не потратить деньги впустую

Это видео изменит твой взгляд на бизнес-процессы!
"""
    
    keyboard = [
        [InlineKeyboardButton("📺 Смотреть видео", url=VIDEO_2_URL)],
        [InlineKeyboardButton("✅ Посмотрел, дальше!", callback_data="video_3")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(text, reply_markup=reply_markup)


async def send_video_3(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Отправка третьего видео"""
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    
    USER_STATES[user_id] = FunnelStages.VIDEO_3
    
    text = """
📹 Видео #3: Ошибки при автоматизации

Ты уже на финишной прямой! 🔥

В этом видео:
• ТОП-7 ошибок, которые убивают автоматизацию
• Как избежать потери денег и времени
• Чек-лист готовности к автоматизации

После этого видео у тебя будет полная картина!
"""
    
    keyboard = [
        [InlineKeyboardButton("📺 Смотреть видео", url=VIDEO_3_URL)],
        [InlineKeyboardButton("✅ Посмотрел, что дальше?", callback_data="presentation")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(text, reply_markup=reply_markup)


async def send_presentation(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Презентация услуги"""
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    
    USER_STATES[user_id] = FunnelStages.PRESENTATION
    
    text = """
🎯 Отлично! Теперь ты знаешь всё об автоматизации

Но есть проблема...

❌ Самостоятельное внедрение занимает месяцы
❌ Легко допустить критические ошибки
❌ Нужны технические знания

✅ Решение: Я сделаю это за тебя!

🚀 Моя услуга "Автоматизация под ключ":

📦 Что входит:
• Аудит текущих процессов
• Разработка стратегии автоматизации
• Настройка всех систем и интеграций
• Обучение команды
• Поддержка 3 месяца

💰 Результат:
✅ Экономия 20+ часов в неделю
✅ Снижение ошибок на 90%
✅ Рост прибыли на 30-50%

Смотри презентацию с реальными кейсами!
"""
    
    keyboard = [
        [InlineKeyboardButton("📊 Смотреть презентацию", url=PRESENTATION_VIDEO_URL)],
        [InlineKeyboardButton("💎 Хочу автоматизацию!", callback_data="offer")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(text, reply_markup=reply_markup)


async def send_offer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Финальное предложение"""
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    
    USER_STATES[user_id] = FunnelStages.OFFER
    
    text = f"""
🎉 Отличное решение!

💎 Услуга "Автоматизация под ключ"
Цена: {SERVICE_PRICE}

🎁 БОНУС при заказе сегодня:
✅ Дополнительная консультация (стоимость 10000 руб)
✅ Шаблоны документов для автоматизации
✅ Доступ в закрытый чат с экспертами

⏰ Специальная цена действует 24 часа!

Что дальше?
"""
    
    keyboard = [
        [InlineKeyboardButton("💳 Оплатить сейчас", url=PAYMENT_LINK)],
        [InlineKeyboardButton("📞 Записаться на консультацию", callback_data="consultation")],
        [InlineKeyboardButton("❓ Задать вопрос", callback_data="ask_question")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(text, reply_markup=reply_markup)


async def send_consultation(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Запись на консультацию"""
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    
    USER_STATES[user_id] = FunnelStages.CONSULTATION
    
    text = """
📞 Бесплатная консультация

На консультации мы:
✅ Разберём твой бизнес
✅ Найдём точки роста
✅ Составим план автоматизации
✅ Ответим на все вопросы

Длительность: 30-40 минут

Выбери удобное время!
"""
    
    keyboard = [
        [InlineKeyboardButton("📅 Выбрать время", url=CONSULTATION_LINK)],
        [InlineKeyboardButton("💎 Сразу купить услугу", url=PAYMENT_LINK)],
        [InlineKeyboardButton("⬅️ Назад", callback_data="offer")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(text, reply_markup=reply_markup)


async def ask_question(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка вопросов"""
    query = update.callback_query
    await query.answer()
    
    text = """
❓ Задай свой вопрос

Напиши мне свой вопрос, и я отвечу в течение часа!

Также ты можешь:
"""
    
    keyboard = [
        [InlineKeyboardButton("📞 Записаться на консультацию", callback_data="consultation")],
        [InlineKeyboardButton("💎 Купить услугу", url=PAYMENT_LINK)],
        [InlineKeyboardButton("⬅️ Назад", callback_data="offer")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(text, reply_markup=reply_markup)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка текстовых сообщений (вопросов)"""
    user = update.effective_user
    user_id = user.id
    message_text = update.message.text
    
    # Уведомление администратора о вопросе
    admin_notification = f"""
📩 Новый вопрос от пользователя!

👤 Пользователь: {user.first_name} {user.last_name or ''}
🆔 ID: {user_id}
📱 Username: @{user.username or 'нет'}

💬 Вопрос:
{message_text}
"""
    
    try:
        await context.bot.send_message(chat_id=ADMIN_ID, text=admin_notification)
    except Exception as e:
        logger.error(f"Ошибка отправки уведомления админу: {e}")
    
    # Ответ пользователю
    response = """
✅ Спасибо за вопрос!

Я получил твоё сообщение и отвечу в ближайшее время.

А пока можешь:
"""
    
    keyboard = [
        [InlineKeyboardButton("📞 Записаться на консультацию", callback_data="consultation")],
        [InlineKeyboardButton("💎 Купить услугу", url=PAYMENT_LINK)],
        [InlineKeyboardButton("🔄 Пересмотреть материалы", callback_data="video_1")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(response, reply_markup=reply_markup)


async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Статистика для администратора"""
    user_id = update.effective_user.id
    
    if user_id != ADMIN_ID:
        await update.message.reply_text("❌ У вас нет доступа к этой команде")
        return
    
    # Подсчёт пользователей по этапам
    stats_text = "📊 Статистика воронки:\n\n"
    
    stage_counts = {}
    for uid, stage in USER_STATES.items():
        stage_counts[stage] = stage_counts.get(stage, 0) + 1
    
    stats_text += f"👥 Всего пользователей: {len(USER_STATES)}\n\n"
    
    stage_names = {
        FunnelStages.START: "🚀 Начало",
        FunnelStages.VIDEO_1: "📹 Видео 1",
        FunnelStages.VIDEO_2: "📹 Видео 2",
        FunnelStages.VIDEO_3: "📹 Видео 3",
        FunnelStages.PRESENTATION: "📊 Презентация",
        FunnelStages.OFFER: "💎 Предложение",
        FunnelStages.CONSULTATION: "📞 Консультация",
    }
    
    for stage, name in stage_names.items():
        count = stage_counts.get(stage, 0)
        stats_text += f"{name}: {count}\n"
    
    await update.message.reply_text(stats_text)


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик всех кнопок"""
    query = update.callback_query
    data = query.data
    
    # Маршрутизация по callback_data
    handlers = {
        "video_1": send_video_1,
        "video_2": send_video_2,
        "video_3": send_video_3,
        "presentation": send_presentation,
        "offer": send_offer,
        "consultation": send_consultation,
        "ask_question": ask_question,
    }
    
    handler = handlers.get(data)
    if handler:
        await handler(update, context)
    else:
        await query.answer("Неизвестная команда")


def main():
    """Запуск бота"""
    print("🤖 Запуск бота...")
    
    # Создание приложения
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Регистрация обработчиков
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("stats", stats))
    application.add_handler(CallbackQueryHandler(button_callback))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Запуск бота
    print("✅ Бот успешно запущен!")
    print("📊 Используйте /stats для просмотра статистики")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
