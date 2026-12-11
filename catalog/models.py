from django.db import models


class Category(models.Model):
    name_category = models.CharField(
        max_length=150,
        verbose_name="Название категории товаров",
        help_text="Введите название категории товаров",
    )
    description_category = models.TextField(
        blank=True,
        null=True,
        verbose_name="Описание категории",
        help_text="Введите описание категории",
    )

    def __str__(self):
        return self.name_category

    class Meta:
        verbose_name = "категория"
        verbose_name_plural = "категории"


class Product(models.Model):
    name_product = models.CharField(
        max_length=100,
        verbose_name="Название товара",
        help_text="Введите название товара",
    )
    description = models.TextField(
        verbose_name="Описание товара", help_text="Введите описание товара"
    )
    photo = models.ImageField(
        verbose_name="Фото товара",
        help_text="Загрузите фото товара",
        upload_to="products/photos",
        blank=True,
        null=True,
    )
    category = models.ForeignKey(
        Category,
        verbose_name="Категория товара",
        help_text="Выберите категорию товара",
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
    )
    price = models.IntegerField(verbose_name="Цена", help_text="Введите цену товара")
    created_at = models.DateField(verbose_name="Дата создания")
    updated_at = models.DateField(verbose_name="Дата последнего изменения")

    def __str__(self):
        return f"{self.name_product}, {self.price}"

    class Meta:
        verbose_name = "товар"
        verbose_name_plural = "товары"
        ordering = ["price", "updated_at"]
