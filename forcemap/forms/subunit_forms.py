from django import forms

# models
from ..models import Subunit


class SubunitCreationForm(forms.ModelForm):
    """Formulário de criação/edição de subunidade"""

    class Meta:
        model = Subunit

        fields = [
            'name',
            'commander',
            'manager'
        ]

        labels = {
            'name': "Nome",
            'commander': "Comandante",
            'manager': "Gestor"
        }

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                    'placeholder': "informe o nome da subunidade, ex: 2ª BIA O"
                }
            ),
            'commander': forms.TextInput(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                    'placeholder': "informe o nome do cmt da BIA, ex: Cap Marchel"
                }
            ),
            'manager': forms.Select(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['manager'].empty_label = "selecione um usuário"
