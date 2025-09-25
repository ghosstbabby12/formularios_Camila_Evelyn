from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect   # 👈 importa redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('solicitudes/', include('solicitudes.urls')),
    path('', lambda request: redirect('solicitudes:nueva')),  # 👈 ruta raíz
    path('success/', lambda request: redirect('solicitudes:success')),  # 👈 ruta raíz
]
