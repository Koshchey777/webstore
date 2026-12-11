from django.urls import include, path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("contacts/", views.contacts, name="contacts"),
    path("contacts/registration/", views.registration, name="registration"),
]
