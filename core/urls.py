from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django Browser Reload
    path("__reload__/", include("django_browser_reload.urls")),

    # Django admin
    path('admin/', admin.site.urls),

    # User app
    path('', include('user.urls')),

    # Staff/Admin app
    path('staff/', include('staff.urls')),

    # Forcemap app
    path('forcemap/', include('forcemap.urls')),

    # Report app
    path('report/', include('report.urls'))
]
