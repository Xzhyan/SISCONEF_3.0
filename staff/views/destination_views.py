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
from forcemap.models import Destination

# forms
from forcemap.forms.destination_forms import DestinationCreationForm


@login_required
@user_passes_test(staff_required)
def destination_list(request: HttpRequest) -> HttpResponse:
    """Tela de listagem e controle de destinos"""

    if request.method == 'POST':
        form = DestinationCreationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(request, "Destino adicionado com sucesso!")
            return redirect('destination-list')

        else:
            messages.error(request, "Erro ao adicionar destino!")

    else:
        form = DestinationCreationForm()

    destinations = Destination.objects.filter(is_active=True)

    context = {
        'destinations': destinations,

        # forms
        'form': form,
        
        # página atual
        'destination_page': True,
    }

    return render(request, 'staff/manage.html', context)


@login_required
@user_passes_test(staff_required)
def destination_update(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de atualização de graduação passada pelo id"""

    destination = get_object_or_404(Destination, pk=id, is_active=True)

    if request.method == 'POST':
        form = DestinationCreationForm(request.POST, instance=destination)

        if form.is_valid():
            form.save()

            messages.success(request, "Destino atualizado com sucesso!")
            return redirect('destination-list')

        else:
            messages.error(request, "Erro ao atualizar destino!")

    else:
        form = DestinationCreationForm(instance=destination)

    destinations = Destination.objects.filter(is_active=True)

    context = {
        'destination': destination,
        'destinations': destinations,

        # forms
        'form': form,
        
        # página atual
        'destination_page': True,

        # estado de edição
        'editing': True
    }

    return render(request, 'staff/manage.html', context)


@login_required
@user_passes_test(staff_required)
def destination_soft_delete(request: HttpRequest, id: int) -> HttpResponse:
    """Desativa uma graduação pelo id"""

    destination = get_object_or_404(Destination, pk=id, is_active=True)
    destination.is_active=False
    destination.save(update_fields=['is_active'])

    messages.success(request, "Destino desativado com sucesso!")
    return redirect('destination-list')
