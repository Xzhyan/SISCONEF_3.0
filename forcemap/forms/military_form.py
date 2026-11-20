# forms
from django import forms

# models
from ..models import Military

class MilitaryCreationForm(forms.ModelForm):
    """Formulário de criação/alteração de militar"""

    class Meta:
        model = Military

        fields = [
            'graduation',
            'number',
            'name',
            'occupations'
        ]

        labels = {
            'graduation': "Graduação",
            'number': "Número",
            'name': "Nome",
            'occupations': "Ocupação (Seção ou função especifica)"
        }

        widgets = {
            'graduation': forms.Select(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            ),

            'number': forms.NumberInput(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                    'placeholder': "use apenas se for um militar com númeração..."
                }
            ),

            'name': forms.TextInput(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                    'placeholder': "apenas o nome de guerra do militar..."
                }
            ),

            'occupations': forms.SelectMultiple(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['graduation'].empty_label = "Selecione uma graduação"
