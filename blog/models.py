from django.db import models


class Article(models.Model):
    title_article = models.CharField(max_length=200, verbose_name="Заголовок")
    content = models.TextField(verbose_name="Содержимое")
    preview = models.ImageField(
        verbose_name="Изображение",
        upload_to="blog_photos/photos",
        null=True,
        blank=True,
    )
    created_at = models.DateField(verbose_name="Дата создания", auto_now_add=True)
    publication_indicator = models.BooleanField(
        verbose_name="Признак публикации", default=False
    )
    number_views = models.IntegerField(verbose_name="Количество просмотров", default=0)

    def __str__(self):
        return f"{self.title_article}, {self.created_at}"

    class Meta:
        verbose_name = "статья"
        verbose_name_plural = "статьи"
