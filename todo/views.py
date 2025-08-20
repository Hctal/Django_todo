
from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from rest_framework import viewsets
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == "POST":
        new_title = request.POST.get("title")
        new_due_date = request.POST.get("due_date")
        if new_title:
            task.title = new_title
            task.due_date = new_due_date or None
            task.save()
        return redirect("index")
    return render(request, "todo/edit.html", {"task": task})

def index(request):
    tasks = Task.objects.all()
    if request.method == 'POST':
        title = request.POST.get('title')
        due_date = request.POST.get('due_date') 
        if title:
            Task.objects.create(title=title)
        return redirect('index')
    return render(request, 'todo/index.html', {'tasks': tasks})

def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.delete()
    return redirect('index')

def complete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = True
    task.save()
    return redirect('index')

def uncomplete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.completed = False
    task.save()
    return redirect("index")
