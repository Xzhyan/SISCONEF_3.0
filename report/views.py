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
from forcemap.models import Presence, Dayoff

# forms
from .forms import FiltersForm


@login_required
@user_passes_test(roles_required)
def report(request: HttpRequest) -> HttpResponse:
    """Tela de geração de relatórios"""

    form = FiltersForm(request.POST or None)
    reports = []

    if request.method == 'POST':
        if form.is_valid():
            date = form.cleaned_data['date']
            subunits = form.cleaned_data['subunit']
            graduations = form.cleaned_data['graduation']
            destinations = form.cleaned_data['destination']

        else:
            date = None

    else:
        date = timezone.localdate()
        subunits = graduations = destinations = None

    if date:
        # Presenças registradas na data
        presences = Presence.objects.filter(
            date=date,
            is_active=True
        ).select_related(
            'military',
            'military__occupation',
            'military__subunit',
            'military__graduation',
            'destination'
        )

        # Militares em dispensa na data selecionada
        dayoffs = Dayoff.objects.filter(
            is_active=True,
            date_start__lte=date,
            date_end__gte=date
        ).select_related(
            'military',
            'military__occupation',
            'military__subunit',
            'military__graduation',
            'destination'
        )

        # Montagem do relatório
        for presence in presences:
            reports.append({
                'military': presence.military,
                'occupation': presence.military.occupation,
                'subunit': presence.military.subunit,
                'destination': presence.destination,
                'dest_display': str(presence.destination),
            })

        for dayoff in dayoffs:
            reports.append({
                'military': dayoff.military,
                'occupation': dayoff.military.occupation,
                'subunit': dayoff.military.subunit,
                'destination': dayoff.destination,
                'dest_display': (
                    f'{dayoff.destination} '
                    f'({dayoff.date_start:%d/%m/%Y} até '
                    f'{dayoff.date_end:%d/%m/%Y})'
                ),
            })

        # Filtros
        if subunits is not None and subunits.exists():
            subunit_ids = set(subunits.values_list('id', flat=True))
            reports = [
                item for item in reports
                if item['military'].subunit_id in subunit_ids
            ]

        if graduations is not None and graduations.exists():
            graduation_ids = set(graduations.values_list('id', flat=True))
            reports = [
                item for item in reports
                if item['military'].graduation_id in graduation_ids
            ]

        if destinations is not None and destinations.exists():
            destination_ids = set(destinations.values_list('id', flat=True))
            reports = [
                item for item in reports
                if item['destination'].id in destination_ids
            ]

        # Ordenação por antiguidade
        reports.sort(
            key=lambda x: x['military'].graduation.order
        )

    context = {
        'reports': reports,
        'form': form,
    }

    return render(request, 'report/generate.html', context)
