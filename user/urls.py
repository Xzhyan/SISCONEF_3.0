from django.urls import path

# views
from . import views

urlpatterns = [
    path('', views.user_login, name='user-login'),
    path('profile/', views.user_profile, name='profile'),
    path('logout/', views.user_logout, name='user-logout')
]
