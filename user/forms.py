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


class CustomUserCreateForm(UserCreationForm):
    username = forms.CharField(
        label="Nome de usuário",
        widget=forms.TextInput(
            attrs={
                'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                'placeholder': "informe o seu nome de usuário..."
            }
        )
    )

    password1 = forms.CharField(
        label="Senha de acesso",
        widget=forms.PasswordInput(
            attrs={
                'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                'placeholder': "informe a sua senha de acesso..."
            }
        )
    )

    password2 = forms.CharField(
        label="Senha de acesso",
        widget=forms.PasswordInput(
            attrs={
                'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                'placeholder': "informe a sua senha de acesso..."
            }
        )
    )

    class Meta:
        model = User

        fields = [
            'username',
            'role',
            'is_staff',
        ]

        labels = {
            'username': "Nome de usuário",
            'role': "Cargo",
            'is_staff': "Gerente"
        }

        widgets = {
            'role': forms.Select(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                }
            ),
            'is_staff': forms.CheckboxInput(
                attrs={
                    'class': "h-4 w-4 rounded border-gray-300 text-indigo-600 focus:ring-indigo-500 cursor-pointer",
                }
            )
        }


class CustomUserUpdateForm(forms.ModelForm):
    class Meta:
        model = User

        fields = [
            'username',
            'role',
            'is_staff',
        ]

        labels = {
            'username': "Nome de usuário",
            'role': "Cargo",
            'is_staff': "Gerente"
        }

        widgets = {
            'username': forms.TelInput(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                    'placeholder': "informe um nome de usuário..."
                }
            ),
            'role': forms.Select(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                }
            ),
            'is_staff': forms.CheckboxInput(
                attrs={
                    'class': "h-4 w-4 rounded border-gray-300 text-indigo-600 focus:ring-indigo-500 cursor-pointer",
                }
            )
        }


class CustomPasswordChangeForm(PasswordChangeForm):
    """Formulário de alteração de senha"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                'placeholder': field.label,
            })

        # Personalização individual
        self.fields['old_password'].label = 'Senha atual'
        self.fields['new_password1'].label = 'Nova senha'
        self.fields['new_password2'].label = 'Confirme a nova senha'

