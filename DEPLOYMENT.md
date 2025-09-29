# 🚀 Развертывание парфюмерного магазина

## Варианты развертывания

### 1. Heroku (Рекомендуется для начинающих)

#### Шаги:
1. **Создайте аккаунт на [Heroku](https://heroku.com)**
2. **Установите Heroku CLI**
3. **Войдите в аккаунт:**
   ```bash
   heroku login
   ```

4. **Создайте приложение:**
   ```bash
   heroku create your-perfume-shop
   ```

5. **Добавьте PostgreSQL:**
   ```bash
   heroku addons:create heroku-postgresql:hobby-dev
   ```

6. **Настройте переменные окружения:**
   ```bash
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set DEBUG=False
   heroku config:set ALLOWED_HOSTS=your-perfume-shop.herokuapp.com
   ```

7. **Разверните:**
   ```bash
   git add .
   git commit -m "Deploy to Heroku"
   git push heroku main
   ```

8. **Выполните миграции:**
   ```bash
   heroku run python manage.py migrate
   heroku run python manage.py createsuperuser
   ```

### 2. DigitalOcean App Platform

#### Шаги:
1. **Создайте аккаунт на [DigitalOcean](https://digitalocean.com)**
2. **Создайте новое приложение**
3. **Подключите GitHub репозиторий**
4. **Настройте переменные окружения**
5. **Запустите развертывание**

### 3. VPS (Vultr, DigitalOcean Droplet)

#### Шаги:
1. **Создайте VPS сервер (Ubuntu 20.04)**
2. **Подключитесь по SSH:**
   ```bash
   ssh root@your-server-ip
   ```

3. **Установите зависимости:**
   ```bash
   apt update
   apt install python3-pip python3-venv nginx postgresql postgresql-contrib
   ```

4. **Создайте пользователя:**
   ```bash
   adduser django
   usermod -aG sudo django
   su - django
   ```

5. **Клонируйте проект:**
   ```bash
   git clone https://github.com/your-username/perfume-shop.git
   cd perfume-shop
   ```

6. **Создайте виртуальное окружение:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements_production.txt
   ```

7. **Настройте базу данных:**
   ```bash
   sudo -u postgres createdb perfume_shop
   sudo -u postgres createuser django
   sudo -u postgres psql -c "ALTER USER django PASSWORD 'your-password';"
   sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE perfume_shop TO django;"
   ```

8. **Настройте переменные окружения:**
   ```bash
   cp env_example.txt .env
   nano .env  # Отредактируйте файл
   ```

9. **Выполните миграции:**
   ```bash
   python manage.py migrate
   python manage.py collectstatic --noinput
   python manage.py createsuperuser
   ```

10. **Настройте Gunicorn:**
    ```bash
    gunicorn --bind 0.0.0.0:8000 perfume_shop.wsgi
    ```

11. **Настройте Nginx:**
    ```bash
    sudo nano /etc/nginx/sites-available/perfume-shop
    ```
    
    ```nginx
    server {
        listen 80;
        server_name your-domain.com;
        
        location / {
            proxy_pass http://127.0.0.1:8000;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
        }
        
        location /static/ {
            alias /home/django/perfume-shop/staticfiles/;
        }
        
        location /media/ {
            alias /home/django/perfume-shop/media/;
        }
    }
    ```

12. **Активируйте сайт:**
    ```bash
    sudo ln -s /etc/nginx/sites-available/perfume-shop /etc/nginx/sites-enabled/
    sudo nginx -t
    sudo systemctl restart nginx
    ```

### 4. Railway

#### Шаги:
1. **Создайте аккаунт на [Railway](https://railway.app)**
2. **Подключите GitHub репозиторий**
3. **Настройте переменные окружения**
4. **Запустите развертывание**

## 🔧 Настройка после развертывания

### 1. Настройте домен
- Купите домен (например, на Namecheap, GoDaddy)
- Настройте DNS записи
- Добавьте домен в ALLOWED_HOSTS

### 2. Настройте SSL
- Используйте Let's Encrypt для бесплатного SSL
- Или купите SSL сертификат

### 3. Настройте резервное копирование
- Настройте автоматическое резервное копирование базы данных
- Настройте резервное копирование медиа файлов

### 4. Мониторинг
- Настройте мониторинг сервера
- Настройте уведомления об ошибках

## 📱 Настройка WhatsApp

1. **Обновите номер телефона в коде:**
   ```python
   # В shop/views.py, строка 489
   phone_number = "+79991234567"  # Замените на ваш номер
   ```

2. **Или используйте переменную окружения:**
   ```python
   phone_number = os.environ.get('WHATSAPP_PHONE', '+79991234567')
   ```

## 🎯 Рекомендации

- **Для начинающих:** Heroku или Railway
- **Для серьезных проектов:** VPS с DigitalOcean/Vultr
- **Для масштабирования:** AWS, Google Cloud, Azure

## 📞 Поддержка

Если у вас возникли вопросы по развертыванию, обратитесь к документации выбранной платформы или создайте issue в репозитории.
