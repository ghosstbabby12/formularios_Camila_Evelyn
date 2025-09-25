from django.urls import path
from . import views

urlpatterns = [
    path("nuevo/", views.registrar_asistencia, name="asistencia_nuevo"),
    path("success/", views.asistencia_success, name="asistencia_success"),
]

