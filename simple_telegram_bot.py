import os
import sys
import django
import random
import string

# Загружаем .env файл
from dotenv import load_dotenv
load_dotenv()

# Устанавливаем Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.utils import timezone
from authentication.models import TelegramAuth

# Токен бота
BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', '8266841349:AAHAKCzXriwBdmMCjmxHkIfLB1wRMeT2ZfM')
print(f"TOKEN: {BOT_TOKEN[:10]}...")

# Импортируем библиотеку для работы с Telegram
try:
    import telebot
    from telebot import types
    print("OK Biblioteka telebot ustanovlena")
except ImportError:
    print("ERROR Ustanovite biblioteku telebot: pip install pyTelegramBotAPI")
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
                "Dobro pozhalovat' v EduAgent!\n\n"
                "Dlya vhoda v sistemu:\n"
                "1. Zaydite na sayt http://127.0.0.1:8000/auth/telegram/login/\n"
                "2. Nazhmite 'Voyti cherez Telegram'\n"
                "3. Vvedite kod kotory ya prishlyu"
            )
            return
        
        # Ищем сессию
        try:
            auth = TelegramAuth.objects.get(session_token=session_token)
            
            # Проверяем не истек ли срок действия
            if auth.is_expired:
                bot.send_message(
                    message.chat.id,
                    "ERROR Srok deystviya ssylki istek. Poluchite novuyu na sayte."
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
                f"Vash kod dlya vhoda v EduAgent:\n\n"
                f"<b>{code}</b>\n\n"
                f"Kod deystvitelen 5 minut\n"
                f"Ne peredavayte etot kod nikomu!",
                parse_mode='HTML'
            )
            
            print(f"OK Kod {code} otpravlen polzovatelyu {message.chat.id}")
            
        except TelegramAuth.DoesNotExist:
            bot.send_message(
                message.chat.id,
                "ERROR Nevernaya ssylka. Poluchite novuyu na sayte."
            )
        except Exception as e:
            print(f"ERROR Oshibka: {e}")
            bot.send_message(
                message.chat.id,
                "ERROR Proizoshla oshibka. Poprobuyte eshe raz."
            )
            
    except Exception as e:
        print(f"ERROR Oshibka v start_message: {e}")

@bot.message_handler(commands=['help'])
def help_message(message):
    """Обработка команды /help"""
    bot.send_message(
        message.chat.id,
        "EduAgent Bot\n\n"
        "Komandy:\n"
        "/start - Nachat' vhod v sistemu\n"
        "/help - Pokazat' eto soobshcheniye\n\n"
        "Dlya vhoda:\n"
        "1. Zaydite na sayt http://127.0.0.1:8000/auth/telegram/login/\n"
        "2. Nazhmite 'Voyti cherez Telegram'\n"
        "3. Vvedite kod kotory ya prishlyu",
        parse_mode='HTML'
    )

@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    """Обработка всех остальных сообщений"""
    if not message.text.startswith('/'):
        bot.send_message(
            message.chat.id,
            "Ispol'zuyte komandu /start dlya vhoda v sistemu\n"
            "Ili /help dlya pomoshchi",
            parse_mode='HTML'
        )

def main():
    """Запуск бота"""
    print("ZAPUSK EduAgent Telegram Bot...")
    print("Bot gotov prinimat' soobshcheniya")
    
    try:
        bot.polling(none_stop=True)
    except Exception as e:
        print(f"ERROR Oshibka bota: {e}")
        import time
        time.sleep(5)
        main()

if __name__ == '__main__':
    main()
