#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'perfume_shop.settings')
django.setup()

from shop.models import Category, Brand, Product, Banner
from django.core.files.base import ContentFile
from PIL import Image
import io

def create_test_data():
    print("Создание тестовых данных...")
    
    # Создаем категории
    categories_data = [
        {'name': 'Женская парфюмерия', 'slug': 'female-perfume', 'description': 'Элегантные ароматы для женщин'},
        {'name': 'Мужская парфюмерия', 'slug': 'male-perfume', 'description': 'Сильные и мужественные ароматы'},
        {'name': 'Унисекс парфюмерия', 'slug': 'unisex-perfume', 'description': 'Универсальные ароматы для всех'},
        {'name': 'Нишевая парфюмерия', 'slug': 'niche-perfume', 'description': 'Эксклюзивные ароматы'},
        {'name': 'Парфюмерная вода', 'slug': 'eau-de-parfum', 'description': 'Концентрированные ароматы'},
        {'name': 'Туалетная вода', 'slug': 'eau-de-toilette', 'description': 'Легкие и свежие ароматы'},
    ]
    
    categories = []
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            slug=cat_data['slug'],
            defaults=cat_data
        )
        categories.append(category)
        if created:
            print(f"Создана категория: {category.name}")
    
    # Создаем бренды
    brands_data = [
        {'name': 'Chanel', 'slug': 'chanel', 'description': 'Французский дом моды'},
        {'name': 'Dior', 'slug': 'dior', 'description': 'Французский дом моды'},
        {'name': 'Versace', 'slug': 'versace', 'description': 'Итальянский дом моды'},
        {'name': 'Tom Ford', 'slug': 'tom-ford', 'description': 'Американский дизайнер'},
        {'name': 'Yves Saint Laurent', 'slug': 'ysl', 'description': 'Французский дом моды'},
        {'name': 'Gucci', 'slug': 'gucci', 'description': 'Итальянский дом моды'},
        {'name': 'Prada', 'slug': 'prada', 'description': 'Итальянский дом моды'},
        {'name': 'Armani', 'slug': 'armani', 'description': 'Итальянский дом моды'},
    ]
    
    brands = []
    for brand_data in brands_data:
        brand, created = Brand.objects.get_or_create(
            slug=brand_data['slug'],
            defaults=brand_data
        )
        brands.append(brand)
        if created:
            print(f"Создан бренд: {brand.name}")
    
    # Создаем тестовые продукты
    products_data = [
        {
            'name': 'Chanel No. 5', 'slug': 'chanel-no-5', 'brand': brands[0], 'category': categories[0],
            'gender': 'female', 'price': 8500, 'volume': '50ml', 'concentration': 'Eau de Parfum',
            'short_description': 'Классический женский аромат от Chanel',
            'description': 'Chanel No. 5 - это культовый женский аромат, созданный в 1921 году. Смесь розы, жасмина и альдегидов создает неповторимый букет.',
            'is_featured': True
        },
        {
            'name': 'Dior Sauvage', 'slug': 'dior-sauvage', 'brand': brands[1], 'category': categories[1],
            'gender': 'male', 'price': 6500, 'volume': '60ml', 'concentration': 'Eau de Toilette',
            'short_description': 'Дикий и страстный мужской аромат',
            'description': 'Dior Sauvage - это современный мужской аромат, вдохновленный дикой природой. Нота бергамота, перца и амброксана создают мощный и притягательный аромат.',
            'is_featured': True
        },
        {
            'name': 'Versace Eros', 'slug': 'versace-eros', 'brand': brands[2], 'category': categories[1],
            'gender': 'male', 'price': 4800, 'volume': '50ml', 'concentration': 'Eau de Toilette',
            'short_description': 'Страстный и чувственный аромат',
            'description': 'Versace Eros - это мужской аромат, посвященный богу любви. Мята, зеленое яблоко и тонированная древесина создают соблазнительный букет.',
        },
        {
            'name': 'Tom Ford Black Orchid', 'slug': 'tom-ford-black-orchid', 'brand': brands[3], 'category': categories[0],
            'gender': 'female', 'price': 12000, 'volume': '50ml', 'concentration': 'Eau de Parfum',
            'short_description': 'Эксклюзивный и загадочный аромат',
            'description': 'Tom Ford Black Orchid - это роскошный женский аромат с нотами черной орхидеи, шоколада и пачули.',
            'is_featured': True
        },
        {
            'name': 'YSL Libre', 'slug': 'ysl-libre', 'brand': brands[4], 'category': categories[0],
            'gender': 'female', 'price': 7200, 'volume': '50ml', 'concentration': 'Eau de Parfum',
            'short_description': 'Свободный и независимый аромат',
            'description': 'YSL Libre - это современный женский аромат о свободе и независимости. Лаванда, апельсин и ваниль создают элегантный и чувственный букет.',
        },
        {
            'name': 'Gucci Guilty', 'slug': 'gucci-guilty', 'brand': brands[5], 'category': categories[2],
            'gender': 'unisex', 'price': 5800, 'volume': '50ml', 'concentration': 'Eau de Toilette',
            'short_description': 'Соблазнительный унисекс аромат',
            'description': 'Gucci Guilty - это соблазнительный унисекс аромат с нотами мандарина, персика и амбры.',
        },
        {
            'name': 'Prada Luna Rossa', 'slug': 'prada-luna-rossa', 'brand': brands[6], 'category': categories[1],
            'gender': 'male', 'price': 5500, 'volume': '50ml', 'concentration': 'Eau de Toilette',
            'short_description': 'Спортивный и энергичный аромат',
            'description': 'Prada Luna Rossa - это мужской аромат, вдохновленный парусным спортом. Лаванда, мята и амброксан создают свежий и энергичный букет.',
        },
        {
            'name': 'Armani Code', 'slug': 'armani-code', 'brand': brands[7], 'category': categories[1],
            'gender': 'male', 'price': 4500, 'volume': '50ml', 'concentration': 'Eau de Toilette',
            'short_description': 'Элегантный и утонченный аромат',
            'description': 'Armani Code - это мужской аромат с нотами лимона, оливкового дерева и табака.',
        }
    ]
    
    for product_data in products_data:
        product, created = Product.objects.get_or_create(
            slug=product_data['slug'],
            defaults=product_data
        )
        if created:
            print(f"Создан товар: {product.name}")
    
    # Создаем баннеры
    banners_data = [
        {
            'title': 'Новая коллекция парфюмерии',
            'subtitle': 'Откройте для себя эксклюзивные ароматы',
            'link': '/catalog/'
        },
        {
            'title': 'Скидки до 30%',
            'subtitle': 'На весь ассортимент парфюмерии',
            'link': '/catalog/'
        },
        {
            'title': 'Бесплатная доставка',
            'subtitle': 'По всей России при заказе от 3000 рублей',
            'link': '/contacts/'
        }
    ]
    
    for i, banner_data in enumerate(banners_data):
        banner, created = Banner.objects.get_or_create(
            title=banner_data['title'],
            defaults={
                **banner_data,
                'order': i + 1,
                'is_active': True
            }
        )
        if created:
            print(f"Создан баннер: {banner.title}")
    
    print("\nТестовые данные успешно созданы!")
    print(f"Создано категорий: {len(categories)}")
    print(f"Создано брендов: {len(brands)}")
    print(f"Создано товаров: {Product.objects.count()}")
    print(f"Создано баннеров: {Banner.objects.count()}")

if __name__ == '__main__':
    create_test_data()
