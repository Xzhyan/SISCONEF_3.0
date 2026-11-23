# shortcuts
from django.shortcuts import render, redirect, get_object_or_404

# db
from django.db.models import Max

# http
from django.http import HttpRequest, HttpResponse

# contrib
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages

# core
from core.helpers import staff_required

# models
from ..models import GraduationGroup

# forms
from ..forms.graduation_forms import GroupCreationForm


@login_required
@user_passes_test(staff_required)
def group_list(request: HttpRequest) -> HttpResponse:
    """Tela de listagem e controle de graduações"""

    groups = GraduationGroup.objects.filter(is_active=True)

    if request.method == 'POST':
        form = GroupCreationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(request, "Grupo adicionado com sucesso!")
            return redirect('group-list')

        else:
            messages.error(request, "Erro ao adicionar grupo!")

    else:
        form = GroupCreationForm()

    context = {
        'groups': groups,

        # forms
        'form': form,
        
        # página atual
        'group_page': True,
    }

    return render(request, 'staff/manage.html', context)


@login_required
@user_passes_test(staff_required)
def group_update(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de atualização de graduação passada pelo id"""

    group = get_object_or_404(GraduationGroup, pk=id, is_active=True)

    if request.method == 'POST':
        form = GroupCreationForm(request.POST, instance=group)

        if form.is_valid():
            form.save()

            messages.success(request, "Grupo atualizado com sucesso!")
            return redirect('group-list')

        else:
            messages.error(request, "Erro ao atualizar grupo!")

    else:
        form = GroupCreationForm(instance=group)

    groups = GraduationGroup.objects.filter(is_active=True)

    context = {
        'group': group,
        'groups': groups,

        # forms
        'form': form,
        
        # página atual
        'group_page': True,

        # estado de edição
        'editing': True
    }

    return render(request, 'staff/manage.html', context)


@login_required
@user_passes_test(staff_required)
def group_soft_delete(request: HttpRequest, id: int) -> HttpResponse:
    """Desativa uma graduação pelo id"""

    group = get_object_or_404(GraduationGroup, pk=id, is_active=True)
    group.is_active=False
    group.save(update_fields=['is_active'])

    messages.success(request, "Grupo desativada com sucesso!")
    return redirect('group-list')
