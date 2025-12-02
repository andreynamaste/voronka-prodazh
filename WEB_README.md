# 🌐 Веб-воронка продаж

## 📖 Описание

Веб-версия воронки продаж для услуги автоматизации. Работает по адресу: **https://2msp.webversy.top/voronka**

### ✨ Особенности

- ✅ Красивый современный дизайн
- ✅ Адаптивность (работает на телефонах)
- ✅ Плавные анимации
- ✅ Отслеживание действий пользователей
- ✅ Таймер обратного отсчёта
- ✅ Формы обратной связи
- ✅ Интеграция с YouTube видео
- ✅ Статистика и аналитика

## 🚀 Быстрый старт

### Локальный запуск (для разработки)

```bash
# 1. Установите зависимости
pip3 install -r requirements.txt

# 2. Настройте config.py
cp config.example.py config.py
nano config.py  # Заполните данные

# 3. Запустите сервер
python3 app.py
# ИЛИ
./start_web.sh

# 4. Откройте в браузере
http://localhost:5000/voronka
```

### Production деплой

См. подробную инструкцию в [DEPLOY_GUIDE.md](DEPLOY_GUIDE.md)

## 📁 Структура проекта

```
/public/
├── app.py                      # Flask приложение
├── wsgi.py                     # WSGI entry point
├── config.py                   # Конфигурация (создайте из example)
├── config.example.py           # Пример конфигурации
│
├── templates/                  # HTML шаблоны
│   ├── base.html              # Базовый шаблон
│   ├── start.html             # Начало воронки
│   ├── video1.html            # Видео #1
│   ├── video2.html            # Видео #2
│   ├── video3.html            # Видео #3
│   ├── presentation.html      # Презентация услуги
│   ├── offer.html             # Финальное предложение
│   └── consultation.html      # Запись на консультацию
│
├── static/                     # Статические файлы
│   ├── css/
│   │   └── style.css          # Стили
│   └── js/
│       └── main.js            # JavaScript
│
├── logs/                       # Логи (создастся автоматически)
│
├── start_web.sh               # Скрипт запуска (development)
├── deploy_production.sh       # Скрипт деплоя (production)
├── nginx.conf.example         # Пример конфигурации Nginx
└── WEB_README.md             # Этот файл
```

## 🎨 Настройка дизайна

### Цветовая схема

Основные цвета находятся в `/public/static/css/style.css`:

```css
/* Основной градиент */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);

/* Успех (зелёный) */
background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);

/* Опасность (красный) */
background: #ff4757;
```

Измените их под свой бренд!

### Изменение текстов

Все тексты находятся в HTML шаблонах (`/public/templates/`):

- `start.html` - Приветствие
- `video1.html` - Первое видео
- `video2.html` - Второе видео
- `video3.html` - Третье видео
- `presentation.html` - Презентация услуги
- `offer.html` - Финальное предложение
- `consultation.html` - Консультация

## 📊 Этапы воронки

1. **Начало** (`/voronka`) - Приветствие и введение
2. **Видео #1** (`/voronka/video1`) - Что такое автоматизация
3. **Видео #2** (`/voronka/video2`) - Пошаговый план
4. **Видео #3** (`/voronka/video3`) - Ошибки и подводные камни
5. **Презентация** (`/voronka/presentation`) - Ваша услуга
6. **Предложение** (`/voronka/offer`) - Продажа с бонусами
7. **Консультация** (`/voronka/consultation`) - Запись на встречу

## 🔌 API Endpoints

### POST /api/track
Отслеживание действий пользователя

```javascript
fetch('/api/track', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
        action: 'video1_completed'
    })
});
```

### POST /api/submit_question
Отправка вопроса/заявки

```javascript
fetch('/api/submit_question', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
        name: 'Иван',
        email: 'ivan@example.com',
        phone: '+79991234567',
        question: 'Сколько стоит?'
    })
});
```

### GET /admin/stats
Статистика воронки (базовая)

```bash
curl http://localhost:5000/admin/stats
```

Ответ:
```json
{
    "total_users": 150,
    "by_stage": {
        "video1": 120,
        "video2": 90,
        "video3": 60,
        "presentation": 40,
        "offer": 20,
        "consultation": 10
    }
}
```

## 📈 Аналитика

### Встроенная аналитика

Базовая аналитика доступна через `/admin/stats`.

### Интеграция с Google Analytics

Добавьте в `templates/base.html` перед `</head>`:

```html
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_MEASUREMENT_ID');
</script>
```

