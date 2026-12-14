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
        blank=True,
        related_name='subunits'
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
        null=True,
        blank=True
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Destination(models.Model):
    """Modelo de destino"""

    name = models.CharField(
        max_length=150,
        unique=True
    )

    # Para identificar destinos que podem ser usados no sistema de férias/folgas longas
    dayoff = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if self.name:
            self.name = self.name.upper()

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class GraduationGroup(models.Model):
    """Grupo de graduações"""

    name = models.CharField(
        max_length=150,
        unique=True
    )

    graduations = models.ManyToManyField(
        Graduation,
        related_name='graduationgroups',
        blank=True
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
