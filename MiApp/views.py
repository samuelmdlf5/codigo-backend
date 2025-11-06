from django.shortcuts import render
from .models import Tarea
from .form import tareFroms
# Create your views here.
def inicio (request):
    tarea = Tarea.objects.all()
    if request.method == 'POST':
        form = tareFroms(request.POST) 
        if form.is_valid():
            form.save()
    context = {'tarea':tarea, 'form':form}
    return render(request, 'inicio.html', context)