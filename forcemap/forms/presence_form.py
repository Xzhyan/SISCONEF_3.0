# forms
from django import forms

# models
from ..models import Presence
from staff.models import Destination


class PresenceCreationForm(forms.ModelForm):
    """Formulário de criação/alteração de presença"""

    class Meta:
        model = Presence

        fields = [
            'destination',
        ]

        labels = {
            'destination': "Destino"
        }

        widgets = {
            'destination': forms.Select(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['destination'].queryset = Destination.objects.filter(
                dayoff=False,
                is_active=True
            ).order_by('id')

        self.fields['destination'].empty_label = None

        default_destination = self.fields['destination'].queryset.first()

        if default_destination:
            self.fields['destination'].initial = default_destination.pk
