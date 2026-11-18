from django.shortcuts import render

# http
from django.http import HttpRequest, HttpResponse


def user_login(request: HttpRequest) -> HttpResponse:
    """Tela de login do usuário"""

    context = {
        
    }

    return render(request, './user/user_login.html', context)
