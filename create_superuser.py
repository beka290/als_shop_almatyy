#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'perfume_shop.settings')
django.setup()

from accounts.models import CustomUser

# Создаем суперпользователя
if not CustomUser.objects.filter(username='admin').exists():
    CustomUser.objects.create_superuser(
        username='admin',
        email='admin@example.com',
        password='admin123',
        first_name='Администратор',
        last_name='Системы'
    )
    print("Суперпользователь создан:")
    print("Email: admin@example.com")
    print("Пароль: admin123")
else:
    print("Суперпользователь уже существует")

# Создаем обычного пользователя
if not CustomUser.objects.filter(username='user').exists():
    CustomUser.objects.create_user(
        username='user',
        email='user@example.com',
        password='user123',
        first_name='Тестовый',
        last_name='Пользователь'
    )
    print("Обычный пользователь создан:")
    print("Email: user@example.com")
    print("Пароль: user123")
else:
    print("Обычный пользователь уже существует")
