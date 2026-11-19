# shortcuts
from django.shortcuts import render, redirect

# http
from django.http import HttpRequest, HttpResponse

# contrib
from django.contrib.auth.decorators import login_required


def staff_required(user):
    """Verifica se o usuário autenticado é staff, para acessar o gerenciamento"""

    return user.is_authenticated and user.is_staff

@login_required
def military_list(request: HttpRequest) -> HttpResponse:
    """Tela de listagem e controle de militares"""

    context = {

    }

    return render(request, 'forcemap/militaries.html', context)
