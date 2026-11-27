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
from ..models import Military, Presence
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

    groups = GraduationGroup.objects.filter(is_active=True)

    for group in groups:
        group.militaries = Military.objects.filter(
            graduation__graduationgroups=group
        ).select_related('graduation')

    context = {
        'groups': groups,

        # forms
        'form': form
    }

    return render(request, 'forcemap/presence/presences.html', context)

# military_ids = request.POST.getlist('military_ids')
# destinations = request.POST.getlist('destinations')

# for military_id, destination_id in zip(military_ids, destinations):
#     Presence.objects.create(
#         military_id=military_id,
#         destination_id=destination_id
#     )