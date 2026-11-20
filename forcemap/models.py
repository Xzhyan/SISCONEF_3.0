# db
from django.db import models

# contrib
from django.contrib.auth import get_user_model

# models
from staff.models import Subunit, Graduation, Occupation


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
