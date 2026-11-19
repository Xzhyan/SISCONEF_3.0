
def staff_required(user):
    """Usuário com nível de gerente é obrigatório"""

    return user.is_authenticated and user.is_staff
