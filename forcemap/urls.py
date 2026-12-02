from django.urls import path

# views
from forcemap.views import military_views, dayoff_views, presence_views


urlpatterns = [
    # Controle de militares
    path('military/list/', military_views.military_list, name='military-list'),
    path('military/create/', military_views.military_create, name='military-create'),
    path('military/update/<int:id>/', military_views.military_update, name='military-update'),
    path('military/delete/<int:id>/', military_views.military_delete, name='military-delete'),
    path('military/change/subunit/<int:id>/', military_views.change_subunit, name='change-subunit'),

    # Registro de militares de férias
    path('dayoff/list/', dayoff_views.dayoff_list, name='dayoff-list'),
    path('dayoff/create/<int:id>/', dayoff_views.dayoff_create, name='dayoff-create'),
    path('dayoff/delete/<int:id>/', dayoff_views.dayoff_delete, name='dayoff-delete'),

    # Tiragem de faltas
    path('presence/', presence_views.presences, name='presences'),
    path('presence/change/<int:id>/', presence_views.change_presence, name='change-presence')
]
