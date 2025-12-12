from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from .models import Todo
from .forms import TodoForm


def todo_list(request):
    """Vis liste over alle TODOs"""
    todos = Todo.objects.all()
    return render(request, 'todos/todo_list.html', {'todos': todos})


def todo_create(request):
    """Opprett en ny TODO"""
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'TODO opprettet!')
            return redirect('todos:todo_list')
    else:
        form = TodoForm()
    return render(request, 'todos/todo_form.html', {'form': form, 'title': 'Opprett TODO'})


def todo_edit(request, pk):
    """Rediger en eksisterende TODO"""
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        form = TodoForm(request.POST, instance=todo)
        if form.is_valid():
            form.save()
            messages.success(request, 'TODO oppdatert!')
            return redirect('todos:todo_list')
    else:
        form = TodoForm(instance=todo)
    return render(request, 'todos/todo_form.html', {'form': form, 'todo': todo, 'title': 'Rediger TODO'})


def todo_delete(request, pk):
    """Slett en TODO"""
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        todo.delete()
        messages.success(request, 'TODO slettet!')
        return redirect('todos:todo_list')
    return render(request, 'todos/todo_confirm_delete.html', {'todo': todo})


def todo_toggle_resolved(request, pk):
    """Bytt resolved-status på en TODO"""
    todo = get_object_or_404(Todo, pk=pk)
    todo.resolved = not todo.resolved
    todo.save()
    messages.success(request, f'TODO markert som {"løst" if todo.resolved else "uløst"}!')
    return redirect('todos:todo_list')

