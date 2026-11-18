# shortcuts
from django.shortcuts import render, redirect, get_object_or_404

# http
from django.http import HttpRequest, HttpResponse

# contrib
from django.contrib.auth import get_user_model, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages

# models
User = get_user_model()

def staff_required(user):
    """Verifica se o usuário autenticado é staff, para acessar o gerenciamento"""

    return user.is_authenticated and user.is_staff


@login_required
@user_passes_test(staff_required)
def manage(request: HttpRequest) -> HttpResponse:
    """Tela de gerenciamento do sistema"""

    context = {
        
    }

    return render(request, 'staff/manage.html', context)
