
def staff_required(user):
    """Usuário com nível de gerente é obrigatório"""

    return user.is_authenticated and user.is_staff


def roles_required(user):
    """Verífica se o usuário tem os cargos necessários"""

    roles = [
        'ADMIN',
        'BRIGADA',
        'SGTE'
    ]

    return user.role in roles

