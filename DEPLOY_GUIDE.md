# 🚀 Инструкция по деплою воронки на сервер

## Деплой на https://2msp.webversy.top/voronka

### Вариант 1: Быстрый локальный запуск (для теста)

```bash
# 1. Установите зависимости
pip3 install -r requirements.txt

# 2. Запустите сервер
./start_web.sh

# 3. Откройте в браузере
http://localhost:5000/voronka
```

---

### Вариант 2: Деплой на VPS/сервер

#### Шаг 1: Подготовка сервера

```bash
# Подключитесь к серверу
ssh root@your-server-ip

# Обновите систему
apt update && apt upgrade -y

# Установите необходимое ПО
apt install python3 python3-pip nginx git -y
```

#### Шаг 2: Загрузите проект

```bash
# Создайте директорию
mkdir -p /var/www
cd /var/www

# Клонируйте или загрузите проект
git clone your-repo-url public
# ИЛИ загрузите файлы через SFTP

cd public
```

#### Шаг 3: Настройте config.py

```bash
cp config.example.py config.py
nano config.py
```

Заполните:
```python
VIDEO_1_URL = "https://youtu.be/ваше_видео_1"
VIDEO_2_URL = "https://youtu.be/ваше_видео_2"
VIDEO_3_URL = "https://youtu.be/ваше_видео_3"
PRESENTATION_VIDEO_URL = "https://youtu.be/презентация"
PAYMENT_LINK = "https://ваша-ссылка-на-оплату"
CONSULTATION_LINK = "https://calendly.com/ваша-ссылка"
SERVICE_PRICE = "50000 руб"
```

#### Шаг 4: Установите зависимости

```bash
pip3 install -r requirements.txt
```

#### Шаг 5: Создайте директорию для логов

```bash
mkdir -p logs
```

#### Шаг 6: Настройте Gunicorn

```bash
# Запустите через Gunicorn
gunicorn --bind 127.0.0.1:5000 \
         --workers 4 \
         --daemon \
         --access-logfile logs/access.log \
         --error-logfile logs/error.log \
         wsgi:app
```

Или используйте готовый скрипт:
```bash
./deploy_production.sh
```

#### Шаг 7: Настройте Nginx

```bash
# Создайте конфигурацию Nginx
nano /etc/nginx/sites-available/voronka
```

Вставьте:
```nginx
server {
    listen 80;
    server_name 2msp.webversy.top;
    
    location /voronka {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
    
    location /static {
        alias /var/www/public/static;
        expires 30d;
    }
    
    location /api {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

Активируйте конфигурацию:
```bash
ln -s /etc/nginx/sites-available/voronka /etc/nginx/sites-enabled/
nginx -t
systemctl restart nginx
```

#### Шаг 8: Настройте SSL (HTTPS)

```bash
# Установите Certbot
apt install certbot python3-certbot-nginx -y

# Получите SSL сертификат
certbot --nginx -d 2msp.webversy.top

# Certbot автоматически настроит HTTPS
```

#### Шаг 9: Настройте автозапуск (systemd)

```bash
nano /etc/systemd/system/voronka.service
```

Вставьте:
```ini
[Unit]
Description=Voronka Web Application
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/public
Environment="PATH=/usr/local/bin:/usr/bin:/bin"
ExecStart=/usr/local/bin/gunicorn --bind 127.0.0.1:5000 --workers 4 wsgi:app
Restart=always

[Install]
WantedBy=multi-user.target
```

Активируйте:
```bash
systemctl daemon-reload
systemctl enable voronka
systemctl start voronka
systemctl status voronka
```

#### Шаг 10: Проверьте работу

Откройте в браузере:
```
https://2msp.webversy.top/voronka
```

---

### Вариант 3: Деплой через Docker

#### Шаг 1: Установите Docker

```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh
```

#### Шаг 2: Создайте Dockerfile для веб-приложения

```dockerfile
FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y gcc && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "wsgi:app"]
```

#### Шаг 3: Соберите и запустите

```bash
# Соберите образ
docker build -t voronka-web .

# Запустите контейнер
docker run -d \
  --name voronka \
  -p 127.0.0.1:5000:5000 \
  -v $(pwd)/config.py:/app/config.py:ro \
  --restart unless-stopped \
  voronka-web

# Проверьте логи
docker logs -f voronka
```

#### Шаг 4: Настройте Nginx (как в Варианте 2, Шаг 7)

---

### Проверка работы

```bash
# Проверьте, что Gunicorn запущен
ps aux | grep gunicorn

