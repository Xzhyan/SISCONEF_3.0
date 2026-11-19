from django.contrib import admin

from .models import CustomUser

models_to_admin_site = [
    CustomUser,
]

for model in models_to_admin_site:
    admin.site.register(model)
