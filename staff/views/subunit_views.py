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
from forcemap.models import Subunit

# forms
from forcemap.forms.subunit_forms import SubunitCreationForm


@login_required
@user_passes_test(staff_required)
def subunit_list(request: HttpRequest) -> HttpResponse:
    """Tela de listagem e controle de subunidades"""

    if request.method == 'POST':
        form = SubunitCreationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(request, "Subunidade adicionada com sucesso!")
            return redirect('subunit-list')

        else:
            messages.error(request, "Erro ao adicionar subunidade!")

    else:
        form = SubunitCreationForm()

    subunits = Subunit.objects.filter(is_active=True)

    context = {
        'subunits': subunits,

        # forms
        'form': form,
        
        # página atual
        'subunit_page': True,
    }

    return render(request, 'staff/manage.html', context)


@login_required
@user_passes_test(staff_required)
def subunit_update(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de atualização da subunidade passada pelo id"""

    subunit = get_object_or_404(Subunit, pk=id, is_active=True)

    if request.method == 'POST':
        form = SubunitCreationForm(request.POST, instance=subunit)

        if form.is_valid():
            form.save()

            messages.success(request, "Subunidade atualizada com sucesso!")
            return redirect('subunit-list')

        else:
            messages.error(request, "Erro ao atualizar subunidade!")

    else:
        form = SubunitCreationForm(instance=subunit)

    subunits = Subunit.objects.filter(is_active=True)

    context = {
        'subunit': subunit,
        'subunits': subunits,

        # forms
        'form': form,
        
        # página atual
        'subunit_page': True,

        # estado de edição
        'editing': True
    }

    return render(request, 'staff/manage.html', context)


@login_required
@user_passes_test(staff_required)
def subunit_soft_delete(request: HttpRequest, id: int) -> HttpResponse:
    """Desativa uma subunidade pelo id"""

    subunit = get_object_or_404(Subunit, pk=id, is_active=True)
    subunit.is_active=False
    subunit.save(update_fields=['is_active'])

    messages.success(request, "Subunidade desativada com sucesso!")
    return redirect('subunit-list')
