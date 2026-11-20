from django import forms

# models
from ..models import Destination


class DestinationCreationForm(forms.ModelForm):
    """Formulário de criação/edição de destinos"""

    class Meta:
        model = Destination

        fields = [
            'name',
            'dayoff'
        ]

        labels = {
            'name': "Nome ocupação",
            'dayoff': "Dispensa longa"
        }

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                    'placeholder': "informe o nome da Seção ou Função..."
                }
            ),
            'dayoff': forms.CheckboxInput(
                attrs={
                    'class': "h-4 w-4 rounded border-gray-300 text-indigo-600 focus:ring-indigo-500 cursor-pointer",
                }
            )
        }