# Проверьте логи
tail -f logs/access.log
tail -f logs/error.log

# Проверьте Nginx
systemctl status nginx

# Проверьте открытые порты
netstat -tulpn | grep 5000
```

---

### Управление

```bash
# Перезапуск приложения
systemctl restart voronka

# Просмотр логов
journalctl -u voronka -f

# Остановка
systemctl stop voronka

# Перезапуск Nginx
systemctl restart nginx
```

---

### Обновление приложения

```bash
# Перейдите в директорию
cd /var/www/public

# Обновите код
git pull
# ИЛИ загрузите новые файлы через SFTP

# Перезапустите приложение
systemctl restart voronka

# Очистите кеш Nginx (если нужно)
nginx -s reload
```

---

### Мониторинг

#### Простой мониторинг

```bash
# Создайте скрипт проверки
nano /usr/local/bin/check_voronka.sh
```

```bash
#!/bin/bash
if ! curl -f http://127.0.0.1:5000/voronka > /dev/null 2>&1; then
    echo "Voronka is down! Restarting..."
    systemctl restart voronka
    echo "Voronka down at $(date)" >> /var/log/voronka_monitor.log
fi
```

```bash
chmod +x /usr/local/bin/check_voronka.sh

# Добавьте в cron (проверка каждые 5 минут)
crontab -e
```

Добавьте строку:
```
*/5 * * * * /usr/local/bin/check_voronka.sh
```

---

### Оптимизация

#### 1. Настройка кеширования

В Nginx добавьте:
```nginx
location /static {
    alias /var/www/public/static;
    expires 1y;
    add_header Cache-Control "public, immutable";
    gzip on;
    gzip_types text/css application/javascript;
}
```

#### 2. Настройка gzip

```nginx
gzip on;
gzip_vary on;
gzip_types text/plain text/css text/xml text/javascript application/javascript application/json;
gzip_min_length 1000;
```

#### 3. Увеличение числа воркеров

Если много трафика:
```bash
gunicorn --bind 127.0.0.1:5000 \
         --workers 8 \
         --worker-class gevent \
         --worker-connections 1000 \
         wsgi:app
```

---

### Резервное копирование

```bash
# Создайте скрипт бэкапа
nano /usr/local/bin/backup_voronka.sh
```

```bash
#!/bin/bash
BACKUP_DIR="/var/backups/voronka"
mkdir -p $BACKUP_DIR

# Бэкап файлов
tar -czf $BACKUP_DIR/voronka_$(date +%Y%m%d_%H%M%S).tar.gz \
    /var/www/public

# Удаление старых бэкапов (старше 7 дней)
find $BACKUP_DIR -name "voronka_*.tar.gz" -mtime +7 -delete
```

```bash
chmod +x /usr/local/bin/backup_voronka.sh

# Добавьте в cron (каждый день в 3:00)
crontab -e
```

Добавьте:
```
0 3 * * * /usr/local/bin/backup_voronka.sh
```

---

### Решение проблем

#### Проблема: Воронка не открывается

```bash
# 1. Проверьте, запущен ли Gunicorn
systemctl status voronka

# 2. Проверьте логи
tail -f /var/www/public/logs/error.log

# 3. Проверьте Nginx
nginx -t
systemctl status nginx

# 4. Проверьте порты
netstat -tulpn | grep 5000
```

#### Проблема: 502 Bad Gateway

```bash
# Gunicorn не запущен или упал
systemctl restart voronka

# Проверьте логи
journalctl -u voronka -n 50
```

#### Проблема: Статические файлы не загружаются

```bash
# Проверьте права
chown -R www-data:www-data /var/www/public/static
chmod -R 755 /var/www/public/static

# Проверьте путь в Nginx
ls -la /var/www/public/static
```

---

### Безопасность

#### 1. Настройте файрвол

```bash
ufw allow 22/tcp
ufw allow 80/tcp
ufw allow 443/tcp
ufw enable
```

#### 2. Ограничьте доступ к админке

В Nginx:
```nginx
location /admin {
    allow your_ip_address;
    deny all;
    proxy_pass http://127.0.0.1:5000;
}
```

#### 3. Добавьте rate limiting

```nginx
limit_req_zone $binary_remote_addr zone=voronka:10m rate=10r/s;

location /voronka {
    limit_req zone=voronka burst=20 nodelay;
    proxy_pass http://127.0.0.1:5000;
}
```

---

## 🎉 Готово!

Ваша воронка теперь доступна по адресу:
**https://2msp.webversy.top/voronka**

Следите за логами и метриками для оптимизации конверсии!

