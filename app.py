#!/usr/bin/env python3
"""
Flask веб-приложение для воронки продаж
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import os
from datetime import datetime
import json

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Хранилище пользователей (в продакшене используйте БД)
USERS_DATA = {}

# Конфигурация
try:
    from config import *
except ImportError:
    # Дефолтные значения
    VIDEO_1_URL = "https://youtu.be/example1"
    VIDEO_2_URL = "https://youtu.be/example2"
    VIDEO_3_URL = "https://youtu.be/example3"
    PRESENTATION_VIDEO_URL = "https://youtu.be/presentation"
    PAYMENT_LINK = "https://example.com/payment"
    CONSULTATION_LINK = "https://calendly.com/example"
    SERVICE_PRICE = "50000 руб"


@app.route('/')
def index():
    """Главная страница - перенаправление на воронку"""
    return redirect('/voronka')


@app.route('/voronka')
def voronka():
    """Начало воронки"""
    # Генерируем уникальный ID для пользователя
    if 'user_id' not in session:
        session['user_id'] = os.urandom(16).hex()
        session['stage'] = 'start'
        session['started_at'] = datetime.now().isoformat()
    
    return render_template('start.html')


@app.route('/voronka/video1')
def video1():
    """Первое видео"""
    if 'user_id' not in session:
        return redirect('/voronka')
    
    session['stage'] = 'video1'
    return render_template('video1.html', video_url=VIDEO_1_URL)


@app.route('/voronka/video2')
def video2():
    """Второе видео"""
    if 'user_id' not in session:
        return redirect('/voronka')
    
    session['stage'] = 'video2'
    return render_template('video2.html', video_url=VIDEO_2_URL)


@app.route('/voronka/video3')
def video3():
    """Третье видео"""
    if 'user_id' not in session:
        return redirect('/voronka')
    
    session['stage'] = 'video3'
    return render_template('video3.html', video_url=VIDEO_3_URL)


@app.route('/voronka/presentation')
def presentation():
    """Презентация услуги"""
    if 'user_id' not in session:
        return redirect('/voronka')
    
    session['stage'] = 'presentation'
    return render_template('presentation.html', video_url=PRESENTATION_VIDEO_URL)


@app.route('/voronka/offer')
def offer():
    """Финальное предложение"""
    if 'user_id' not in session:
        return redirect('/voronka')
    
    session['stage'] = 'offer'
    return render_template('offer.html', 
                         price=SERVICE_PRICE,
                         payment_link=PAYMENT_LINK,
                         consultation_link=CONSULTATION_LINK)


@app.route('/voronka/consultation')
def consultation():
    """Страница записи на консультацию"""
    if 'user_id' not in session:
        return redirect('/voronka')
    
    session['stage'] = 'consultation'
    return render_template('consultation.html', consultation_link=CONSULTATION_LINK)


@app.route('/api/track', methods=['POST'])
def track_event():
    """API для отслеживания действий пользователя"""
    data = request.json
    user_id = session.get('user_id')
    
    if user_id:
        if user_id not in USERS_DATA:
            USERS_DATA[user_id] = {
                'events': [],
                'started_at': session.get('started_at')
            }
        
        USERS_DATA[user_id]['events'].append({
            'action': data.get('action'),
            'timestamp': datetime.now().isoformat(),
            'stage': session.get('stage')
        })
    
    return jsonify({'status': 'ok'})


@app.route('/api/submit_question', methods=['POST'])
def submit_question():
    """API для отправки вопросов"""
    data = request.json
    user_id = session.get('user_id')
    
    # Здесь можно добавить отправку в Telegram или email
    question_data = {
        'user_id': user_id,
        'name': data.get('name'),
        'email': data.get('email'),
        'phone': data.get('phone'),
        'question': data.get('question'),
        'timestamp': datetime.now().isoformat()
    }
    
    # Сохраняем вопрос
    if user_id:
        if user_id not in USERS_DATA:
            USERS_DATA[user_id] = {'events': [], 'questions': []}
        if 'questions' not in USERS_DATA[user_id]:
            USERS_DATA[user_id]['questions'] = []
        USERS_DATA[user_id]['questions'].append(question_data)
    
    return jsonify({'status': 'success', 'message': 'Спасибо! Мы свяжемся с вами в ближайшее время.'})


@app.route('/admin/stats')
def admin_stats():
    """Статистика (базовая)"""
    stats = {
        'total_users': len(USERS_DATA),
        'by_stage': {}
    }
    
    # Подсчёт по этапам
    for user_data in USERS_DATA.values():
        if user_data.get('events'):
            last_stage = user_data['events'][-1].get('stage', 'unknown')
            stats['by_stage'][last_stage] = stats['by_stage'].get(last_stage, 0) + 1
    
    return jsonify(stats)


if __name__ == '__main__':
    # Для разработки
    app.run(host='0.0.0.0', port=8000, debug=True)

