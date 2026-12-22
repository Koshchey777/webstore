from django.urls import include, path

from .views import (ArticleCreateView, ArticleDeleteView, ArticleDetailView,
                    ArticleListView, ArticleUpdateView)

app_name = "blog"

urlpatterns = [
    path("", ArticleListView.as_view(), name="article_list"),
    path("create/", ArticleCreateView.as_view(), name="article_form"),
    path("blog/<int:pk>/update/", ArticleUpdateView.as_view(), name="article_update"),
    path("<int:pk>/", ArticleDetailView.as_view(), name="article_detail"),
    path("delete/<int:pk>/", ArticleDeleteView.as_view(), name="article_delete"),
]
