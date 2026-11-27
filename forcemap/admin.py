from django.contrib import admin

# models
from .models import Military, Dayoff, Presence

models_to_admin_site = [
    Military,
    Dayoff,
    Presence
]

for model in models_to_admin_site:
    admin.site.register(model)
