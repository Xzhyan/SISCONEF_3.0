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
from ..models import Military
from staff.models import Subunit

# forms
from ..forms.military_form import MilitaryCreationForm, MilitaryMultiCreationForm, ChangeSubunitForm


@login_required
@user_passes_test(roles_required)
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
    ).order_by('graduation__order')

    context = {
        'subunit': subunit,
        'militaries': militaries,

        # forms
        'form': form,
    }

    return render(request, 'forcemap/military/militaries.html', context)


@login_required
@user_passes_test(roles_required)
def military_create(request: HttpRequest) -> HttpResponse:
    """Tela de criação de vários militares"""

    # Subunidade do usuário logado
    subunit = Subunit.objects.filter(
        manager=request.user
    ).first()

    if request.method == 'POST':
        form = MilitaryMultiCreationForm(request.POST)

        if form.is_valid():
            graduation = form.cleaned_data['graduation']
            occupation = form.cleaned_data['occupation']

            # campos dinâmicos
            numbers = request.POST.getlist('number[]')
            names = request.POST.getlist('name[]')

            # ADICIONAR UMA VERIFICAÇÃO DE ADICIONAR MULTIPLOS MILITARES

            for number, name in zip(numbers, names):
                Military.objects.create(
                    subunit=subunit,
                    graduation=graduation,
                    number=int(number) if number.strip() else None,
                    name=name,
                    occupation=occupation
                )

            messages.success(request, "Militares criados com sucesso!")
            return redirect('military-list')

        else:
            messages.error(request, "Erro ao criar os militares!")

    else:
        form = MilitaryMultiCreationForm()

    context = {
        # forms
        'form': form,
    }

    return render(request, 'forcemap/military/create.html', context)


@login_required
@user_passes_test(roles_required)
def military_update(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de listagem e controle de militares"""

    # Militar que vai ser editado
    military = get_object_or_404(Military, pk=id)

    # Subunidade do usuário logado
    subunit = Subunit.objects.filter(
        manager=request.user
    ).first()

    if request.method == 'POST':
        form = MilitaryCreationForm(request.POST, instance=military)

        if form.is_valid():
            form.save()

            messages.success(request, "Militar atualizado com sucesso!")
            return redirect('military-list')

        else:
            messages.error(request, "Erro ao atualizar militar!")

    else:
        form = MilitaryCreationForm(instance=military)

    militaries = Military.objects.filter(
        subunit=subunit,
        is_active=True
    )

    context = {
        'subunit': subunit,
        'military': military,
        'militaries': militaries,

        # forms
        'form': form,

        # estado de edição
        'editing': True
    }

    return render(request, 'forcemap/military/militaries.html', context)


@login_required
@user_passes_test(roles_required)
def military_delete(request: HttpRequest, id: int) -> HttpResponse:
    """Desativa um militar conforme id passado"""

    military = get_object_or_404(Military, pk=id)
    military.is_active = False
    military.save()

    messages.success(request, "Militar desativado com sucesso!")
    return redirect('military-list')


@login_required
@user_passes_test(roles_required)
def change_subunit(request: HttpRequest, id: int) -> HttpResponse:
    """Tela para alterar a subunidade do militar"""

    military = get_object_or_404(Military, pk=id)

    if request.method == 'POST':
        form = ChangeSubunitForm(request.POST, instance=military)

        if form.is_valid():
            form.save()

            messages.success(request, "Militar transferido com sucesso!")
            return redirect('military-list')

        else:
            messages.error(request, "Erro ao transferir o militar!")

    else:
        form = ChangeSubunitForm(instance=military) 

    context = {
        'military': military,

        # forms
        'form': form
    }

    return render(request, 'forcemap/military/change_subunit.html', context)
