# db
from django.db import models

# contrib
from django.contrib.auth import get_user_model

# core
from django.core.exceptions import ValidationError

# models
from staff.models import Subunit, Graduation, Occupation, Destination


class Military(models.Model):
    """Modelo de militar"""

    subunit = models.ForeignKey(
        Subunit,
        on_delete=models.PROTECT,
        related_name='militaries'
    )

    graduation = models.ForeignKey(
        Graduation,
        on_delete=models.PROTECT,
        related_name='militaries'
    )

    number = models.IntegerField(
        null=True,
        blank=True
    )

    name = models.CharField(max_length=150)

    occupation = models.ForeignKey(
        Occupation,
        on_delete=models.SET_NULL,
        related_name='militaries',
        null=True,
        blank=True
    )

    is_active = models.BooleanField(default=True)

    @property
    def gdt_number_name(self):
        return f'{self.graduation} {self.number or ""} {self.name}'.replace('  ', ' ').strip()

    def __str__(self):
        return self.gdt_number_name


class Dayoff(models.Model):
    """Modelo de dispensa longa e férias"""

    military = models.ForeignKey(
        Military,
        related_name='dayoffs',
        on_delete=models.CASCADE,
    )

    destination = models.ForeignKey(
        Destination,
        related_name='dayoffs',
        on_delete=models.PROTECT
    )

    date = models.DateTimeField(auto_now_add=True)

    date_start = models.DateField(
        verbose_name='Data de início'
    )

    date_end = models.DateField(
        verbose_name='Data de fim'
    )

    is_active = models.BooleanField(default=True)

    @property
    def total_days(self):
        if self.date_start and self.date_end:
            return (self.date_end - self.date_start).days + 1

        return 0

    def clean(self):
        super().clean()

        if self.date_start and self.date_end:
            if self.date_end < self.date_start:
                raise ValidationError({
                    'date_end': 'A data de término não pode ser anterior à data de início.'
                })

    def __str__(self):
        return f'{self.military} - {self.total_days} dia(s)'


class Presence(models.Model):
    """Modelo de tiragem de faltas"""

    military = models.ForeignKey(
        Military,
        related_name='presences',
        on_delete=models.CASCADE,
    )

    destination = models.ForeignKey(
        Destination,
        related_name='presences',
        on_delete=models.PROTECT
    )

    date = models.DateTimeField(auto_now_add=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.military} - {self.destination}'
