from django.urls import path

# views
from staff.views import (
    destination_views,
    user_views,
    subunit_views,
    occupation_views,
    graduation_views,
    group_views
)


urlpatterns = [
    # Usuários
    path('user/list/', user_views.user_list, name='user-list'),
    path('user/update/<int:id>/', user_views.user_update, name='user-update'),
    path('user/delete/<int:id>/', user_views.user_soft_delete, name='user-soft-delete'),

    # Subunidades
    path('subunit/list/', subunit_views.subunit_list, name='subunit-list'),
    path('subunit/update/<int:id>/', subunit_views.subunit_update, name='subunit-update'),
    path('subunit/delete/<int:id>/', subunit_views.subunit_soft_delete, name='subunit-soft-delete'),

    # Ocupações
    path('occupation/list/', occupation_views.occupation_list, name='occupation-list'),
    path('occupation/update/<int:id>/', occupation_views.occupation_update, name='occupation-update'),
    path('occupation/delete/<int:id>/', occupation_views.occupation_soft_delete, name='occupation-soft-delete'),

    # Graduações
    path('graduation/list/', graduation_views.graduation_list, name='graduation-list'),
    path('graduation/update/<int:id>/', graduation_views.graduation_update, name='graduation-update'),
    path('graduation/delete/<int:id>/', graduation_views.graduation_soft_delete, name='graduation-soft-delete'),

    # Grupos de graduações
    path('group/list/', group_views.group_list, name='group-list'),
    path('group/update/<int:id>/', group_views.group_update, name='group-update'),
    path('group/delete/<int:id>/', group_views.group_soft_delete, name='group-soft-delete'),

    # Destinos
    path('destination/list/', destination_views.destination_list, name='destination-list'),
    path('destination/update/<int:id>/', destination_views.destination_update, name='destination-update'),
    path('destination/delete/<int:id>/', destination_views.destination_soft_delete, name='destination-soft-delete'),
]
