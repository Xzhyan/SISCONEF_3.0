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
from ..models import Graduation

# forms
from ..forms.graduation_forms import GraduationCreationForm


@login_required
@user_passes_test(staff_required)
def graduation_list(request: HttpRequest) -> HttpResponse:
    """Tela de listagem e controle de graduações"""

    graduations = Graduation.objects.filter(is_active=True).order_by('order')

    # Futuramente implementar auto correção da ordem de antiguidade
    # Ordem de antiguidade conforme 'order'
    last_order = Graduation.objects.filter(
        is_active=True
    ).aggregate(Max('order'))['order__max']

    next_order = (last_order or 0) + 1

    if request.method == 'POST':
        form = GraduationCreationForm(request.POST)

        if form.is_valid():
            graduation = form.save(commit=False)
            graduation.order = next_order
            graduation.save()

            messages.success(request, "Graduação adicionada com sucesso!")
            return redirect('graduation-list')

        else:
            messages.error(request, "Erro ao adicionar graduação!")

    else:
        form = GraduationCreationForm()

    context = {
        'graduations': graduations,

        # forms
        'form': form,
        
        # página atual
        'graduation_page': True,
    }

    return render(request, 'staff/manage.html', context)


@login_required
@user_passes_test(staff_required)
def graduation_update(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de atualização de graduação passada pelo id"""

    graduation = get_object_or_404(Graduation, pk=id, is_active=True)

    if request.method == 'POST':
        form = GraduationCreationForm(request.POST, instance=graduation)

        if form.is_valid():
            form.save()

            messages.success(request, "Graduação atualizada com sucesso!")
            return redirect('graduation-list')

        else:
            messages.error(request, "Erro ao atualizar graduação!")

    else:
        form = GraduationCreationForm(instance=graduation)

    graduations = Graduation.objects.filter(is_active=True).order_by('order')

    context = {
        'graduation': graduation,
        'graduations': graduations,

        # forms
        'form': form,
        
        # página atual
        'graduation_page': True,

        # estado de edição
        'editing': True
    }

    return render(request, 'staff/manage.html', context)


@login_required
@user_passes_test(staff_required)
def graduation_soft_delete(request: HttpRequest, id: int) -> HttpResponse:
    """Desativa uma graduação pelo id"""

    graduation = get_object_or_404(Graduation, pk=id, is_active=True)
    graduation.is_active=False
    graduation.save(update_fields=['is_active'])

    messages.success(request, "Graduação desativada com sucesso!")
    return redirect('graduation-list')
