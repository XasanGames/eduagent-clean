# 🤖 Настройка Telegram бота EduAgent

## 📋 Что нужно сделать:

### 1. Создать бота в Telegram
1. Найдите в Telegram **@BotFather**
2. Отправьте команду `/newbot`
3. Введите имя бота: `EduAgent Login Bot`
4. Введите username: `eduagentlogin_bot`
5. Скопируйте **токен** (начинается с `BOT_TOKEN`)

### 2. Настроить переменные окружения
Создайте файл `.env` в корне проекта:
```env
TELEGRAM_BOT_TOKEN=ВАШ_ТОКЕН_ЗДЕСЬ
TELEGRAM_BOT_USERNAME=eduagentlogin_bot
```

### 3. Запустить бота
```bash
python telegram_bot.py
```

## 🚀 Запуск системы:

### Шаг 1: Запустить Django сервер
```bash
python manage.py runserver --noreload
```

### Шаг 2: Запустить Telegram бота (в новом терминале)
```bash
python telegram_bot.py
```

## 🔄 Как работает вход:

### Для пользователя:
1. Зайти на `http://127.0.0.1:8000/login/`
2. Нажать "Войти через Telegram"
3. Открыть Telegram и найти `@eduagentlogin_bot`
4. Нажать "Start"
5. Получить 6-значный код
6. Ввести код на сайте
7. ✅ Успешный вход!

### Что происходит в системе:
1. **Сайт** создает сессию и токен
2. **Пользователь** нажимает "Войти через Telegram"
3. **Сайт** показывает ссылку на бота с токеном
4. **Пользователь** открывает бота и отправляет `/start TOKEN`
5. **Бот** генерирует 6-значный код и сохраняет в базу
6. **Бот** отправляет код пользователю
7. **Пользователь** вводит код на сайте
8. **Сайт** проверяет код и авторизует пользователя

## 🛠️ Тестирование:

### Проверить работу бота:
```bash
# Отправить сообщение боту
python -c "
import telegram_bot
print('Бот готов к тестированию')
"
```

### Проверить базу данных:
```bash
python manage.py shell -c "
from authentication.models import TelegramAuth
print('Активных сессий:', TelegramAuth.objects.filter(is_used=False).count())
"
```

## 🔧 Возможные проблемы:

### 1. Ошибка "Token invalid"
- Проверьте токен в `.env` файле
- Убедитесь что бот не остановлен

### 2. Бот не отвечает
- Проверьте что бот запущен
- Проверьте интернет соединение
- Проверьте токен еще раз

### 3. Код не работает
- Проверьте что Django сервер работает
- Проверьте базу данных
- Попробуйте получить новый код

## 📊 Мониторинг:

### Логи бота:
Бот выводит логи в консоль:
- `✅ Код 123456 отправлен пользователю 123456789`
- `❌ Ошибка: Invalid session token`

### Статистика:
```bash
python manage.py shell -c "
from authentication.models import TelegramAuth
from django.utils import timezone
from datetime import timedelta

day_ago = timezone.now() - timedelta(days=1)
total = TelegramAuth.objects.count()
used = TelegramAuth.objects.filter(is_used=True).count()
expired = TelegramAuth.objects.filter(expires_at__lt=timezone.now()).count()

print(f'Всего сессий: {total}')
print(f'Использовано: {used}')
print(f'Истекло: {expired}')
"
```

## ✅ Готово!

После настройки бота система входа через Telegram будет полностью работоспособна!
