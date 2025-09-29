#!/usr/bin/env python
import os
import django
from PIL import Image, ImageDraw, ImageFont
import io

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'perfume_shop.settings')
django.setup()

from shop.models import Product

def create_placeholder_image(text, width=400, height=400, bg_color=(240, 240, 240), text_color=(100, 100, 100)):
    """Создает изображение-заглушку с текстом"""
    # Создаем изображение
    img = Image.new('RGB', (width, height), bg_color)
    draw = ImageDraw.Draw(img)
    
    # Пытаемся использовать системный шрифт
    try:
        font = ImageFont.truetype("arial.ttf", 24)
    except:
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 24)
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

def add_placeholder_images():
    """Добавляет изображения-заглушки к товарам без изображений"""
    products = Product.objects.all()
    
    for product in products:
        if not product.image or not product.image.name:
            # Создаем изображение-заглушку
            img = create_placeholder_image(
                f"{product.brand.name}\n{product.name}",
                width=400,
                height=400
            )
            
            # Сохраняем в байты
            img_io = io.BytesIO()
            img.save(img_io, format='PNG')
            img_io.seek(0)
            
            # Создаем файл изображения
            from django.core.files.base import ContentFile
            filename = f"{product.slug}_placeholder.png"
            product.image.save(filename, ContentFile(img_io.getvalue()), save=True)
            
            print(f"Добавлено изображение для товара: {product.name}")

if __name__ == '__main__':
    add_placeholder_images()
    print("Изображения-заглушки созданы!")
