# forms
from django import forms

# models
from ..models import Dayoff
from staff.models import Destination


class DayoffCreationForm(forms.ModelForm):
    """Formulário de criação/alteração de dispensas longas"""

    class Meta:
        model = Dayoff

        fields = [
            'destination',
            'date_start',
            'date_end'
        ]

        labels = {
            'destination': "Destino",
            'date_start': "Data de início",
            'date_end': "Data de fim"
        }

        widgets = {
            'destination': forms.Select(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            ),

            'date_start': forms.DateInput(
                attrs={
                    'type': "date",
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            ),

            'date_end': forms.DateInput(
                attrs={
                    'type': "date",
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['destination'].queryset = Destination.objects.filter(dayoff=True)

        self.fields['destination'].empty_label = "selecione um destino"
