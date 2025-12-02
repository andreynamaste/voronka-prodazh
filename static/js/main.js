// Основной JavaScript для воронки продаж

// Отслеживание событий
function trackEvent(action) {
    fetch('/api/track', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ action: action })
    });
}

// Плавная прокрутка
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Обработка форм
function setupForm(formId, successCallback) {
    const form = document.getElementById(formId);
    if (!form) return;
    
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const formData = new FormData(form);
        const data = Object.fromEntries(formData);
        
        try {
            const response = await fetch('/api/submit_question', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data)
            });
            
            const result = await response.json();
            
            if (result.status === 'success') {
                showMessage(result.message, 'success');
                form.reset();
                if (successCallback) successCallback();
            } else {
                showMessage('Произошла ошибка. Попробуйте еще раз.', 'error');
            }
        } catch (error) {
            showMessage('Произошла ошибка. Попробуйте еще раз.', 'error');
        }
    });
}

// Показ сообщений
function showMessage(message, type = 'info') {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message message-${type}`;
    messageDiv.textContent = message;
    messageDiv.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 20px;
        background: ${type === 'success' ? '#38ef7d' : '#ff4757'};
        color: white;
        border-radius: 10px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        z-index: 1000;
        animation: slideIn 0.3s ease;
    `;
    
    document.body.appendChild(messageDiv);
    
    setTimeout(() => {
        messageDiv.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => messageDiv.remove(), 300);
    }, 3000);
}

// Таймер обратного отсчёта
function startCountdown(elementId, hours = 24) {
    const element = document.getElementById(elementId);
    if (!element) return;
    
    const endTime = new Date().getTime() + (hours * 60 * 60 * 1000);
    
    function updateCountdown() {
        const now = new Date().getTime();
        const distance = endTime - now;
        
        if (distance < 0) {
            element.innerHTML = "Предложение истекло!";
            return;
        }
        
        const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
        const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
        const seconds = Math.floor((distance % (1000 * 60)) / 1000);
        
        element.innerHTML = `⏰ Осталось: ${hours}ч ${minutes}м ${seconds}с`;
    }
    
    updateCountdown();
    setInterval(updateCountdown, 1000);
}

// Отслеживание просмотра видео
function trackVideoView(videoUrl) {
    const videoLink = document.querySelector(`a[href="${videoUrl}"]`);
    if (videoLink) {
        videoLink.addEventListener('click', () => {
            trackEvent('video_clicked');
        });
    }
}

// Отслеживание прокрутки страницы
let scrollTracked = false;
window.addEventListener('scroll', () => {
    if (!scrollTracked && window.scrollY > window.innerHeight * 0.5) {
        trackEvent('scrolled_50%');
        scrollTracked = true;
    }
});

// Инициализация при загрузке
document.addEventListener('DOMContentLoaded', () => {
    // Отслеживание загрузки страницы
    trackEvent('page_loaded');
    
    // Запуск таймера если есть
    if (document.getElementById('countdown')) {
        startCountdown('countdown', 24);
    }
    
    // Настройка форм
    setupForm('questionForm');
    setupForm('consultationForm');
});

// CSS для анимаций
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

