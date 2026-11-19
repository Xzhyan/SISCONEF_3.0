from django.contrib import admin

# models
from .models import Subunit, Occupation, Graduation

models_to_admin_site = [
    Subunit,
    Occupation,
    Graduation
]

for model in models_to_admin_site:
    admin.site.register(model)
