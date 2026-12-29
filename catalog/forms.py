from django import forms


class RegistrationForm(forms.Form):
    name = forms.CharField(max_length=100, label="Имя")
    phone = forms.CharField(max_length=30, label="Телефон")
    message = forms.CharField(
        required=False,
        widget=forms.Textarea,
        label="Сообщение",
    )
