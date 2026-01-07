import os
import sys
import django
import random
import string
from datetime import datetime, timedelta

# Устанавливаем кодировку
import locale
locale.setlocale(locale.LC_ALL, 'ru_RU.UTF-8')

# Устанавливаем Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.utils import timezone
from authentication.models import TelegramAuth

# Токен бота (нужно получить у @BotFather)
BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', 'YOUR_BOT_TOKEN_HERE')

# Импортируем библиотеку для работы с Telegram
try:
    import telebot
    from telebot import types
    print("✅ Библиотека telebot установлена")
except ImportError:
    print("❌ Установите библиотеку telebot: pip install pyTelegramBotAPI")
    sys.exit(1)

# Создаем бота
bot = telebot.TeleBot(BOT_TOKEN)

def generate_code():
    """Генерирует 6-значный код"""
    return ''.join(random.choices(string.digits, k=6))

@bot.message_handler(commands=['start'])
def start_message(message):
    """Обработка команды /start"""
    try:
        # Получаем токен из параметров команды
        parts = message.text.split()
        session_token = None
        
        if len(parts) > 1:
            session_token = parts[1]
        
        if not session_token:
            bot.send_message(
                message.chat.id,
                "👋 Добро пожаловать в EduAgent!\n\n"
                "Для входа в систему:\n"
                "1. Зайдите на сайт http://127.0.0.1:8000/auth/telegram/login/\n"
                "2. Нажмите 'Войти через Telegram'\n"
                "3. Введите код который я пришлю"
            )
            return
        
        # Ищем сессию
        try:
            auth = TelegramAuth.objects.get(session_token=session_token)
            
            # Проверяем не истек ли срок действия
            if auth.is_expired:
                bot.send_message(
                    message.chat.id,
                    "❌ Срок действия ссылки истек. Получите новую на сайте."
                )
                return
            
            # Генерируем код
            code = generate_code()
            
            # Сохраняем код
            auth.code = code
            auth.chat_id = str(message.chat.id)
            auth.username = message.from_user.username
            auth.save()
            
            # Отправляем код
            bot.send_message(
                message.chat.id,
                f"🔐 Ваш код для входа в EduAgent:\n\n"
                f"<b>{code}</b>\n\n"
                f"⏰ Код действителен 5 минут\n"
                f"🔒 Не передавайте этот код никому!",
                parse_mode='HTML'
            )
            
            print(f"✅ Код {code} отправлен пользователю {message.chat.id}")
            
        except TelegramAuth.DoesNotExist:
            bot.send_message(
                message.chat.id,
                "❌ Неверная ссылка. Получите новую на сайте."
            )
        except Exception as e:
            print(f"❌ Ошибка: {e}")
            bot.send_message(
                message.chat.id,
                "❌ Произошла ошибка. Попробуйте еще раз."
            )
            
    except Exception as e:
        print(f"❌ Ошибка в start_message: {e}")

@bot.message_handler(commands=['help'])
def help_message(message):
    """Обработка команды /help"""
    bot.send_message(
        message.chat.id,
        "🤖 EduAgent Bot\n\n"
        "Команды:\n"
        "/start - Начать вход в систему\n"
        "/help - Показать это сообщение\n\n"
        "Для входа:\n"
        "1. Зайдите на сайт http://127.0.0.1:8000/auth/telegram/login/\n"
        "2. Нажмите 'Войти через Telegram'\n"
        "3. Введите код который я пришлю",
        parse_mode='HTML'
    )

@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    """Обработка всех остальных сообщений"""
    if not message.text.startswith('/'):
        bot.send_message(
            message.chat.id,
            "🤖 Используйте команду /start для входа в систему\n"
            "Или /help для помощи",
            parse_mode='HTML'
        )

def main():
    """Запуск бота"""
    print("🚀 Запуск EduAgent Telegram Bot...")
    print(f"📱 Бот готов принимать сообщения")
    
    try:
        bot.polling(none_stop=True)
    except Exception as e:
        print(f"❌ Ошибка бота: {e}")
        import time
        time.sleep(5)
        main()

if __name__ == '__main__':
    main()
