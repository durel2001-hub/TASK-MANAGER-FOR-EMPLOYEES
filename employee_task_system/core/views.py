from django.shortcuts import render, redirect
from .models import Task
from .forms import TaskForm
from django.contrib.auth.decorators import login_required
import pandas as pd
from django.http import HttpResponse

@login_required
def dashboard(request):
    tasks = Task.objects.all()
    return render(request, 'core/dashboard.html', {'tasks': tasks})

@login_required
def add_task(request):
    if not request.user.is_superuser:
        return redirect('dashboard')
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = TaskForm()
    return render(request, 'core/add_task.html', {'form': form})

@login_required
def export_tasks_excel(request):
    tasks = Task.objects.filter(approved=True)
    df = pd.DataFrame(list(tasks.values()))
    response = HttpResponse(content_type='application/vnd.ms-excel')
    response['Content-Disposition'] = 'attachment; filename="approved_tasks.xlsx"'
    df.to_excel(response, index=False)
    return response
