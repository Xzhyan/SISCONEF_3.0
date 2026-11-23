from django.contrib import admin

# models
from .models import Military, Dayoff

models_to_admin_site = [
    Military,
    Dayoff
]

for model in models_to_admin_site:
    admin.site.register(model)
