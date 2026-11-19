# db
from django.db import models

# contrib
from django.contrib.auth import get_user_model

User = get_user_model()


class Subunit(models.Model):
    """Modelo de subunidade"""

    name = models.CharField(
        max_length=150,
        unique=True
    )

    commander = models.CharField(
        max_length=150,
        unique=True
    )

    manager = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.name


class Occupation(models.Model):
    """Modelo de ocupação (Seção/Função)"""

    name = models.CharField(
        max_length=150,
        unique=True
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Graduation(models.Model):
    """Modelo de graduação"""

    name = models.CharField(
        max_length=150,
        unique=True
    )

    # Serve como antiguidade, quanto menor o número mais antigo
    order = models.IntegerField(
        max_length=2,
        null=True,
        blank=True
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
