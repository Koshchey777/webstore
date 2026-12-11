from django.core.management.base import BaseCommand

from catalog.models import Category, Product


class Command(BaseCommand):
    help = "Add test products to the database"

    def handle(self, *args, **kwargs):

        Product.objects.all().delete()
        Category.objects.all().delete()
        self.stdout.write(
            self.style.WARNING("Все существующие товары и категории удалены")
        )

        vegetables, _ = Category.objects.get_or_create(name_category="Овощи")

        products = [
            {
                "name_product": "Томат",
                "description": "Красный овощ",
                "category": vegetables,
                "price": 3,
                "created_at": "2026-12-11",
                "updated_at": "2026-12-11",
            },
            {
                "name_product": "Огурец",
                "description": "Зеленый овощ",
                "category": vegetables,
                "price": 3,
                "created_at": "2026-12-11",
                "updated_at": "2026-12-11",
            },
        ]

        for product in products:
            product_, created = Product.objects.get_or_create(**product)
            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"Successfully added product: {product_.name_product} {product_.price}"
                    )
                )
            else:
                self.stdout.write(
                    self.style.WARNING(
                        f"Product already exists: {product_.name_product} {product_.price}"
                    )
                )
