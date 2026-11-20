from django import forms

# models
from ..models import Graduation


class GraduationCreationForm(forms.ModelForm):
    """Formulário de criação/edição de graduações"""

    class Meta:
        model = Graduation

        fields = [
            'name',
            'order'
        ]

        labels = {
            'name': "Nome ocupação",
            'order': "Antiguidade"
        }

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                    'placeholder': "informe o nome da Seção ou Função..."
                }
            ),
            'order': forms.NumberInput(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                    'placeholder': "antiguidade, o menor nº é mais antigo..."
                }
            )
        }