### Интеграция с Яндекс.Метрика

Добавьте в `templates/base.html` перед `</head>`:

```html
<!-- Yandex.Metrika counter -->
<script type="text/javascript">
   (function(m,e,t,r,i,k,a){m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
   m[i].l=1*new Date();k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)})
   (window, document, "script", "https://mc.yandex.ru/metrika/tag.js", "ym");
   ym(COUNTER_ID, "init", {
        clickmap:true,
        trackLinks:true,
        accurateTrackBounce:true,
        webvisor:true
   });
</script>
```

## 🎯 Оптимизация конверсии

### A/B тестирование

Создайте разные варианты страниц:

```python
# app.py
@app.route('/voronka/offer')
def offer():
    # Случайный выбор варианта
    import random
    variant = random.choice(['a', 'b'])
    
    if variant == 'a':
        return render_template('offer_a.html', ...)
    else:
        return render_template('offer_b.html', ...)
```

### Отслеживание конверсий

```javascript
// В main.js
function trackConversion(type) {
    fetch('/api/track', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            action: `conversion_${type}`
        })
    });
}

// При оплате
document.querySelector('.btn-payment').addEventListener('click', () => {
    trackConversion('payment');
});
```

## 🔗 Интеграции

### Подключение CRM

Измените функцию `submit_question` в `app.py`:

```python
@app.route('/api/submit_question', methods=['POST'])
def submit_question():
    data = request.json
    
    # Отправка в вашу CRM
    import requests
    requests.post('https://your-crm.com/api/leads', json={
        'name': data.get('name'),
        'email': data.get('email'),
        'phone': data.get('phone'),
        'source': 'funnel'
    })
    
    return jsonify({'status': 'success'})
```

### Telegram уведомления

```python
import requests

def send_telegram_notification(message):
    bot_token = "YOUR_BOT_TOKEN"
    chat_id = "YOUR_CHAT_ID"
    
    requests.post(
        f'https://api.telegram.org/bot{bot_token}/sendMessage',
        json={'chat_id': chat_id, 'text': message}
    )

# В submit_question
send_telegram_notification(f"Новая заявка от {data.get('name')}")
```

### Email уведомления

```python
import smtplib
from email.mime.text import MIMEText

def send_email(to, subject, body):
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = 'noreply@example.com'
    msg['To'] = to
    
    with smtplib.SMTP('smtp.gmail.com', 587) as server:
        server.starttls()
        server.login('your_email@gmail.com', 'your_password')
        server.send_message(msg)
```

## 🔒 Безопасность

### Rate Limiting

Установите Flask-Limiter:

```bash
pip install Flask-Limiter
```

В `app.py`:

```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route('/api/submit_question', methods=['POST'])
@limiter.limit("5 per hour")
def submit_question():
    # ...
```

### CSRF защита

```bash
pip install Flask-WTF
```

```python
from flask_wtf.csrf import CSRFProtect

csrf = CSRFProtect(app)
```

## 💾 База данных

### Добавление SQLite

```python
import sqlite3

def init_db():
    conn = sqlite3.connect('voronka.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            user_id TEXT,
            stage TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Вызовите при запуске
init_db()
```

### Миграция на PostgreSQL

```bash
pip install psycopg2-binary
```

```python
import psycopg2

conn = psycopg2.connect(
    dbname="voronka",
    user="postgres",
    password="password",
    host="localhost"
)
```

## 📱 Адаптивность

Воронка полностью адаптивна и работает на:
- 📱 Мобильных телефонах
- 📱 Планшетах
- 💻 Ноутбуках
- 🖥 Настольных компьютерах

## ❓ FAQ

**Q: Как изменить цвета?**  
A: Отредактируйте `/public/static/css/style.css`

**Q: Как добавить новый этап?**  
A: Создайте новый route в `app.py` и шаблон в `templates/`

**Q: Как подключить свою базу данных?**  
A: См. раздел "База данных" выше

**Q: Как получить статистику?**  
A: Откройте `/admin/stats` или подключите Google Analytics

**Q: Можно ли использовать без Telegram бота?**  
A: Да, веб-воронка работает полностью независимо

## 🆘 Поддержка

При возникновении проблем:

1. Проверьте логи: `tail -f logs/error.log`
2. Проверьте конфигурацию: `config.py`
3. См. [DEPLOY_GUIDE.md](DEPLOY_GUIDE.md) для решения проблем

## 📄 Лицензия

MIT License - используйте свободно!

---

**Успешных продаж! 🚀💰**

