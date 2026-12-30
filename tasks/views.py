
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login as auth_login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Task
from django import forms
from django.shortcuts import get_object_or_404
from django.contrib.auth import logout


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'due_date']

        widgets = {
            'due_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'}
            )
        }


def home(request):
    return render(request, 'tasks/home.html')


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {
        'form': form
    })
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm(request)

    return render(request, 'registration/login.html', {
        'form': form
    })

@login_required
def dashboard(request):
    # Get only the logged-in user's tasks
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')

    # Calculate dashboard statistics
    total_tasks = tasks.count()
    completed_tasks = tasks.filter(completed=True).count()
    pending_tasks = tasks.filter(completed=False).count()

    # Calculate completion percentage
    if total_tasks > 0:
        completion_rate = round(
            (completed_tasks / total_tasks) * 100
        )
    else:
        completion_rate = 0

    # Send tasks and statistics to the dashboard
    context = {
        'tasks': tasks,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'completion_rate': completion_rate,
    }

    return render(request, 'tasks/dashboard.html', context)

@login_required
def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()

            return redirect('dashboard')
    else:
        form = TaskForm()

    return render(request, 'tasks/add_task.html', {
        'form': form
    })

@login_required
def edit_task(request, task_id):
    task = get_object_or_404(
        Task,
        id=task_id,
        user=request.user
    )

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = TaskForm(instance=task)

    return render(request, 'tasks/edit_task.html', {
        'form': form,
        'task': task
    })

@login_required
def delete_task(request, task_id):
    task = get_object_or_404(
        Task,
        id=task_id,
        user=request.user
    )

    if request.method == 'POST':
        task.delete()
        return redirect('dashboard')

    return render(request, 'tasks/delete_task.html', {
        'task': task
    })

@login_required
def complete_task(request, task_id):
    task = get_object_or_404(
        Task,
        id=task_id,
        user=request.user
    )

    if request.method == 'POST':
        task.completed = not task.completed
        task.save()

    return redirect('dashboard')

@login_required
def user_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home')

    return redirect('dashboard')
