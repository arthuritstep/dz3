from django.db import transaction
from .models import Product


def reserve_product(product_id, quantity):

    if quantity <= 0:
        return "Ошибка: количество должно быть больше нуля"

    try:
        product = Product.objects.select_for_update().get(
            id=product_id
        )

        if product.stock < quantity:
            return "Ошибка: недостаточно товара на складе"

        product.stock -= quantity
        product.save()

        return f"Товар {product.name} успешно забронирован"

    except Product.DoesNotExist:
        return "Ошибка: товар не найден"

    except Exception:
        raise