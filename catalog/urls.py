from django.urls import include, path

from . import views

app_name = 'catalog'

urlpatterns = [
    path("", views.home, name="home"),
    path("catalog/<int:pk>/", views.product_detail, name="product_detail"),
    path("contacts/", views.contacts, name="contacts"),
    path("contacts/registration/", views.registration, name="registration"),
]
