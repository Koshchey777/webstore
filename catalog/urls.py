from django.urls import include, path

from .views import (ProductDetailView, ProductListView, ProductTemplateView,
                    RegistrationView)

app_name = "catalog"

urlpatterns = [
    path("", ProductListView.as_view(), name="product_list"),
    path("catalog/<int:pk>/", ProductDetailView.as_view(), name="product_detail"),
    path("contacts/", ProductTemplateView.as_view(), name="contacts"),
    path("contacts/registration/", RegistrationView.as_view(), name="registration"),
]
