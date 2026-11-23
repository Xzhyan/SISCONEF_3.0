# forms
from django import forms

# models
from ..models import Dayoff


class DayoffCreationForm(forms.ModelForm):
    """Formulário de criação/alteração de dispensas longas"""

    class Meta:
        model = Dayoff

        fields = [
            'military',
            'destination',
            'date_start',
            'date_end'
        ]

        labels = {
            'military': "Militar",
            'destination': "Destino",
            'date_start': "Data de início",
            'date_end': "Data de fim"
        }

        widgets = {
            'military': forms.Select(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            ),
            
            'destination': forms.Select(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            ),

            'date_start': forms.DateInput(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            ),

            'date_end': forms.DateInput(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            )
        }
