# 🚀 Быстрое развертывание парфюмерного магазина

## 🎯 Самый простой способ - Heroku

### Шаг 1: Подготовка
1. Создайте аккаунт на [Heroku](https://heroku.com)
2. Установите [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli)
3. Войдите в аккаунт: `heroku login`

### Шаг 2: Развертывание
**Для Windows:**
```bash
deploy_heroku.bat
```

**Для Linux/Mac:**
```bash
chmod +x deploy_heroku.sh
./deploy_heroku.sh
```

**Или вручную:**
```bash
# 1. Создайте приложение
heroku create your-perfume-shop

# 2. Добавьте базу данных
heroku addons:create heroku-postgresql:hobby-dev

# 3. Настройте переменные
heroku config:set SECRET_KEY=your-secret-key
heroku config:set DEBUG=False

# 4. Разверните
git add .
git commit -m "Deploy"
git push heroku main

# 5. Выполните миграции
heroku run python manage.py migrate
heroku run python manage.py createsuperuser
```

### Шаг 3: Настройка WhatsApp
1. Откройте файл `shop/views.py`
2. Найдите строку 489: `phone_number = "+79991234567"`
3. Замените на ваш номер WhatsApp

## 🌐 Альтернативные варианты

### Railway (Еще проще)
1. Зайдите на [Railway](https://railway.app)
2. Подключите GitHub репозиторий
3. Нажмите "Deploy"

### DigitalOcean App Platform
1. Зайдите на [DigitalOcean](https://digitalocean.com)
2. Создайте новое приложение
3. Подключите GitHub
4. Настройте переменные окружения

## 📱 После развертывания

1. **Настройте домен** (опционально)
2. **Настройте SSL** (автоматически на Heroku)
3. **Добавьте товары** через админ панель
4. **Настройте WhatsApp** номер

## 🔧 Полезные команды

```bash
# Посмотреть логи
heroku logs --tail

# Открыть сайт
heroku open

# Выполнить команду на сервере
heroku run python manage.py shell

# Создать резервную копию
heroku pg:backups:capture
```

## 💡 Советы

- **Бесплатный план Heroku** имеет ограничения, но подходит для тестирования
- **Для продакшена** рассмотрите платные планы или VPS
- **Домен** можно купить на Namecheap, GoDaddy
- **SSL** настраивается автоматически на Heroku

## 🆘 Если что-то не работает

1. Проверьте логи: `heroku logs --tail`
2. Убедитесь, что все переменные окружения настроены
3. Проверьте, что миграции выполнены
4. Обратитесь к документации Heroku

---
**Готово! Ваш парфюмерный магазин онлайн! 🎉**
