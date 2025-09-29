@echo off
echo 🚀 Развертывание ALS Shop Almaty на Heroku...

REM Проверяем, установлен ли Heroku CLI
heroku --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Heroku CLI не установлен. Установите его с https://devcenter.heroku.com/articles/heroku-cli
    pause
    exit /b 1
)

REM Проверяем, авторизованы ли мы в Heroku
heroku auth:whoami >nul 2>&1
if %errorlevel% neq 0 (
    echo 🔐 Войдите в Heroku...
    heroku login
)

REM Создаем приложение
echo 📱 Создаем приложение Heroku...
heroku create als-shop-almaty-%RANDOM% || echo Приложение уже существует

REM Добавляем PostgreSQL
echo 🗄️ Добавляем PostgreSQL...
heroku addons:create heroku-postgresql:hobby-dev

REM Настраиваем переменные окружения
echo ⚙️ Настраиваем переменные окружения...
heroku config:set SECRET_KEY=django-insecure-$(echo %RANDOM% | md5sum | cut -c1-32)
heroku config:set DEBUG=False

REM Развертываем
echo 🚀 Развертываем приложение...
git add .
git commit -m "Deploy to Heroku" || echo Нет изменений для коммита
git push heroku main

REM Выполняем миграции
echo 🗄️ Выполняем миграции...
heroku run python manage.py migrate

REM Создаем суперпользователя
echo 👤 Создаем суперпользователя...
heroku run python manage.py createsuperuser

REM Собираем статические файлы
echo 📦 Собираем статические файлы...
heroku run python manage.py collectstatic --noinput

echo ✅ Развертывание завершено!
echo 🌐 Ваш сайт доступен по адресу:
heroku apps:info --json | python -c "import sys, json; print(json.load(sys.stdin)['app']['web_url'])"

pause
