from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.contrib import messages
from .models import Task


# Display tasks with search and pagination
def task_list(request):
    search_query = request.GET.get('search', '')

    tasks = Task.objects.all().order_by('-created_at')

    if search_query:
        tasks = tasks.filter(title__icontains=search_query)

    paginator = Paginator(tasks, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'search_query': search_query,
    }

    return render(request, 'tasks/task_list.html', context)


# Add task
def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')

        if title:
            Task.objects.create(
                title=title,
                description=description
            )
            messages.success(request, 'Task added successfully!')
            return redirect('task_list')

    return render(request, 'tasks/task_form.html')


# Edit task
def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.save()

        messages.success(request, 'Task updated successfully!')
        return redirect('task_list')

    return render(request, 'tasks/task_form.html', {'task': task})


# Delete task
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully!')
        return redirect('task_list')

    return render(request, 'tasks/task_confirm_delete.html', {'task': task})


# Mark task as completed or pending
def complete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed = not task.is_completed
    task.save()

    messages.success(request, 'Task status updated successfully!')
    return redirect('task_list')