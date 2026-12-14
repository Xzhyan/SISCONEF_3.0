# shortcuts
from django.shortcuts import render, redirect, get_object_or_404

# http
from django.http import HttpRequest, HttpResponse

# contrib
from django.contrib.auth import get_user_model, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# models
User = get_user_model()

# forms
from .forms import LoginForm, CustomPasswordChangeForm


def user_login(request: HttpRequest) -> HttpResponse:
    """Tela de login do usuário"""

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(request, "Acesso autorizado!")
            
            if request.user.is_staff:
                return redirect('user-list')

            if request.user.role == 'AUDITOR':
                return redirect('report')

            else:
                return redirect('presences')

        else:
            messages.error(request, "Acesso negado!")

    else:
        form = LoginForm()

    context = {
        'form': form
    }

    return render(request, './user/user_login.html', context)


def user_profile(request: HttpRequest) -> HttpResponse:
    """Tela de controle do perfil do usuário"""

    form = CustomPasswordChangeForm(
        user=request.user,
        data=request.POST or None,
    )

    if request.method == 'POST' and form.is_valid():
        form.save()

        messages.success(request, "Senha alterada com sucesso!")
        return redirect('user-login')

    context = {
        'form': form
    }

    return render(request, './user/profile.html', context)


def user_logout(request: HttpRequest) -> HttpResponse:
    """Faz o logout do usuário logado"""

    logout(request)

    messages.info(request, "Você saiu do sistema!")
    return redirect('user-login')

