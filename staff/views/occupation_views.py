# shortcuts
from django.shortcuts import render, redirect, get_object_or_404

# http
from django.http import HttpRequest, HttpResponse

# contrib
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages

# core
from core.helpers import staff_required

# models
from forcemap.models import Occupation

# forms
from forcemap.forms.occupation_forms import OccupationCreationForm


@login_required
@user_passes_test(staff_required)
def occupation_list(request: HttpRequest) -> HttpResponse:
    """Tela de listagem e controle de ocupações"""

    if request.method == 'POST':
        form = OccupationCreationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(request, "Ocupação adicionada com sucesso!")
            return redirect('occupation-list')

        else:
            messages.error(request, "Erro ao adicionar ocupação!")

    else:
        form = OccupationCreationForm()

    occupations = Occupation.objects.filter(is_active=True)

    context = {
        'occupations': occupations,

        # forms
        'form': form,
        
        # página atual
        'occupation_page': True,
    }

    return render(request, 'staff/manage.html', context)


@login_required
@user_passes_test(staff_required)
def occupation_update(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de atualização de ocupação passada pelo id"""

    occupation = get_object_or_404(Occupation, pk=id, is_active=True)

    if request.method == 'POST':
        form = OccupationCreationForm(request.POST, instance=occupation)

        if form.is_valid():
            form.save()

            messages.success(request, "Ocupação atualizada com sucesso!")
            return redirect('occupation-list')

        else:
            messages.error(request, "Erro ao atualizar ocupação!")

    else:
        form = OccupationCreationForm(instance=occupation)

    occupations = Occupation.objects.filter(is_active=True)

    context = {
        'occupation': occupation,
        'occupations': occupations,

        # forms
        'form': form,
        
        # página atual
        'occupation_page': True,

        # estado de edição
        'editing': True
    }

    return render(request, 'staff/manage.html', context)


@login_required
@user_passes_test(staff_required)
def occupation_soft_delete(request: HttpRequest, id: int) -> HttpResponse:
    """Desativa uma ocupação pelo id"""

    occupation = get_object_or_404(Occupation, pk=id, is_active=True)
    occupation.is_active=False
    occupation.save(update_fields=['is_active'])

    messages.success(request, "Ocupação desativada com sucesso!")
    return redirect('occupation-list')
