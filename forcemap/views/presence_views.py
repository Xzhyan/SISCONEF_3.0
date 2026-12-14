# shortcuts
from django.shortcuts import render, redirect, get_object_or_404

# http
from django.http import HttpRequest, HttpResponse

# utils
from django.utils import timezone

# contrib
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages

# core
from core.helpers import roles_required

# models
from ..models import Military, Presence, Dayoff
from staff.models import Subunit, GraduationGroup

# forms
from ..forms.presence_form import PresenceCreationForm


@login_required
@user_passes_test(roles_required)
def presences(request: HttpRequest) -> HttpResponse:
    """Tela de tiragem de faltas"""

    # Subunidade do usuário logado
    subunit = Subunit.objects.filter(
        manager=request.user
    ).first()

    # verificação de militares com dipensa longa ou férias
    dayoffs = Dayoff.objects.filter(
        military__subunit=subunit,
        date_end__gte=timezone.localdate(),
        is_active=True
    ).select_related(
        'military',
        'destination',
        'military__graduation'
    )

    # verificação de tiragem de faltas na data atual
    presences = Presence.objects.filter(
        military__subunit=subunit,
        date=timezone.localdate(),
        is_active=True
    )

    # grupo de graduações para dividir os militares
    groups = GraduationGroup.objects.filter(is_active=True)

    # estados de controle dos groups
    has_dayoffs = False
    has_militaries = False

    # agrupas os militares conforme destino e graduação
    for group in groups:
        # militares de férias/dispensa longa
        group.dayoffs = dayoffs.filter(
            military__graduation__graduationgroups=group
        ).order_by('military__graduation__order')

        # militares com falta tirada
        group.presences = presences.filter(
            military__graduation__graduationgroups=group
        ).select_related(
            'military',
            'destination',
            'military__graduation'
        ).order_by(
            'military__graduation__order'
        )

        # militares sem falta tirada
        group.militaries = Military.objects.filter(
            subunit=subunit,
            graduation__graduationgroups=group
        ).exclude(
            dayoffs__in=dayoffs
        ).exclude(
            presences__in=presences
        ).select_related(
            'graduation'
        ).order_by(
            'graduation__order'
        ).distinct()

        if group.militaries.exists():
            has_militaries = True

    # formulário de tiragem de faltas
    if request.method == 'POST':
        form = PresenceCreationForm()

        # obtems os dados
        military_ids = request.POST.getlist('military_ids')
        destinations = request.POST.getlist('destinations')

        # registra a presença no banco de dados
        for military_id, destination_id in zip(military_ids, destinations):
            Presence.objects.create(
                military_id=military_id,
                destination_id=destination_id
            )

        messages.success(request, "Tiragem de faltas concluída!")
        return redirect('presences')

    else:
        form = PresenceCreationForm()

    context = {
        'subunit': subunit,
        'groups': groups,

        # forms
        'form': form,

        # estado para controle dos groups
        'has_militaries': has_militaries
    }

    return render(request, 'forcemap/presence/presences.html', context)


@login_required
@user_passes_test(roles_required)
def change_presence(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de alterar destino de uma presença"""

    presence = get_object_or_404(Presence, pk=id)

    if request.method == 'POST':
        form = PresenceCreationForm(request.POST, instance=presence)

        if form.is_valid():
            form.save()

            messages.success(request, "Presença alterada com sucesso!")
            return redirect('presences')

        else:
            messages.error(request, "Erro ao alterar a presença!")

    else:
        form = PresenceCreationForm(instance=presence)

    context = {
        'presence': presence,

        # forms
        'form': form,
    }

    return render(request, 'forcemap/presence/change_presence.html', context)
