from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import DetailView, FormView, ListView, TemplateView

from catalog.models import Product

from .forms import RegistrationForm


class ProductListView(ListView):
    model = Product


class ProductTemplateView(TemplateView):
    template_name = "catalog/contacts.html"


class RegistrationView(FormView):
    template_name = "catalog/contacts.html"
    form_class = RegistrationForm

    def form_valid(self, form):
        name = form.cleaned_data["name"]
        return HttpResponse(f"Спасибо, {name}! Ваши данные получены.")


# def registration(request):
#     if request.method == "POST":
#         name = request.POST.get("name")
#         phone = request.POST.get("phone")
#         message = request.POST.get("message")
#         return HttpResponse(f"Спасибо, {name}! Ваши данные получены")
#     return render(request, "catalog/contacts.html")


class ProductDetailView(DetailView):
    model = Product
