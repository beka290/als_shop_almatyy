#!/usr/bin/env python
import os
import django
from PIL import Image, ImageDraw, ImageFont
import io

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'perfume_shop.settings')
django.setup()

from shop.models import Category, Banner

def create_placeholder_image(text, width=400, height=300, bg_color=(240, 240, 240), text_color=(100, 100, 100)):
    """Создает изображение-заглушку с текстом"""
    # Создаем изображение
    img = Image.new('RGB', (width, height), bg_color)
    draw = ImageDraw.Draw(img)
    
    # Пытаемся использовать системный шрифт
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 20)
        except:
            font = ImageFont.load_default()
    
    # Получаем размеры текста
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Центрируем текст
    x = (width - text_width) // 2
    y = (height - text_height) // 2
    
    # Рисуем текст
    draw.text((x, y), text, fill=text_color, font=font)
    
    return img

def add_category_images():
    """Добавляет изображения-заглушки к категориям"""
    categories = Category.objects.all()
    
    for category in categories:
        if not category.image or not category.image.name:
            # Создаем изображение-заглушку
            img = create_placeholder_image(
                category.name,
                width=300,
                height=200,
                bg_color=(220, 220, 255),
                text_color=(80, 80, 80)
            )
            
            # Сохраняем в байты
            img_io = io.BytesIO()
            img.save(img_io, format='PNG')
            img_io.seek(0)
            
            # Создаем файл изображения
            from django.core.files.base import ContentFile
            filename = f"{category.slug}_category.png"
            category.image.save(filename, ContentFile(img_io.getvalue()), save=True)
            
            print(f"Добавлено изображение для категории: {category.name}")

def add_banner_images():
    """Добавляет изображения-заглушки к баннерам"""
    banners = Banner.objects.all()
    
    for i, banner in enumerate(banners):
        if not banner.image or not banner.image.name:
            # Создаем изображение-заглушку с градиентом
            img = Image.new('RGB', (1200, 400), (100, 100, 100))
            draw = ImageDraw.Draw(img)
            
            # Рисуем градиент
            for y in range(400):
                color_value = int(100 + (y / 400) * 100)
                draw.line([(0, y), (1200, y)], fill=(color_value, color_value, color_value))
            
            # Добавляем текст
            try:
                font = ImageFont.truetype("arial.ttf", 36)
            except:
                try:
                    font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 36)
                except:
                    font = ImageFont.load_default()
            
            # Получаем размеры текста
            bbox = draw.textbbox((0, 0), banner.title, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            
            # Центрируем текст
            x = (1200 - text_width) // 2
            y = (400 - text_height) // 2
            
            # Рисуем текст
            draw.text((x, y), banner.title, fill=(255, 255, 255), font=font)
            
            # Сохраняем в байты
            img_io = io.BytesIO()
            img.save(img_io, format='PNG')
            img_io.seek(0)
            
            # Создаем файл изображения
            from django.core.files.base import ContentFile
            filename = f"banner_{i+1}.png"
            banner.image.save(filename, ContentFile(img_io.getvalue()), save=True)
            
            print(f"Добавлено изображение для баннера: {banner.title}")

if __name__ == '__main__':
    add_category_images()
    add_banner_images()
    print("Изображения для категорий и баннеров созданы!")
