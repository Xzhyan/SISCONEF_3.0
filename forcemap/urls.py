from django.urls import path

# views
from forcemap.views import military_views


urlpatterns = [
    # Controle de militares
    path('military/list/', military_views.military_list, name='military-list'),
    path('military/create/', military_views.military_create, name='military-create'),
    path('military/update/<int:id>/', military_views.military_update, name='military-update'),
    path('military/delete/<int:id>/', military_views.military_delete, name='military-delete'),
]
