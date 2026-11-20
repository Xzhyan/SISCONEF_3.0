from django.contrib import admin

# models
from .models import Military

models_to_admin_site = [
    Military
]

for model in models_to_admin_site:
    admin.site.register(model)
