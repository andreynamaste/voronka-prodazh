# 📂 Структура проекта воронки продаж

## 🎯 Обзор

Проект содержит **ДВА** решения воронки продаж:
1. **Telegram бот** - автоматическая воронка в мессенджере
2. **Веб-приложение** - красивая landing page с воронкой

---

## 📁 Полная структура файлов

```
/public/
│
├── 📄 README.md                    # Основная документация (Telegram бот)
├── 📄 WEB_README.md                # Документация веб-воронки
├── 📄 QUICKSTART.md                # Быстрый старт (начните отсюда!)
├── 📄 SETUP_GUIDE.md               # Пошаговая настройка
├── 📄 DEPLOY_GUIDE.md              # Инструкция по деплою
├── 📄 PROJECT_STRUCTURE.md         # Этот файл
├── 📄 content_templates.md         # Шаблоны контента для видео
│
├── 🤖 TELEGRAM БОТ
│   ├── bot.py                      # Основной файл Telegram бота
│   ├── start.sh                    # Скрипт запуска бота
│   └── systemd-service-example.txt # Пример systemd service
│
├── 🌐 ВЕБ-ПРИЛОЖЕНИЕ
│   ├── app.py                      # Flask приложение (основной файл)
│   ├── wsgi.py                     # WSGI entry point для production
│   ├── start_web.sh                # Скрипт запуска веб-сервера
│   ├── deploy_production.sh        # Скрипт деплоя на production
│   ├── nginx.conf.example          # Пример конфигурации Nginx
│   │
│   ├── 📁 templates/               # HTML шаблоны
│   │   ├── base.html              # Базовый шаблон (layout)
│   │   ├── start.html             # Начало воронки
│   │   ├── video1.html            # Видео #1
│   │   ├── video2.html            # Видео #2
│   │   ├── video3.html            # Видео #3
│   │   ├── presentation.html      # Презентация услуги
│   │   ├── offer.html             # Финальное предложение
│   │   └── consultation.html      # Запись на консультацию
│   │
│   └── 📁 static/                  # Статические файлы
│       ├── 📁 css/
│       │   └── style.css          # Основные стили (градиенты, кнопки, адаптив)
│       ├── 📁 js/
│       │   └── main.js            # JavaScript (аналитика, формы, таймер)
│       └── 📁 images/             # Изображения (пока пусто)
│
├── ⚙️ КОНФИГУРАЦИЯ
│   ├── config.example.py           # Пример конфигурации (скопируйте в config.py)
│   ├── config.py                   # Ваша конфигурация (НЕ в git!)
│   └── requirements.txt            # Python зависимости
│
├── 🐳 DOCKER
│   ├── Dockerfile                  # Docker образ
│   └── docker-compose.yml          # Docker Compose конфигурация
│
├── 📁 logs/                        # Логи приложения
│   ├── access.log                 # Логи доступа (создастся автоматически)
│   └── error.log                  # Логи ошибок (создастся автоматически)
│
└── 📄 .gitignore                   # Игнорируемые файлы (config.py, logs, и т.д.)
```

---

## 🎯 Ключевые файлы

### Для начала работы:
1. **QUICKSTART.md** - начните отсюда!
2. **config.example.py** - скопируйте в `config.py` и заполните

### Для Telegram бота:
- **bot.py** - весь функционал бота
- **start.sh** - запуск бота

