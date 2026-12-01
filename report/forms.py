# forms
from django import forms

# models
from staff.models import Subunit, Graduation, Occupation, Destination


class FiltersForm(forms.Form):
    """Formulário para filtrar os relatórios"""

    date = forms.DateField(
        label="Data",
        widget=forms.DateInput(
            attrs={
                'type': 'date',
                'class': "w-full bg-white hover:bg-gray-50 transition outline-none border border-gray-300 rounded-md shadow-md p-2"
            }
        )
    )

    subunit = forms.ModelChoiceField(
        queryset=Subunit.objects.filter(is_active=True),
        label="Subunidade",
        widget=forms.CheckboxSelectMultiple(
            attrs={
                'class': "w-6 h-6"
            }
        )
    )

    graduation = forms.ModelChoiceField(
        queryset=Graduation.objects.filter(is_active=True),
        label="Graduações",
        widget=forms.CheckboxSelectMultiple(
            attrs={
                'class': "w-6 h-6"
            }
        )  
    )

    destination = forms.ModelChoiceField(
        queryset=Destination.objects.filter(is_active=True),
        label="Destinos",
        widget=forms.CheckboxSelectMultiple(
            attrs={
                'class': "w-6 h-6"
            }
        )
    )
