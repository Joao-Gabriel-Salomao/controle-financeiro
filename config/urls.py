from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('apps.usuarios.urls')),
    path('contas/', include('apps.contas.urls')),
]