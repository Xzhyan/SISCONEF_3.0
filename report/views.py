# shortcuts
from django.shortcuts import render

# http
from django.http import HttpResponse, HttpRequest

# core
from core.helpers import roles_required

# contrib
from django.contrib.auth.decorators import login_required, user_passes_test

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

    # verificação de tiragem de faltas na data atual
    presences = Presence.objects.filter(
        date=timezone.localdate(),
        is_active=True
    ).order_by('military__graduation__order')

    # filtro de subunidade
    form = FiltersForm()

    context = {
        'presences': presences,

        # forms
        'form': form
    }

    return render(request, 'report/generate.html', context)
