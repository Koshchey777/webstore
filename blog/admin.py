from django.contrib import admin

from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        "title_article",
        "created_at",
        "publication_indicator",
        "number_views",
    )
    list_filter = ("publication_indicator", "created_at")
    search_fields = ("title_article", "content")
    ordering = ("created_at",)
