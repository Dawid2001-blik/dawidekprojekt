from django.contrib import admin
from django.urls import include, path
from django.apps import apps

urlpatterns = [
    path("loyalty/", include("loyalty.urls")),
    path('admin/', admin.site.urls),
    path('', include(apps.get_app_config('oscar').urls[0])),
]