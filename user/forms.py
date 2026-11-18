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
                'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                'placeholder': "informe o seu nome de usuário..."
            }
        )
    )

    password = forms.CharField(
        label="Senha de acesso",
        widget=forms.PasswordInput(
            attrs={
                'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                'placeholder': "informe a sua senha de acesso..."
            }
        )
    )
