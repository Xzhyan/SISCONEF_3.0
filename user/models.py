# db
from django.db import models

# contrib
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin


class CustomUserManager(BaseUserManager):
    def create_user(self, username: str, password: str, **extra_fields) -> CustomUser:
        """Cria um usuário padrão"""

        if not username:
            raise ValueError("Nome de usuário é obrigatório!")

        user = self.model(username=username, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)

        return user

    def create_superuser(self, username: str, password: str, **extra_fields):
        """Utiliza os campos extras para criar um super usuário"""

        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        return self.create_user(username, password, **extra_fields)


class CustomUser(AbstractBaseUser, PermissionsMixin):
    """Modelo de usuário personalizaod"""

    class Roles(models.TextChoices):
        ADMIN = 'ADMIN', "Administrador"
        BRIGADA = 'BRIGADA', "Brigada"
        SGTE = 'SGTE', "Sargenteante"
        AUDITOR = 'AUDITOR', "Auditor"

    username = models.CharField(
        max_length=150,
        unique=True
    )

    role = models.CharField(
        max_length=8,
        choices=Roles.choices,
        default=Roles.AUDITOR
    )

    is_staff = models.BooleanField(default=False)

    is_superuser = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.username