### Для веб-воронки:
- **app.py** - Flask приложение
- **templates/** - HTML страницы воронки
- **static/css/style.css** - дизайн
- **static/js/main.js** - интерактивность

### Для деплоя:
- **DEPLOY_GUIDE.md** - подробная инструкция
- **nginx.conf.example** - конфигурация веб-сервера
- **deploy_production.sh** - автоматический деплой

---

## 🔄 Логика воронки

### Telegram бот (bot.py):
```
/start → Приветствие
  ↓
Видео #1 → Что такое автоматизация
  ↓
Видео #2 → Пошаговый план
  ↓
Видео #3 → Ошибки
  ↓
Презентация → Ваша услуга
  ↓
Предложение → Продажа
  ↓
Консультация → Запись на встречу
```

### Веб-воронка (app.py):
```
/voronka → Начало (start.html)
  ↓
/voronka/video1 → Первое видео (video1.html)
  ↓
/voronka/video2 → Второе видео (video2.html)
  ↓
/voronka/video3 → Третье видео (video3.html)
  ↓
/voronka/presentation → Презентация (presentation.html)
  ↓
/voronka/offer → Предложение (offer.html)
  ↓
/voronka/consultation → Консультация (consultation.html)
```

---

## 🎨 Дизайн и стили

### Цветовая схема (static/css/style.css):

**Основной градиент:**
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```
🎨 Фиолетовый → Пурпурный

**Успех (зелёный):**
```css
background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
```
🎨 Бирюзовый → Салатовый

**Внимание (красный):**
```css
background: #ff4757;
```
🎨 Ярко-красный

### Основные компоненты:
- ✅ Адаптивный layout (мобильные, планшеты, десктоп)
- ✅ Плавные анимации (fadeIn, pulse, slide)
- ✅ Красивые кнопки с градиентами
- ✅ Карточки с тенями
- ✅ Прогресс-бар
- ✅ Таймер обратного отсчёта

---

## 🔌 API Endpoints (app.py)

### Публичные маршруты:
```
GET  /                           → Редирект на /voronka
GET  /voronka                    → Начало воронки
GET  /voronka/video1             → Видео #1
GET  /voronka/video2             → Видео #2
GET  /voronka/video3             → Видео #3
GET  /voronka/presentation       → Презентация
GET  /voronka/offer              → Предложение
GET  /voronka/consultation       → Консультация
```

### API:
```
POST /api/track                  → Отслеживание действий
POST /api/submit_question        → Отправка вопроса
GET  /admin/stats                → Статистика воронки
```

---

## 📊 Данные и хранение

### Текущая реализация:
- **Сессии:** Flask session (cookie-based)
- **Временное хранение:** Словарь `USER_STATES` в памяти
- **Статистика:** В памяти приложения

### Для production рекомендуется:
- **База данных:** PostgreSQL или MySQL
- **Кеш:** Redis для сессий
- **Аналитика:** Google Analytics, Яндекс.Метрика

См. раздел "База данных" в WEB_README.md

---

## 🔐 Безопасность

### Файлы в .gitignore:
```
config.py          # Токены и ключи
__pycache__/       # Python кеш
*.pyc              # Скомпилированные файлы
logs/              # Логи
*.log              # Лог-файлы
```

### Рекомендации:
- ✅ Никогда не коммитьте `config.py`
- ✅ Используйте HTTPS для production
- ✅ Настройте rate limiting
- ✅ Регулярно обновляйте зависимости

---

## 📦 Зависимости (requirements.txt)

### Telegram бот:
```
python-telegram-bot==20.7
python-dotenv==1.0.0
aiohttp==3.9.1
```

### Веб-приложение:
```
Flask==3.0.0
gunicorn==21.2.0
```

---

## 🚀 Способы запуска

### 1. Локальная разработка:
```bash
# Telegram бот
python3 bot.py

# Веб-воронка
python3 app.py
```

### 2. Production (systemd):
```bash
systemctl start telegram-bot   # Бот
systemctl start voronka        # Веб
```

### 3. Docker:
```bash
docker-compose up -d
```

### 4. Gunicorn (веб):
```bash
gunicorn --bind 127.0.0.1:5000 wsgi:app
```

---

## 📈 Аналитика и отслеживание

### Встроенная аналитика:
- Отслеживание этапов воронки
- Количество пользователей на каждом этапе
- API endpoint: `/admin/stats`

### Внешняя аналитика:
- Google Analytics (см. WEB_README.md)
- Яндекс.Метрика (см. WEB_README.md)
- Telegram уведомления при новых заявках

---

## 🔧 Настройка под себя

### 1. Изменить тексты:
Отредактируйте файлы в `templates/`:
- `start.html` - приветствие
- `offer.html` - предложение
- И т.д.

### 2. Изменить дизайн:
Отредактируйте `static/css/style.css`:
- Цвета
- Шрифты
- Размеры

### 3. Добавить этапы:
1. Создайте новый route в `app.py`
2. Создайте новый template в `templates/`
3. Добавьте ссылки с предыдущего этапа

### 4. Интеграции:
- CRM (см. WEB_README.md)
- Email (см. WEB_README.md)
- Telegram уведомления (см. WEB_README.md)

---

## 📚 Документация по файлам

| Файл | Назначение | Когда использовать |
|------|-----------|-------------------|
| README.md | Документация Telegram бота | Запуск бота |
| WEB_README.md | Документация веб-воронки | Работа с веб-версией |
| QUICKSTART.md | Быстрый старт | **НАЧНИТЕ ОТСЮДА** |
| SETUP_GUIDE.md | Пошаговая настройка | Первая настройка |
| DEPLOY_GUIDE.md | Деплой на сервер | Публикация в интернет |
| content_templates.md | Шаблоны контента | Создание видео и текстов |

---

## 🎯 Что дальше?

### Для быстрого старта:
1. Прочитайте **QUICKSTART.md**
2. Скопируйте `config.example.py` → `config.py`
3. Заполните данные в `config.py`
4. Запустите бот или веб-воронку

### Для production:
1. Прочитайте **DEPLOY_GUIDE.md**
2. Настройте VPS сервер
3. Настройте Nginx
4. Получите SSL сертификат
5. Настройте автозапуск (systemd)

### Для оптимизации:
1. Подключите аналитику
2. Настройте A/B тесты
3. Добавьте базу данных
4. Интегрируйте CRM

---

## ❓ Частые вопросы

**Q: Какие файлы можно редактировать?**  
A: Любые, кроме `config.py` (не коммитьте его в git!)

**Q: Где хранятся пользовательские данные?**  
A: Сейчас в памяти. Для production добавьте БД (см. WEB_README.md)

**Q: Как добавить новую страницу?**  
A: Создайте route в `app.py` и template в `templates/`

**Q: Можно ли использовать оба варианта одновременно?**  
A: Да! Бот и веб-воронка работают независимо

**Q: Где логи ошибок?**  
A: В директории `logs/` после первого запуска

---

## 🎉 Всё готово к работе!

Выберите вариант и начинайте:

```bash
# Telegram бот
./start.sh

# Веб-воронка
./start_web.sh
```

**Успешных продаж! 🚀💰**

