# django forms
from django import forms

# contrib
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm, PasswordChangeForm

User = get_user_model()


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Nome de usuário",
        widget=forms.TextInput(
            attrs={
                'class': "",
                'placeholder': "informe o seu nome de usuário..."
            }
        )
    )

    password = forms.CharField(
        label="Senha de acesso",
        widget=forms.PasswordInput(
            attrs={
                'class': "",
                'placeholder': ""
            }
        )
    )
