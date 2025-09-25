from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import SolicitudForm

def nueva_solicitud(request):
    if request.method == "POST":
        form = SolicitudForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("solicitudes:success")  # redirige a la página de confirmación
    else:
        form = SolicitudForm()
    return render(request, "solicitudes/formulario.html", {"form": form})


def success(request):
    return render(request, "solicitudes/success.html")
