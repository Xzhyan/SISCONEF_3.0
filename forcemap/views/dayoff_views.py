# shortcuts
from django.shortcuts import render, redirect, get_object_or_404

# http
from django.http import HttpRequest, HttpResponse

# contrib
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# models
from ..models import Military
from staff.models import Subunit

# forms
from ..forms.military_form import MilitaryCreationForm, MilitaryMultiCreationForm


@login_required
def dayoff_list(request: HttpRequest) -> HttpResponse:
    """Tela de listagem de dispensas longas e férias"""

    # Subunidade do usuário logado
    subunit = Subunit.objects.filter(
        manager=request.user
    ).first()

    militaries = Military.objects.filter(
        subunit=subunit,
        is_active=True
    )

    dayoffs = {}

    context = {
        'militaries': militaries,
        'dayoffs': dayoffs
    }

    return render(request, 'forcemap/dayoff/dayoffs.html', context)


@login_required
def dayoff_create(request: HttpResponse, id: int) -> HttpResponse:
    """Tela de registro de férias ou dispensa longa"""

    context = {
        
    }

    return render(request, 'forcemap/dayoff/create.html', context)
