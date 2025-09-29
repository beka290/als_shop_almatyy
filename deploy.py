#!/usr/bin/env python
"""
Скрипт для развертывания парфюмерного магазина
"""

import os
import sys
import django
from django.core.management import execute_from_command_line

def deploy():
    """Выполняет команды для развертывания"""
    
    print("🚀 Начинаем развертывание парфюмерного магазина...")
    
    # Установка переменной окружения
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'perfume_shop.settings')
    
    # Инициализация Django
    django.setup()
    
    print("📦 Собираем статические файлы...")
    execute_from_command_line(['manage.py', 'collectstatic', '--noinput'])
    
    print("🗄️ Выполняем миграции...")
    execute_from_command_line(['manage.py', 'migrate'])
    
    print("👤 Создаем суперпользователя...")
    try:
        execute_from_command_line(['manage.py', 'createsuperuser', '--noinput'])
    except:
        print("⚠️ Суперпользователь уже существует или произошла ошибка")
    
    print("✅ Развертывание завершено!")
    print("\n📋 Следующие шаги:")
    print("1. Настройте переменные окружения")
    print("2. Запустите сервер: gunicorn perfume_shop.wsgi")
    print("3. Настройте веб-сервер (nginx/apache)")
    print("4. Настройте SSL сертификат")

if __name__ == '__main__':
    deploy()
