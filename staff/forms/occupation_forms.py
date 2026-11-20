from django import forms

# models
from ..models import Occupation


class OccupationCreationForm(forms.ModelForm):
    """Formulário de criação/edição de ocupações"""

    class Meta:
        model = Occupation

        fields = [
            'name'
        ]

        labels = {
            'name': "Nome ocupação",
        }

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                    'placeholder': "informe o nome da Seção ou Função..."
                }
            )
        }
