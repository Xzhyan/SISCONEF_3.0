# forms
from django import forms

# db
from django.db.models import Q

# models
from ..models import Military
from staff.models import Graduation


class MilitaryCreationForm(forms.ModelForm):
    """Formulário de criação/alteração de militar"""

    class Meta:
        model = Military

        fields = [
            'graduation',
            'number',
            'name',
            'occupation'
        ]

        labels = {
            'graduation': "Graduação",
            'number': "Número",
            'name': "Nome",
            'occupation': "Ocupação (Seção ou função especifica)"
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
                    'placeholder': "use apenas se for o caso..."
                }
            ),

            'name': forms.TextInput(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2",
                    'placeholder': "apenas o nome de guerra do militar..."
                }
            ),

            'occupation': forms.Select(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['graduation'].queryset = Graduation.objects.filter(
            is_active=True
        ).order_by('order')

        self.fields['graduation'].empty_label = "selecione uma graduação"
        self.fields['occupation'].empty_label = "selecione uma ocupação"

    def clean(self):
        cleaned_data = super().clean()

        graduation = cleaned_data.get('graduation')
        name = cleaned_data.get('name')
        number = cleaned_data.get('number')

        if graduation and name:
            query = Q(name__iexact=name)

            if number is not None:
                query |= Q(number=number)

            militaries = Military.objects.filter(
                graduation=graduation
            ).filter(query)

            # Se estiver editando, exclui o próprio registro
            if self.instance.pk:
                militaries = militaries.exclude(
                    pk=self.instance.pk
                )

            if militaries.exists():
                raise forms.ValidationError(
                    "Já existe um militar com o mesmo nome ou número nesta graduação."
                )

        return cleaned_data


class MilitaryMultiCreationForm(forms.ModelForm):
    """Formulário para adicionar vários militares"""

    class Meta:
        model = Military

        fields = [
            'graduation',
            'occupation'
        ]

        labels = {
            'graduation': "Graduação",
            'occupation': "Ocupação (Seção ou função especifica)"
        }

        widgets = {
            'graduation': forms.Select(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            ),

            'occupation': forms.Select(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['graduation'].queryset = Graduation.objects.filter(
            is_active=True
        ).order_by('order')

        self.fields['graduation'].empty_label = "selecione uma graduação"
        self.fields['occupation'].empty_label = "selecione uma ocupação"


class ChangeSubunitForm(forms.ModelForm):
    """Formulário para trocar a subunidade do militar"""

    class Meta:
        model = Military

        fields = ['subunit']

        labels = {
            'subunit': "Nova subunidade"
        }

        widgets = {
            'subunit': forms.Select(
                attrs={
                    'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['subunit'].empty_label = "selecione uma subunidade"
