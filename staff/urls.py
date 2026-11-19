from django.urls import path

# views
from staff.views import user_views


urlpatterns = [
    # Usuários
    path('user/list/', user_views.user_list, name='user-list'),
    path('user/update/<int:id>/', user_views.user_update, name='user-update'),
    path('user/delete/<int:id>/', user_views.user_soft_delete, name='user-soft-delete'),
]
