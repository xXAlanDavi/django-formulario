from django.shortcuts import render, redirect
from .forms import EstudianteForm

def index(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'exito.html')  # o redirigir a una página de éxito
    else:
        form = EstudianteForm()
    
    return render(request, 'formulario.html', {'form': form})
