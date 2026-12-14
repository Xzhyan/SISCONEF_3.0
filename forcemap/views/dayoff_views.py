# shortcuts
from django.shortcuts import render, redirect, get_object_or_404

# http
from django.http import HttpRequest, HttpResponse

# contrib
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages

# core
from core.helpers import roles_required

# models
from ..models import Dayoff, Military
from staff.models import Subunit

# forms
from ..forms.dayoff_form import DayoffCreationForm


@login_required
@user_passes_test(roles_required)
def dayoff_list(request: HttpRequest) -> HttpResponse:
    """Tela de listagem de dispensas longas e férias"""

    # Subunidade do usuário logado
    subunit = Subunit.objects.filter(
        manager=request.user
    ).first()

    militaries = Military.objects.filter(
        subunit=subunit,
        is_active=True
    ).exclude(
        dayoffs__is_active=True
    )

    dayoffs = Dayoff.objects.filter(
        military__subunit=subunit,
        is_active=True
    )

    context = {
        'subunit': subunit,
        'militaries': militaries,
        'dayoffs': dayoffs
    }

    return render(request, 'forcemap/dayoff/dayoffs.html', context)


@login_required
@user_passes_test(roles_required)
def dayoff_create(request: HttpResponse, id: int) -> HttpResponse:
    """Tela de registro de férias ou dispensa longa"""

    military = get_object_or_404(Military, pk=id)

    if request.method == 'POST':
        form = DayoffCreationForm(request.POST)

        if form.is_valid():
            dayoff = form.save(commit=False)
            dayoff.military = military
            dayoff.save()

            messages.success(request, "Férias/Dispensa registrada com sucesso!")
            return redirect('dayoff-list')

        else:
            messages.error(request, "Erro ao registrar Férias/Dispensa!")

    else:
        form = DayoffCreationForm()

    context = {
        'military': military,

        # forms
        'form': form,
    }

    return render(request, 'forcemap/dayoff/create.html', context)


@login_required
@user_passes_test(roles_required)
def dayoff_delete(request: HttpRequest, id: int) -> HttpResponse:
    """Desativa o dayoff conforme o id passado"""

    dayoff = get_object_or_404(Dayoff, pk=id)
    dayoff.is_active=False
    dayoff.save()

    messages.success(request, "Férias/Dispensa excluída!")
    return redirect('dayoff-list')
