# shortcuts
from django.shortcuts import render, redirect

# http
from django.http import HttpRequest, HttpResponse

# contrib
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# core
from core.helpers import staff_required

# models
from ..models import Military
from staff.models import Subunit

# forms
from ..forms.military_form import MilitaryCreationForm


@login_required
def military_list(request: HttpRequest) -> HttpResponse:
    """Tela de listagem e controle de militares"""

    # Subunidade do usuário logado
    subunit = Subunit.objects.filter(
        manager=request.user
    ).first()

    if request.method == 'POST':
        form = MilitaryCreationForm(request.POST)

        if form.is_valid():
            military = form.save(commit=False)
            military.subunit = subunit
            military.save()

            messages.success(request, "Militar adicionado com sucesso!")
            return redirect('military-list')

        else:
            messages.error(request, "Erro ao adicionar militar!")

    else:
        form = MilitaryCreationForm()

    militaries = Military.objects.filter(
        subunit=subunit,
        is_active=True
    )

    # Desenvolver um sistema de criar grupos de graduações
    # Ai crio o grupo 'OFICIAIS' com as graduações de oficias
    # Isso para facilitar o controle e agrupar os militares por PDG

    context = {
        'subunit': subunit,
        'militaries': militaries,

        # forms
        'form': form,
    }

    return render(request, 'forcemap/military/militaries.html', context)


@login_required
def military_create(request: HttpRequest) -> HttpResponse:
    """Tela de criação de militar"""

    if request.method == 'POST':
        form = MilitaryCreationForm(request.POST)

        if form.is_valid():
            military = form.save(commit=False)
            military.subunit = subunit
            military.save()

            messages.success(request, "Militar adicionado com sucesso!")
            return redirect('military-list')

        else:
            messages.error(request, "Erro ao adicionar militar!")

    else:
        form = MilitaryCreationForm()

    context = {
        # forms
        'form': form,
    }

    return render(request, 'forcemap/military/create.html', context)
