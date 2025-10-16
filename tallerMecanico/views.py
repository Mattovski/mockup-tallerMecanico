from django.shortcuts import render

# Vistas
def index(request):
    return render(request, 'index.html', {'active_page': 'inicio'})

def actividad(request):
    return render(request, 'actividad.html', {'active_page': 'actividad'})

def cuenta(request):
    return render(request, 'cuenta.html', {'active_page': 'cuenta'})
