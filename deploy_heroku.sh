#!/bin/bash

echo "🚀 Развертывание ALS Shop Almaty на Heroku..."

# Проверяем, установлен ли Heroku CLI
if ! command -v heroku &> /dev/null; then
    echo "❌ Heroku CLI не установлен. Установите его с https://devcenter.heroku.com/articles/heroku-cli"
    exit 1
fi

# Проверяем, авторизованы ли мы в Heroku
if ! heroku auth:whoami &> /dev/null; then
    echo "🔐 Войдите в Heroku..."
    heroku login
fi

# Создаем приложение (если не существует)
echo "📱 Создаем приложение Heroku..."
heroku create als-shop-almaty-$(date +%s) || echo "Приложение уже существует"

# Добавляем PostgreSQL
echo "🗄️ Добавляем PostgreSQL..."
heroku addons:create heroku-postgresql:hobby-dev

# Настраиваем переменные окружения
echo "⚙️ Настраиваем переменные окружения..."
heroku config:set SECRET_KEY=$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')
heroku config:set DEBUG=False
heroku config:set ALLOWED_HOSTS=$(heroku apps:info --json | python -c 'import sys, json; print(json.load(sys.stdin)["app"]["web_url"].replace("https://", "").replace("http://", ""))')

# Развертываем
echo "🚀 Развертываем приложение..."
git add .
git commit -m "Deploy to Heroku" || echo "Нет изменений для коммита"
git push heroku main

# Выполняем миграции
echo "🗄️ Выполняем миграции..."
heroku run python manage.py migrate

# Создаем суперпользователя
echo "👤 Создаем суперпользователя..."
heroku run python manage.py createsuperuser

# Собираем статические файлы
echo "📦 Собираем статические файлы..."
heroku run python manage.py collectstatic --noinput

echo "✅ Развертывание завершено!"
echo "🌐 Ваш сайт доступен по адресу:"
heroku apps:info --json | python -c 'import sys, json; print(json.load(sys.stdin)["app"]["web_url"])'
