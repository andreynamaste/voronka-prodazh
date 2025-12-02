# ✅ Воронка запущена!

## 🌐 Как открыть:

### Локально (с этого сервера):
```
http://localhost:8000/voronka
```

### Для доступа извне (через 2msp.webversy.top):

Воронка работает на порту 8000, но для доступа через домен нужно настроить Nginx.

## 🔧 Вариант 1: Быстрый доступ через порт

Если файрвол позволяет, откройте:
```
http://2msp.webversy.top:8000/voronka
```

## 🔧 Вариант 2: Настройка Nginx (рекомендуется)

### Шаг 1: Создайте конфигурацию Nginx

```bash
sudo nano /etc/nginx/sites-available/voronka
```

Вставьте:

```nginx
server {
    listen 80;
    server_name 2msp.webversy.top;
    
    location /voronka {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # Для статических файлов
        proxy_http_version 1.1;
    }
    
    location /static {
        alias /public/static;
        expires 30d;
    }
    
    location /api {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Шаг 2: Активируйте конфигурацию

```bash
sudo ln -s /etc/nginx/sites-available/voronka /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Шаг 3: Откройте в браузере

```
http://2msp.webversy.top/voronka
```

## 🔒 Для HTTPS:

```bash
sudo certbot --nginx -d 2msp.webversy.top
```

Затем:
```
https://2msp.webversy.top/voronka
```

## 🚀 Автозапуск при перезагрузке

Создайте systemd service:

```bash
sudo nano /etc/systemd/system/voronka.service
```

```ini
[Unit]
Description=Voronka Sales Funnel
After=network.target

[Service]
User=root
WorkingDirectory=/public
Environment="PATH=/public/venv/bin:/usr/bin"
ExecStart=/public/venv/bin/python3 /public/app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Активируйте:
```bash
sudo systemctl daemon-reload
sudo systemctl enable voronka
sudo systemctl start voronka
```

## 📊 Проверка статуса:

```bash
# Проверить, работает ли приложение
curl http://localhost:8000/voronka

# Посмотреть логи
tail -f /public/logs/app.log

# Проверить процесс
ps aux | grep app.py
```

## 🎉 Готово!

Воронка работает и доступна для тестирования!

