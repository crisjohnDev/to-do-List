from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.
from .models import Task


def List_view(request):
    tasks = Task.objects.all()

    return render(request, 'list.html', {'tasks': tasks})

def add_task(request):

    if request.method == "POST":

        name = request.POST.get('name')

        task = Task.objects.create(
            name=name
        )

        task.save()

        return redirect('list')
    
    return render(request, 'add.html')

def update(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == "POST":
        name = request.POST.get('name')

        if name:  # basic validation
            task.name = name
            task.save()
            return redirect('list')

    return render(request, 'update.html', {'task': task})

def delete(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == 'POST':
        task.delete()
        return redirect('list')

    return render(request, 'delete.html', {'task': task})