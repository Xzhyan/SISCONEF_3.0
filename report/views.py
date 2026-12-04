# shortcuts
from django.shortcuts import render

# http
from django.http import HttpResponse, HttpRequest

# core
from core.helpers import roles_required

# contrib
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages

# utils
from django.utils import timezone

# models
from staff.models import Subunit
from forcemap.models import Presence

# forms
from .forms import FiltersForm


@login_required
@user_passes_test(roles_required)
def report(request: HttpRequest) -> HttpResponse:
    """Tela de geração de relatórios"""

    if request.method == 'POST':
        form = FiltersForm(request.POST)

        if form.is_valid():
            date = form.cleaned_data['date']
            subunits = form.cleaned_data['subunit']
            graduations = form.cleaned_data['graduation']
            destinations = form.cleaned_data['destination']

            # Query base
            presences = Presence.objects.filter(
                date=date,
                is_active=True
            ).order_by('military__graduation__order')

            # Filtro de subunidade
            if subunits.exists():
                presences = presences.filter(
                    military__subunit__in=subunits
                )

            # Filtro de graduações
            if graduations.exists():
                presences = presences.filter(
                    military__graduation__in=graduations
                )

            # Filtro de destinos
            if destinations.exists():
                presences = presences.filter(
                    destination__in=destinations
                )

    else:
        presences = Presence.objects.filter(
            date=timezone.localdate(),
            is_active=True
        ).order_by('military__graduation__order')

        form = FiltersForm()

    context = {
        'presences': presences,

        # forms
        'form': form
    }

    return render(request, 'report/generate.html', context)
