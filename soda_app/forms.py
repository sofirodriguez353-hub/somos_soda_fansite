from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import ComentarioFan


class ComentarioFanForm(forms.ModelForm):
    class Meta:
        model = ComentarioFan
        fields = ['nombre', 'pais', 'cancion_favorita', 'mensaje']


class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Correo electrónico")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ['username', 'email']