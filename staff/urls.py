from django.urls import path

# views
from staff.views import staff_views


urlpatterns = [
    path('', staff_views.manage, name='manage'),
]