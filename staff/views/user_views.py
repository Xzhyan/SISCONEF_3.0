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

# forms
from user.forms import CustomUserCreateForm, CustomUserUpdateForm

def staff_required(user):
    """Verifica se o usuário autenticado é staff, para acessar o gerenciamento"""

    return user.is_authenticated and user.is_staff


@login_required
@user_passes_test(staff_required)
def user_list(request: HttpRequest) -> HttpResponse:
    """Tela de gerenciamento de usuários"""

    if request.method == 'POST':
        form = CustomUserCreateForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(request, "Usuário adicionado com sucesso!")
            return redirect('user-list')

        else:
            messages.error(request, "Erro ao adicionar o usuário!")

    else:
        form = CustomUserCreateForm()

    # Todos os usuários ativos
    users = User.objects.filter(is_active=True)

    context = {
        'users': users,

        # forms
        'form': form,

        # página atual
        'user_page': True,
    }

    return render(request, 'staff/manage.html', context)


@login_required
@user_passes_test(staff_required)
def user_update(request: HttpRequest, id: int) -> HttpResponse:
    """Tela de gerenciamento com form de atualizar usuário"""

    user = get_object_or_404(User, pk=id)

    if request.method == 'POST':
        form = CustomUserUpdateForm(request.POST, instance=user)

        if form.is_valid():
            form.save()

            messages.success(request, "Usuário atualizado com sucesso!")
            return redirect('user-list')

        else:
            messages.error(request, "Erro ao atualizar o usuário!")

    else:
        form = CustomUserUpdateForm(instance=user)

    # Todos os usuários ativos
    users = User.objects.filter(is_active=True)

    context = {
        'user': user,
        'users': users,

        # forms
        'form': form,

        # página atual
        'user_page': True,

        # estado de editando
        'editing': True
    }

    return render(request, 'staff/manage.html', context)


@login_required
@user_passes_test(staff_required)
def user_soft_delete(request: HttpRequest, id: int) -> HttpResponse:
    """Desativa um usuário pelo id"""

    user = get_object_or_404(User, pk=id)
    user.is_active=False
    user.save(update_fields=['is_active'])

    messages.success(request, "Usuário desativado com sucesso!")
    return redirect('user-list')
